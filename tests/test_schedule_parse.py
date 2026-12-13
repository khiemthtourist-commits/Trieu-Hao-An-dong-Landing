import sys
from pathlib import Path
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import sync_schedule as sync

OLD_STYLE = (
    '<a data-rel="tooltip" title="x"> <b>TRUNG QUỐC</b></a>'
    '<a href="#/DieuHanhTour/DatCho/ChiTiet/25094" class="t"> <b>THƯỢNG HẢI - Ô TRẤN</b></a>'
    '<p><i class="fa fa-clock-o"></i> 6N5D</p>'
    'Mã Lịch: <b class="blue">TQ151126TH9G</b>'
)
ENCODED = (
    '<a data-rel="tooltip" title="x"> <b>TRUNG QU&#7888;C</b></a>'
    '<a href="/DieuHanhTour/DatCho/ChiTiet/25094?tab=1" class="t"><b>TH&#431;&#7906;NG H&#7842;I - &#212; TR&#7844;N</b></a>'
    '<p><i class="fa fa-clock-o"></i> 6N5D</p>'
    'M&#227; L&#7883;ch: <span><b>TQ151126TH9G</b></span>'
)

class ParseTests(unittest.TestCase):
    def check(self, tour_show):
        r = sync.extract_row({'Id': '1', 'TourShow': tour_show})
        self.assertEqual(r['ten'], 'THƯỢNG HẢI - Ô TRẤN')
        self.assertEqual(r['maLich'], 'TQ151126TH9G')
        self.assertEqual(r['vung'], 'TRUNG QUỐC')

    def test_old_markup_still_parses(self):
        self.check(OLD_STYLE)

    def test_html_encoded_markup_parses(self):
        self.check(ENCODED)

    def test_skeleton_hides_text(self):
        sk = sync.markup_skeleton(OLD_STYLE)
        self.assertNotIn('THƯỢNG', sk)
        self.assertNotIn('25094', sk)

if __name__ == '__main__':
    unittest.main()
