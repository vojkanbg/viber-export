import unittest
from statistics_html import collect_stats, sender_table, summary


class AnnualCountsTest(unittest.TestCase):
    def test_years_and_export_filters(self):
        rows=[(d,'',name,'',text) for d,name,text in [
            ('31/12/2023','Ana','a'),('01/01/2025','Ana','b'),
            ('02/01/2025','Me','c'),('02/01/2025','Ana','Photo message'),
            ('','Me','d')]]
        included=lambda row:row[4]!='Photo message'
        senders,days,bounds,missing,annual=collect_stats(rows,included)
        headers,values=sender_table(senders,annual,bounds,missing)
        self.assertEqual(headers[2:],['2023','2024','2025','Bez datuma'])
        self.assertEqual(values,[['Ana',2,1,0,1,0],['Ja (Me)',2,0,0,1,1],['Ukupno',4,1,0,2,1]])
        self.assertIn('<th scope="row">Ukupno</th><td>4</td><td>1</td><td>0</td><td>2</td><td>1</td>',summary(rows,included))
