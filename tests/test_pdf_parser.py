import unittest

from backend.utils.pdf_parser import _extract_with_regex


class ExtractInvoiceDateTests(unittest.TestCase):
    def test_iso_date_keeps_four_digit_year(self):
        data = _extract_with_regex("Invoice Number: INV-1001\nDate: 2026-03-14")

        self.assertEqual(data.date, "2026-03-14")


if __name__ == "__main__":
    unittest.main()
