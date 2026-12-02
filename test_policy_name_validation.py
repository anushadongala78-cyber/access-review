import unittest
from review import review


class ChangeTests(unittest.TestCase):
    def test_rejects_invalid_policy_names_before_reading_export(self):
        for policy in [{1: ['read']}, {'reader ': ['read']}, {'reader': [' read']}]:
            with self.subTest(policy=policy), self.assertRaisesRegex(ValueError, 'mapping roles'):
                review(policy, [])
