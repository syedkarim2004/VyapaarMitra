import unittest
from unittest.mock import patch
from engine import assess
from sources import SOURCES


class Evidence(unittest.TestCase):
    def test_aadhaar(self):
        for value, expected in [('Yes','Reported present'), ('No','Missing'), ('Unknown','Unresolved')]:
            result = assess(dict(status='New', aadhaar=value, pan='Yes', gst='No'))
            self.assertIn(dict(item='Aadhaar', state=expected, source='A'), result['checklist'])

    def test_unknown_owner(self):
        self.assertEqual(assess(dict(records=['New']))['route'], 'Confirm history first')

    def test_conflicting_documents(self):
        for records in [['New', 'Legacy'], ['Existing Udyam','New','New']]:
            self.assertEqual(assess(dict(records=records))['action'], 'Mock referral')

    def test_untrusted_values(self):
        for records in [['invalid'], ['Legacy']*4, 'New']:
            with self.assertRaises(ValueError):
                assess(dict(records=records))
        self.assertEqual(assess(dict(pan='FAKE_ID'))['facts']['pan'], 'Unknown')

    def test_unmapped_rule(self):
        with patch.dict(SOURCES, {}, clear=True), self.assertRaises(ValueError):
            assess(dict(status='New'))

    def test_evidence(self):
        for status in ['Existing Udyam','Legacy','New','Conflicting','Unknown']:
            result=assess(dict(status=status))
            for row in result['checklist']:
                ref=result['evidence'][row['source']]
                self.assertTrue(ref['url'].startswith('https://'))
                self.assertTrue(ref['clause'] and ref['effective'] and ref['test'])
