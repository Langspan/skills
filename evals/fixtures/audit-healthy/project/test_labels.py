import unittest

from labels import display_label


class TicketLabels(unittest.TestCase):
    def test_known_priorities(self):
        self.assertEqual(display_label("normal"), "Normal priority")
        self.assertEqual(display_label("urgent"), "Urgent")

    def test_unknown_code_keeps_original_text(self):
        self.assertEqual(display_label("URGENT"), "URGENT")
