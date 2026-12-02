import unittest
from io import StringIO
from review import review


class ChangeTests(unittest.TestCase):
    def test_reports_the_row_with_the_wrong_width(self):
        for row in ('a,reader', 'a,reader,read,unexpected'):
            with self.subTest(row=row), self.assertRaisesRegex(ValueError, 'line 2: unexpected column count'):
                review({'reader': ['read']}, StringIO('account,role,permission\n' + row + '\n'))
