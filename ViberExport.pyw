from languages import tr, donation
import queue, csv, json, re, threading, zipfile
from pathlib import Path, PurePosixPath
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from normalize import parse, PHONE, UNKNOWN, normalize, display_text, readable, phone_status
from viewer import ConversationViewer
import html_export
LINK = 'viber://more/email_message_history_on'

def phone_digits(v):
    value=str(v or '').strip()
    return value.lstrip('+') if PHONE.fullmatch(value) and 7 <= len(value.lstrip('+')) <= 15 else ''

def phone_display(values):
    unique={}
    for v in values:
        digits=phone_digits(v)
        if digits:
            unique.setdefault(digits, str(v).strip())
    return ', '.join(unique[k] for k in sorted(unique))

def conversation_info(filename,data):
    name=Path(filename).stem
    # Re-exported archives use a sequential filename prefix.
    name=re.sub(r'^\d{4} - ', '', name)
    target=phone_digits(name)
    try: rows,_,_=parse(data)
    except (UnicodeError,ValueError,OverflowError,csv.Error): rows=[]
    own={phone_digits(r[3]) for r in rows if r[2].strip().casefold()=='me'}
    people=[(r[2].strip(),r[3].strip()) for r in rows
            if r[2].strip().casefold()!='me' and phone_digits(r[3]) and phone_digits(r[3]) not in own]
    if target:
        names=list(dict.fromkeys(n for n,v in people if phone_digits(v)==target and n.casefold() not in UNKNOWN and not phone_digits(n)))
        return (' / '.join(names) or tr('Nepoznato ime','Unknown name'),name)
    return name,phone_display(v for _,v in people)

def jsonl_records(data):
    result=[]
    for line in data.decode('utf-8-sig').split('\n'):
        if not line.strip():continue
        r=json.loads(line)
        if not isinstance(r,dict) or not all(k in r for k in ('datum','vreme','posiljalac','telefon','poruka','izvorna_poruka')):raise ValueError(tr('Nepodržan JSONL format razgovora.','Unsupported JSONL conversation format.'))
        for k in ('datum','vreme','posiljalac','telefon','poruka','izvorna_poruka'):r[k]=str(r[k] or '')
        r['poruka']=display_text(readable(r['izvorna_poruka'])); r['status_telefona']=phone_status(r['telefon'])
        result.append(r)
    return result

def load_conversation(source,id):
    with zipfile.ZipFile(source) as z:
        info=z.infolist()[id]; data=z.read(info)
    records,orphan,method=(jsonl_records(data),[], 'JSONL') if info.filename.lower().endswith('.jsonl') else normalize(data)
    if not records and orphan: raise ValueError(tr('Format poruka nije prepoznat. Original je dostupan u ZIP-u.','Unrecognized message format. The original is available in the ZIP.'))
    return [(r['datum'],r['vreme'],r['posiljalac'],r['telefon'],r['poruka'],r['izvorna_poruka'],r.get('metadata','')) for r in records], (tr(f'Način čitanja: {method}. Neprepoznati redovi: {len(orphan)}.',f'Read mode: {method}. Unrecognized rows: {len(orphan)}.',f'Τρόπος ανάγνωσης: {method}. Μη αναγνωρίσιμες γραμμές: {len(orphan)}.') if orphan or method!='standard CSV' else '')
def list_zip(path):
    with zipfile.ZipFile(path) as z:
        out=[]; entries=z.infolist()
        originals=any(x.filename.startswith('original/') and x.filename.lower().endswith(('.csv','.jsonl')) for x in entries)
        cleaned=any(x.filename.startswith('razgovori/') and x.filename.lower().endswith('.jsonl') for x in entries)
        for i,item in enumerate(entries):
            if originals and not item.filename.startswith('original/'): continue
            if not originals and cleaned and not (item.filename.startswith('razgovori/') and item.filename.lower().endswith('.jsonl')):continue
            name=PurePosixPath(item.filename.replace('\\','/')).name
            if item.is_dir():continue
            if name.lower().endswith('.jsonl'):
                records=jsonl_records(z.read(item)); title=re.sub(r'^\d{4} - ','',Path(name).stem); target=phone_digits(title)
                people=[r for r in records if r['posiljalac'].casefold()!='me']; phones=phone_display(r['telefon'] for r in people)
                display=title
                if target:
                    display=next((r['posiljalac'] for r in people if phone_digits(r['telefon'])==target and r['posiljalac'].casefold() not in UNKNOWN),tr('Nepoznato ime','Unknown name')); phones=title
                out.append((i,name,item.file_size,display,phones))
            elif name.lower().endswith('.csv') and name.casefold()!='ucesnici.csv':
                display,phones=conversation_info(name,z.read(item)); out.append((i,name,item.file_size,display,phones))
        if not out: raise ValueError(tr('ZIP ne sadrži CSV ili JSONL razgovore.','The ZIP contains no CSV or JSONL conversations.'))
        return sorted(out,key=lambda x:x[1].casefold())

