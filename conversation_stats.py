"""Offline statistics tab for the conversation window."""
import tkinter as tk
from tkinter import ttk
from datetime import date, timedelta
from languages import tr
from statistics_html import collect_stats


class ConversationStats(ttk.Frame):
    def __init__(self, parent, rows):
        super().__init__(parent,padding=8)
        senders, days, self.bounds, missing = collect_stats(rows, lambda row: True)
        self.days = {date.fromisoformat(key): value for key,value in days.items()}
        title = tr('Poruke po pošiljaocu','Messages by sender')
        ttk.Label(self,text=f'{title} ({sum(senders.values())})').pack(anchor='w')
        pane=ttk.Frame(self)
        pane.pack(anchor='w')
        table=ttk.Treeview(pane,columns=('sender','count'),show='headings',height=5)
        table.heading('sender',text=tr('Pošiljalac','Sender'))
        table.heading('count',text=tr('Poruke','Messages'))
        table.column('sender',width=250,stretch=False)
        table.column('count',width=72,stretch=False,anchor='w')
        scroll=ttk.Scrollbar(pane,command=table.yview)
        table.configure(yscrollcommand=scroll.set)
        scroll.pack(side='right',fill='y')
        table.pack(fill='x',expand=True)
        for (name,phone), count in senders.most_common():
            table.insert('','end',values=(' · '.join(filter(None,(name,phone))),count))
        if missing:
            ttk.Label(self,text=tr('Bez prepoznatog datuma','Unknown date')+f': {missing}').pack(anchor='w')
        if not self.bounds:
            return
        tools=ttk.Frame(self)
        tools.pack(fill='x',pady=6)
        ttk.Label(tools,text=tr('Razmenjene poruke kroz vreme','Messages over time')).pack(side='left')
        self.period=ttk.Combobox(tools,state='readonly',width=10,values=(tr('Nedeljno','Weekly'),tr('Dnevno','Daily'),tr('Mesečno','Monthly')))
        self.year=ttk.Combobox(tools,state='readonly',width=14,values=(tr('Cela istorija','Entire history'),*range(self.bounds[0].year,self.bounds[1].year+1)))
        for box in (self.period,self.year):
            box.current(0)
            box.pack(side='left',padx=4)
            box.bind('<<ComboboxSelected>>',self.draw)
        self.detail=ttk.Label(self)
        self.detail.pack(side='bottom',anchor='w')
        self.chart=tk.Canvas(self,height=140,background='white',highlightthickness=0)
        self.chart.pack(fill='both',expand=True)
        self.chart.bind('<Configure>',self.draw)
        self.chart.bind('<Motion>',self.hover)

    def draw(self,event=None):
        start,end=self.bounds
        if self.year.current()>0:
            y=int(self.year.get())
            start,end=max(start,date(y,1,1)),min(end,date(y,12,31))
        self.step=(7,1,0)[self.period.current()]
        self.start,self.end=start,end
        self.base=start-timedelta(days=start.weekday() if self.step==7 else 0)
        def index(d):
            if self.step==0:return (d.year-start.year)*12+d.month-start.month
            return (d-self.base).days//self.step
        self.bins=[0]*(index(end)+1)
        for d,n in self.days.items():
            if start<=d<=end:self.bins[index(d)]+=n
        c=self.chart
        c.delete('all')
        bottom=max(30,c.winfo_height()-24)
        self.width=max(1,c.winfo_width()-52)/len(self.bins)
        peak=max(1,max(self.bins))
        c.create_text(2,8,text=str(peak),anchor='nw')
        c.create_line(42,bottom,c.winfo_width()-8,bottom,fill='#8a959e')
        for i,n in enumerate(self.bins):
            if n:
                x=42+(i+.5)*self.width
                c.create_line(x,bottom,x,bottom-(bottom-14)*n/peak,width=max(1,self.width*.8),fill='#205e83')
        c.create_text(42,bottom+2,text=start.strftime('%d.%m.%Y'),anchor='nw')
        c.create_text(c.winfo_width()-8,bottom+2,text=end.strftime('%d.%m.%Y'),anchor='ne')
        self.detail.configure(text=tr('Ukupno u periodu','Total in range')+f': {sum(self.bins)}')

    def hover(self,event):
        if not hasattr(self,'bins'):return
        i=max(0,min(len(self.bins)-1,int((event.x-42)/self.width)))
        d=self.base+timedelta(days=i*self.step)
        label=max(self.start,d).strftime('%d.%m.%Y')
        if self.step==0:
            year,month=divmod(self.start.year*12+self.start.month-1+i,12)
            label=f'{month+1:02d}.{year}'
        if self.step==7:label+=' – '+min(self.end,d+timedelta(days=6)).strftime('%d.%m.%Y')
        self.detail.configure(text=f'{label} · {self.bins[i]}')
