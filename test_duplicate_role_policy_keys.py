import unittest
import json
from review import unique_policy_fields


class ChangeTests(unittest.TestCase):
    def test_same_role_cannot_be_defined_twice(self):
        with self.assertRaisesRegex(ValueError, 'duplicate role policy key'):
            json.loads('{"reader":["read"],"reader":["write"]}', object_pairs_hook=unique_policy_fields)
