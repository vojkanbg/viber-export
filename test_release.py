import csv
import runpy
import tempfile
import time
import tkinter as tk
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from viewer import ConversationViewer
import html_export


class ReleaseTest(unittest.TestCase):
    def test_zip_view_and_exports(self):
        app_module = runpy.run_path(str(Path(__file__).with_name("ViberExport.pyw")))
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            archive = base / "input.zip"
            with zipfile.ZipFile(archive, "w") as z:
                z.writestr("Primer.csv", "03/03/2026,12:00:00,Primer,,Ћирилица 😀 <tekst>\n03/03/2026,12:01:00,Primer,,Photo message")
            root = tk.Tk()
            self.addCleanup(root.destroy)
            errors = []
            root.report_callback_exception = lambda *error: errors.append(error)
            app = app_module["App"](root)
            with patch("tkinter.filedialog.askopenfilename", return_value=str(archive)):
                app.pick_zip()

            def wait_until(condition):
                deadline = time.monotonic() + 10
                while not condition() and time.monotonic() < deadline and not errors:
                    root.after(15, root.quit)
                    root.mainloop()
                self.assertFalse(errors, errors)
                self.assertTrue(condition())

            wait_until(lambda: bool(app.list.get_children()))
            opened = []
            def capture(*args):
                opened.append(ConversationViewer(*args))
            with patch.dict(app.open_chat.__globals__, ConversationViewer=capture):
                app.open_chat(app.list.get_children()[0])
                wait_until(lambda: bool(opened))
            view = opened[0]
            self.assertEqual(len(view.tree.get_children()), 2)
            view.order.current(1)
            view.order.event_generate("<<ComboboxSelected>>")
            root.update()
            self.assertEqual(view.tree.get_children(), ("1","0"))
            view.order.current(0)
            view.order.event_generate("<<ComboboxSelected>>")
            root.update()
            self.assertEqual(view.tree.get_children(), ("0","1"))
            for ext in ("csv", "xlsx", "html"):
                output = base / ("output." + ext)
                with patch("tkinter.filedialog.asksaveasfilename", return_value=str(output)), patch.object(html_export, "options", return_value=(False, False)):
                    if ext == "html":
                        view.save_html()
                        wait_until(lambda: str(output) in view.feedback.get())
                    else:
                        view.save(ext)
                if ext == "csv":
                    with output.open(encoding="utf-8-sig", newline="") as stream:
                        self.assertEqual(list(csv.reader(stream))[-2][-1], "Ћирилица 😀 <tekst>")
                elif ext == "xlsx":
                    with zipfile.ZipFile(output) as book:
                        self.assertIn("Ћирилица", book.read("xl/worksheets/sheet1.xml").decode())
                else:
                    page = output.read_text(encoding="utf8")
                    self.assertIn("Ћирилица 😀 &lt;tekst&gt;", page)
                    self.assertNotIn("Photo message", page)
