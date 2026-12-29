import os
import sys
import tempfile
import unittest
from datetime import datetime, timezone

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from incident_toolkit import core

WHEN = datetime(2026, 12, 29, 14, 5, tzinfo=timezone.utc)


class TestCore(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.folder = core.start_incident(
            self.tmp.name, "Checkout latency!", "sev2", "aveen", when=WHEN)

    def tearDown(self):
        self.tmp.cleanup()

    def test_slugify(self):
        self.assertEqual(core.slugify("Checkout latency!"), "checkout-latency")
        with self.assertRaises(ValueError):
            core.slugify("!!!")

    def test_folder_name_and_header(self):
        self.assertTrue(self.folder.endswith("2026-12-29-checkout-latency"))
        header = core.parse_header(core.read_timeline(self.folder))
        self.assertEqual(header["title"], "Checkout latency!")
        self.assertEqual(header["severity"], "sev2")
        self.assertEqual(header["incident_commander"], "aveen")

    def test_bad_severity_rejected(self):
        with self.assertRaises(ValueError):
            core.start_incident(self.tmp.name, "x", "sev9", "aveen", when=WHEN)

    def test_log_entry_appends(self):
        core.log_entry(self.folder, "rolled back", kind="mitigation", when=WHEN)
        entries = core.timeline_entries(core.read_timeline(self.folder))
        self.assertEqual(len(entries), 2)
        self.assertIn("[mitigation] rolled back", entries[1])

    def test_log_entry_validates(self):
        with self.assertRaises(ValueError):
            core.log_entry(self.folder, "x", kind="blame")
        with self.assertRaises(ValueError):
            core.log_entry(self.folder, "   ")

    def test_postmortem_contains_timeline_and_sections(self):
        core.log_entry(self.folder, "rolled back", kind="mitigation", when=WHEN)
        path = core.render_postmortem(self.folder)
        text = open(path).read()
        self.assertIn("# Postmortem: Checkout latency!", text)
        self.assertIn("[mitigation] rolled back", text)
        self.assertIn("## Action items", text)
        self.assertIn("Blameless rule", text)


if __name__ == "__main__":
    unittest.main()
