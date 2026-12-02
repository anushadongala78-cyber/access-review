from io import StringIO
import unittest
from review import review


class AccessTests(unittest.TestCase):
    def test_tracks_missing_extra_and_unknown_without_changing_access(self):
        records = StringIO('account,role,permission\na,reader,admin\nb,unknown,read\nc,guest,\n')
        self.assertEqual(review({'reader': ['read'], 'guest': []}, records), [
            {'account': 'a', 'permission': 'admin', 'status': 'extra'},
            {'account': 'a', 'permission': 'read', 'status': 'missing'},
            {'account': 'b', 'role': 'unknown', 'status': 'unknown_role'},
        ])

    def test_refuses_conflicting_roles(self):
        records = StringIO('account,role,permission\na,reader,read\na,guest,\n')
        with self.assertRaisesRegex(ValueError, 'consistent role'):
            review({'reader': ['read'], 'guest': []}, records)
