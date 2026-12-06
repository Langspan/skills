import unittest

from pricing import ticket_total


class TicketPrices(unittest.TestCase):
    def test_regular_price(self):
        self.assertEqual(ticket_total(2), 1000)

    def test_group_price_at_ten(self):
        self.assertEqual(ticket_total(10), 4500)
