import runpy
import tempfile
import unittest
from pathlib import Path
import tkinter as tk
from unittest.mock import patch

import languages
import html_export
from viewer import ConversationViewer


def descendants(widget):
    for child in widget.winfo_children():
        yield child
        yield from descendants(child)


class LanguageTest(unittest.TestCase):
    def test_pages(self):
        root=tk.Tk()
        self.addCleanup(root.destroy)
        app_class=runpy.run_path(str(Path(__file__).with_name('ViberExport.pyw')))['App']
        with tempfile.TemporaryDirectory() as temp, patch.dict('os.environ',LOCALAPPDATA=temp), patch('languages.webbrowser.open') as browser:
            for lang, label in [('sr','Doniraj'),('en','Donate'),('el','Δωρεά')]:
                def press(parent):
                    button=next(w for w in descendants(parent) if w.winfo_class()=='TButton' and w.cget('text')==label)
                    self.assertTrue(button.winfo_viewable())
                    button.invoke()
                    browser.assert_called_with(languages.PAYPAL)
                with patch.object(languages,'language',lang):
                    languages.launch(root,app_class)
                    buttons=[w for w in descendants(root) if w.winfo_class()=='TButton']
                    self.assertEqual([w.cget('text') for w in buttons],['Srpski','English','Ελληνικά'])
                    root.update()
                    self.assertGreaterEqual(root.winfo_width(),620)
                    self.assertTrue(all(b.cget('image') and b.winfo_viewable() for b in buttons))
                    buttons[['sr','en','el'].index(lang)].invoke()
                    root.update()
                    press(root)
                    rows=[('01/12/2026','12:00:00','Primer','','Poruka','Poruka')]
                    view=ConversationViewer(root,'Poruka',rows)
                    root.update()
                    press(view.win)
                    tabs=next(w for w in descendants(view.win) if w.winfo_class()=='TNotebook')
                    tabs.select(1)
                    root.update()
                    stats=tabs.nametowidget(tabs.select())
                    self.assertEqual(stats.bins,[1])
                    stats.period.current(1)
                    stats.period.event_generate('<<ComboboxSelected>>')
                    root.update()
                    self.assertEqual(stats.step,1)
                    self.assertEqual(sum(stats.bins),1)
                    stats.period.current(2)
                    stats.draw()
                    self.assertEqual(stats.bins,[1])
                    sender_table=next(w for w in descendants(stats) if w.winfo_class()=='Treeview')
                    self.assertEqual(sender_table.column('sender','width'),250)
                    tabs.select(0)
                    root.update()
                    long_text=('reč '*420)+'\nkraj'
                    view.rows[0]=(*rows[0][:4],long_text,long_text)
                    view.wrap.set(True)
                    view.refresh()
                    displayed=[view.tree.item(i,'values')[4] for i in view.tree.get_children()]
                    self.assertEqual(''.join(displayed),long_text.replace('\n',''))
                    view.tree.selection_set(view.tree.get_children()[-1])
                    self.assertEqual(view.chosen(),[0])
                    export=next(w for w in descendants(view.win) if w.winfo_class()=='Button')
                    self.assertTrue(export.winfo_viewable())
                    self.assertEqual(export.cget('fg'),'white')
                    link=next(w for w in descendants(root) if w.winfo_class()=='TEntry' and w.get().startswith('viber://'))
                    link.selection_range(0,'end')
                    self.assertTrue(link.selection_present())

                    def close_options():
                        dialog=next(w for w in view.win.winfo_children() if isinstance(w,tk.Toplevel))
                        self.assertFalse(any(w.winfo_class()=="TButton" and w.cget("text")==label for w in descendants(dialog)))
                        dialog.destroy()
                    root.after(150,close_options)
                    html_export.options(view.win)
                    page=Path(temp)/'test.html'
                    html_export.write_html(page,'Poruka',rows,True,False)
                    content=page.read_text(encoding='utf8')
                    self.assertIn('href="'+languages.PAYPAL+'"',content)
                    self.assertIn('>'+label+'</a>',content)
                    self.assertIn('<p>'+long_text+'</p>',content)
                    self.assertIn({'en':'Messages by sender','sr':'Poruke po pošiljaocu','el':'Μηνύματα ανά αποστολέα'}[lang],content)
                    view.close()
                    for child in root.winfo_children():child.destroy()
