import unittest
from main import audit_text

GOOD = "0 HEAD\n0 @I1@ INDI\n1 FAMS @F1@\n0 @I2@ INDI\n0 @F1@ FAM\n1 HUSB @I1@\n1 WIFE @I2@\n0 TRLR\n"

class GedcomTests(unittest.TestCase):
    def test_valid_links(self):
        self.assertTrue(audit_text(GOOD)["valid"])
    def test_missing_person(self):
        self.assertFalse(audit_text(GOOD.replace("@I2@", "@I9@", 1))["valid"])
    def test_duplicate_xref(self):
        self.assertFalse(audit_text(GOOD.replace("0 @I2@ INDI", "0 @I1@ INDI"))["valid"])

if __name__ == "__main__":
    unittest.main()