class App:
    def __init__(self,root):
        self.root=root; self.source=None; self.chats=[]; self.shown=[]; self.selected=set(); self.busy=False; self.sort_column='name'; self.sort_reverse=False
        root.title(tr('Viber Export 1.21 — pregled i izvoz razgovora','Viber Export 1.21 — conversation viewer')); root.geometry('920x810'); root.minsize(760,520)
        style=ttk.Style(root); style.configure('Title.TLabel',font=('Segoe UI',19,'bold')); style.configure('Note.TLabel',foreground='#555555'); style.configure('TButton',padding=7)
        frame=ttk.Frame(root,padding=18); frame.pack(fill='both',expand=True); self.frame=frame
        top=ttk.Frame(frame); top.pack(fill='x'); donation(top).pack(side='right')
        ttk.Label(top,text='Viber Export',style='Title.TLabel').pack(anchor='w'); ttk.Label(frame,text=tr('Izvoz sadrži tekst poruka. Slike i fajlovi nisu uključeni.','Exports contain message text only. Images and files are not included.'),style='Note.TLabel').pack(anchor='w',pady=(2,12))
        guide=ttk.LabelFrame(frame,text=tr('Kako do ZIP arhive','How to get your ZIP archive'),padding=8)
        guide.pack(fill='x',pady=(0,6))
        row=ttk.Frame(guide); row.pack(fill='x')
        ttk.Button(row,text=tr('1. Kopiraj link','1. Copy link'),command=self.copy_link).pack(side='left')
        self.link_text=tk.StringVar(value=LINK)
        field=ttk.Entry(row,state='readonly',width=max(44,len(LINK)+2),textvariable=self.link_text)
        field.pack(side='left',padx=6)
        field.bind('<Control-a>',lambda e:(field.selection_range(0,'end'),'break')[1])
        self.link_feedback=tk.StringVar()
        ttk.Label(row,textvariable=self.link_feedback).pack(side='left',padx=8)
        for step in (tr('2. U Viberu otvori My Notes, nalepi link i pošalji ga.','2. Open My Notes in Viber, paste the link and send it.'),
                     tr('3. Na telefonu otvori My Notes i dodirni poslati link.','3. On your phone, open My Notes and tap the link.'),
                     tr('4. Izaberi „Email message history“. Pri deljenju izaberi Viber, zatim svoje ime ili My Notes i pošalji ZIP sebi.','4. Select “Email message history”. Share via Viber, choose your name or My Notes, and send yourself the ZIP.'),
                     tr('5. Na računaru otvori My Notes, preuzmi ZIP i klikni na dugme ispod.','5. On your computer, open My Notes, download the ZIP and click the button below.')):
            ttk.Label(guide,text=step,wraplength=680).pack(anchor='w',pady=1)
        ttk.Button(guide,text=tr('Otvori ZIP sa telefona…','Open phone ZIP…'),command=self.pick_zip).pack(anchor='w',pady=(4,0))
        self.status=tk.StringVar(); ttk.Label(frame,textvariable=self.status,wraplength=730,justify='left').pack(fill='x',pady=(0,10))
        ttk.Label(frame,text=tr('Razgovori — dvoklik za pregled, Ctrl/Shift za izbor više razgovora','Conversations — double-click to open, Ctrl/Shift to select multiple')).pack(anchor='w')
        self.filter=tk.StringVar(); self.filter.trace_add('write',lambda *_:self.redraw()); ttk.Entry(frame,textvariable=self.filter).pack(fill='x',pady=4)
        pane=ttk.Frame(frame); pane.pack(fill='both',expand=True)
        style.configure('Treeview',font=('Segoe UI',10),rowheight=25)
        self.list=ttk.Treeview(pane,columns=('name','phone','size'),show='headings',selectmode='extended')
        self.list.column('name',width=300,minwidth=150,stretch=True)
        self.list.column('phone',width=285,minwidth=130,stretch=True)
        self.list.column('size',width=115,minwidth=95,stretch=False,anchor='e')
        self.list.grid(row=0,column=0,sticky='nsew')
        scroll=ttk.Scrollbar(pane,orient='vertical',command=self.list.yview); scroll.grid(row=0,column=1,sticky='ns')
        hscroll=ttk.Scrollbar(pane,orient='horizontal',command=self.list.xview); hscroll.grid(row=1,column=0,sticky='ew')
        self.list.configure(yscrollcommand=scroll.set,xscrollcommand=hscroll.set)
        pane.grid_rowconfigure(0,weight=1); pane.grid_columnconfigure(0,weight=1)
        self.list.bind('<<TreeviewSelect>>',self.on_select)
        self.list.bind('<Double-1>',self.open_double)
        self.list.bind('<Return>',self.open_focused)
        self.list.bind('<Control-a>',lambda e:(self.all(),'break')[1])
        self.list.bind('<Control-A>',lambda e:(self.all(),'break')[1])
        self.refresh_headings()
        row=ttk.Frame(frame); row.pack(fill='x',pady=6); self.open_button=ttk.Button(row,text=tr('Otvori razgovor','Open conversation'),command=self.open_focused); self.open_button.pack(side='left',padx=(0,6)); ttk.Button(row,text=tr('Izaberi sve','Select all'),command=self.all).pack(side='left'); ttk.Button(row,text=tr('Poništi izbor','Clear selection'),command=self.none).pack(side='left',padx=5); self.html=html_export.export_button(row,self.save_html); self.html.pack(side='left'); self.count=tk.StringVar(); ttk.Label(row,textvariable=self.count).pack(side='right')
        self.status.set(tr('Otvorite ZIP sa razgovorima.','Open a conversation ZIP.')); self.update_buttons()
    def pick_zip(self):
        if self.busy:return
        p=filedialog.askopenfilename(parent=self.root,initialdir=str(Path.home()/'Desktop'),initialfile='Viber messages.zip',filetypes=[(tr('ZIP arhiva','ZIP archive'),'*.zip'),(tr('Svi fajlovi','All files'),'*')]);
        if p:
            old=self.status.get(); self.busy=True; self.status.set(tr('Učitavanje razgovora i brojeva telefona…','Loading conversations and phone numbers…')); self.update_buttons(); self.root.configure(cursor='watch')
            def finish(chats,error):
                self.busy=False; self.root.configure(cursor='')
                if error:
                    self.status.set(old); self.update_buttons(); messagebox.showerror(tr('Ne mogu da otvorim ZIP','Cannot open ZIP'),error)
                else:
                    self.set_source(Path(p),chats,tr(f'ZIP sa telefona: {len(chats)} razgovora. Prikazani brojevi su iz naziva fajla ili evidentiranih pošiljalaca (bez Me).',f'Phone ZIP: {len(chats)} conversations. Numbers come from file names or recorded senders (excluding Me).',f'ZIP τηλεφώνου: {len(chats)} συνομιλίες. Οι αριθμοί προέρχονται από ονόματα αρχείων ή αποστολείς (εκτός του Me).'))
            def worker():
                try: chats=list_zip(p); error=None
                except Exception as e: chats=[]; error=str(e)
                self.root.after(0,lambda:finish(chats,error))
            threading.Thread(target=worker,daemon=True).start()
    def set_source(self,p,chats,status):
        self.source=p; self.chats=chats; self.selected=set(); self.filter.set(''); self.status.set(status); self.redraw()
    def refresh_headings(self):
        headings={'name':tr('Ime','Name'),'phone':tr('Broj telefona','Phone number'),'size':tr('Veličina fajla','File size')}
        for key,label in headings.items():
            arrow=(' ▼' if self.sort_reverse else ' ▲') if self.sort_column==key else ''
            self.list.heading(key,text=label+arrow,command=lambda k=key:self.sort_by(k))
    def sort_by(self,key):
        self.sort_reverse=not self.sort_reverse if self.sort_column==key else False
        self.sort_column=key; self.redraw()
    def redraw(self):
        term=self.filter.get().casefold().strip()
        self.shown=[r for r in self.chats if any(term in str(r[i]).casefold() for i in (1,3,4))]
        index={'name':3,'phone':4,'size':2}[self.sort_column]
        self.shown.sort(key=lambda r:r[index] if index==2 else r[index].casefold(),reverse=self.sort_reverse)
        self.refresh_headings()
        children=self.list.get_children()
        if children:self.list.delete(*children)
        selected=[]
        for id,name,size,display,phones in self.shown:
            suffix=(f'{size/1048576:.2f} MB' if size>=1048576 else f'{size/1024:.1f} KB')
            iid=str(id); self.list.insert('','end',iid=iid,values=(display,phones or '—',suffix))
            if id in self.selected:selected.append(iid)
        self.list.selection_set(selected)
        self.update_buttons()
    def on_select(self,e=None):
        ids=set(self.list.selection())
        self.selected.difference_update(r[0] for r in self.shown)
        self.selected.update(r[0] for r in self.shown if str(r[0]) in ids); self.update_buttons()
    def all(self): self.selected.update(r[0] for r in self.shown); self.redraw()
    def none(self): self.selected.clear(); self.redraw()
    def update_buttons(self):
        self.html.configure(state='normal' if self.selected and not self.busy else 'disabled')
        self.open_button.configure(state='normal' if self.list.selection() and not self.busy else 'disabled'); self.count.set(tr(f'Izabrano: {len(self.selected)} / {len(self.chats)}',f'Selected: {len(self.selected)} / {len(self.chats)}',f'Επιλεγμένες: {len(self.selected)} / {len(self.chats)}'))
    def open_double(self,e):
        if self.list.identify_region(e.x,e.y) not in ('cell','tree'):return
        iid=self.list.identify_row(e.y)
        if iid:self.open_chat(iid)
    def open_focused(self,e=None):
        iid=self.list.focus(); selection=self.list.selection()
        if iid not in selection and selection:iid=selection[0]
        if iid:self.open_chat(iid)
        return 'break'
    def open_chat(self,iid):
        if self.busy:return
        chat=next((r for r in self.chats if str(r[0])==iid),None)
        if chat is None:return
        source=self.source
        self.busy=True; self.update_buttons(); self.root.configure(cursor='watch'); old=self.status.get(); self.status.set(tr('Učitavanje razgovora…','Loading conversation…'))
        def finish(result,error):
            self.busy=False; self.root.configure(cursor=''); self.status.set(old); self.update_buttons()
            if error:messagebox.showerror(tr('Pregled nije uspeo','Could not open conversation'),error,parent=self.root)
            else:ConversationViewer(self.root,chat[3],*result)
        results=queue.Queue()
        def worker():
            try:result=load_conversation(source,chat[0]); error=None
            except Exception as e:result=None; error=str(e)
            results.put((result,error))
        def poll():
            try:result,error=results.get_nowait()
            except queue.Empty:self.root.after(30,poll); return
            finish(result,error)
        threading.Thread(target=worker,daemon=True).start()
        self.root.after(30,poll)
    def copy_link(self):
        self.root.clipboard_clear()
        self.root.clipboard_append(LINK)
        self.link_feedback.set(tr('Link je kopiran.','Link copied.'))
    def save_html(self):
        chats=[r for r in self.chats if r[0] in self.selected]
        if self.busy or not chats:return
        opts=html_export.options(self.root)
        if opts is None:return
        source=self.source
        if len(chats)==1:
            path=filedialog.asksaveasfilename(parent=self.root,defaultextension='.html',filetypes=[('HTML','*.html')],initialfile=tr('Razgovor - ','Conversation - ')+html_export.file_title(chats[0][3])+'.html')
        else:
            folder=filedialog.askdirectory(parent=self.root,title=tr('Gde sačuvati novi folder sa HTML razgovorima?','Where should the new HTML conversations folder be saved?'))
            if not folder:return
            import tempfile
            path=tempfile.mkdtemp(prefix='Viber HTML - ',dir=folder)
        if not path:return
        def work():
            for number,chat in enumerate(chats,1):
                rows,_=load_conversation(source,chat[0])
                target=path if len(chats)==1 else Path(path)/f'{number:04d} - {html_export.file_title(chat[3])}.html'
                html_export.write_html(target,chat[3],rows,*opts)
        self.run(work,path,'HTML')
    def run(self,fn,path,fmt="HTML"):
        self.busy=True; old=self.status.get(); self.status.set(tr(f'Čuvanje {fmt}…',f'Saving {fmt}…',f'Αποθήκευση {fmt}…')); self.update_buttons(); self.root.configure(cursor='watch')
        def finish(err):
            self.busy=False; self.root.configure(cursor=''); self.status.set(old); self.update_buttons()
            if err:messagebox.showerror(tr('Izvoz nije uspeo','Export failed'),err)
            else:messagebox.showinfo(tr(f'{fmt} sačuvan',f'{fmt} saved',f'{fmt} αποθηκεύτηκε'),path)
        def worker():
            try:fn(); err=None
            except Exception as e:err=str(e)
            self.root.after(0,lambda:finish(err))
        threading.Thread(target=worker,daemon=True).start()

if __name__=='__main__':
    from languages import launch
    root=tk.Tk(); launch(root,App); root.mainloop()
