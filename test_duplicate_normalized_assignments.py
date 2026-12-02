import unittest
from io import StringIO
from review import review


class ChangeTests(unittest.TestCase):
    def test_duplicate_rows_are_idempotent(self):
        rows = StringIO('account,role,permission\na,reader,read\n a , reader , read \n')
        self.assertEqual(review({'reader': ['read']}, rows), [])
