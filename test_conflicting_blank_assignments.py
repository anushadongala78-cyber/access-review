import unittest
from io import StringIO
from review import review


class ChangeTests(unittest.TestCase):
    def test_conflict_is_detected_in_either_row_order(self):
        for rows in ['a,reader,\na,reader,read\n', 'a,reader,read\na,reader,\n']:
            with self.subTest(rows=rows), self.assertRaisesRegex(ValueError, 'empty row conflicts'):
                review({'reader': ['read']}, StringIO('account,role,permission\n' + rows))
