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

NEW_STYLE = (
    '<p><i class="fa fa-map-marker" style="color:#2c88c5;"></i> <b class="badge badge-danger clipboard">#24961</b>  '
    '<a data-rel="tooltip" data-original-title="DU LỊCH TRUNG QUỐC: THƯỢNG HẢI - Ô TRẤN" target="_blank" '
    'href="/du-lich-trung-quoc-thuong-hai-hang-chau-o-tran-6-9g"> <b>TRUNG QUỐC</b></a> '
    '<span class="label label-danger">[TẾT]</span></p>'
    '<p><i class="fa fa-star"></i> Mã Lịch: <b>TQ151126TH9G</b></p>'
    '<motdong><p><i class="fa fa-clock-o"></i> 6N5D</p></motdong>'
    '<p><i class="fa fa-download"></i> <a  href="/Uploads/files/Tour/2026/10/CT.pdf"> <b>Chương trình</b></a></p>'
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

    def test_new_markup_parses(self):
        self.check(NEW_STYLE)
        r = sync.extract_row({'Id': '1', 'TourShow': NEW_STYLE})
        self.assertEqual(r['dip'], 'TẾT')
        self.assertEqual(r['pdf'], '/Uploads/files/Tour/2026/10/CT.pdf')

    def test_skeleton_hides_file_names(self):
        sk = sync.markup_skeleton(NEW_STYLE)
        self.assertNotIn('CT.pdf', sk)
        self.assertNotIn('thuong-hai', sk)

    def test_skeleton_hides_text(self):
        sk = sync.markup_skeleton(OLD_STYLE)
        self.assertNotIn('THƯỢNG', sk)
        self.assertNotIn('25094', sk)

if __name__ == '__main__':
    unittest.main()
