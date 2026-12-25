import unittest
from datetime import datetime, timezone

from app.services.ai.date_extractor import DateExtractor


class DateTests(unittest.TestCase):
    def check(self, query, year, month, day):
        self.assertEqual(DateExtractor().extract_date(query),
                         datetime(year, month, day, 12, tzinfo=timezone.utc))

    def test_event_count(self):
        self.check("5 events on 12 March 2025", 2025, 3, 12)

    def test_hindi(self):
        self.check("५ घटनाएँ २९ फरवरी २०२४ की", 2024, 2, 29)

    def test_month_first(self):
        self.check("मार्च 15, 2025", 2025, 3, 15)

    def test_year_first(self):
        self.check("2025 MAR 15", 2025, 3, 15)

    def test_month_only(self):
        self.check("5 events in December 2025", 2025, 12, 1)

    def test_numeric(self):
        for query in ("2024-02-29", "29/2/2024", "29-02-2024"):
            with self.subTest(query=query):
                self.check(query, 2024, 2, 29)

    def test_invalid(self):
        for query in ("market 2025", "112/03/2025", "2025-03-111",
                      "29 February 2023", "31/04/2024", "today", "2025"):
            with self.subTest(query=query):
                self.assertIsNone(DateExtractor().extract_date(query))

    def test_separated_month_year(self):
        self.check("मार्च में 2025", 2025, 3, 1)
