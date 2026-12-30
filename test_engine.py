import unittest
from engine import assess


class TestBakery(unittest.TestCase):
    def check_case(self, **changes):
        profile = dict(status="New", pan="Yes", aadhaar="Yes", gst="No")
        return assess({**profile, **changes})

    def test_new(self):
        self.assertEqual(self.check_case()["action"], "Mock application summary")

    def test_unknown(self):
        self.assertEqual(assess({})["route"], "Confirm history first")

    def test_existing(self):
        self.assertEqual(self.check_case(status="Existing Udyam")["route"], "Review existing registration")

    def test_legacy(self):
        self.assertEqual(self.check_case(status="Legacy")["route"], "Legacy re-registration")

    def test_missing(self):
        self.assertIn("PAN", self.check_case(pan="No")["questions"][0])

    def test_gst(self):
        self.assertEqual(self.check_case(gst="Unknown")["action"], "Mock referral")

    def test_conflict(self):
        self.assertEqual(self.check_case(status="Conflicting")["action"], "Mock referral")

    def test_required_gstin(self):
        self.assertEqual(self.check_case(gst="Yes", gstin="No")["action"], "Needs clarification")
