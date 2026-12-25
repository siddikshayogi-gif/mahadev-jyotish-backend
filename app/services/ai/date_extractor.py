"""Date Extractor Utility.

Extracts specific dates from user natural language queries for historical or future lookup.
"""

import re
from datetime import datetime, timezone
from typing import Optional

# Month name mapping
MONTHS_HI = {
    "january": 1, "jan": 1, "जनवरी": 1,
    "february": 2, "feb": 2, "फरवरी": 2,
    "march": 3, "mar": 3, "मार्च": 3,
    "april": 4, "apr": 4, "अप्रैल": 4,
    "may": 5, "मई": 5,
    "june": 6, "jun": 6, "जून": 6,
    "july": 7, "jul": 7, "जुलाई": 7,
    "august": 8, "aug": 8, "अगस्त": 8,
    "september": 9, "sep": 9, "सितंबर": 9, "सितम्बर": 9,
    "october": 10, "oct": 10, "अक्टूबर": 10,
    "november": 11, "nov": 11, "नवंबर": 11, "नवम्बर": 11,
    "december": 12, "dec": 12, "दिसंबर": 12, "दिसम्बर": 12
}

class DateExtractor:
    """Extracts target dates from question text (English or Hindi)."""

    def extract_date(self, question: str) -> Optional[datetime]:
        q_lower = question.lower()

        # 1. DD/MM/YYYY or DD-MM-YYYY
        match = re.search(r'(?<!\d)(\d{1,2})[/-](\d{1,2})[/-](\d{4})(?!\d)', q_lower)
        if match:
            try:
                day, month, year = map(int, match.groups())
                return datetime(year, month, day, 12, 0, tzinfo=timezone.utc)
            except ValueError:
                pass

        # 2. YYYY-MM-DD
        match = re.search(r'(?<!\d)(\d{4})-(\d{1,2})-(\d{1,2})(?!\d)', q_lower)
        if match:
            try:
                year, month, day = map(int, match.groups())
                return datetime(year, month, day, 12, 0, tzinfo=timezone.utc)
            except ValueError:
                pass

        # Match the day next to the month so unrelated counts stay separate.
        for pattern in TEXT_DATES:
            match = pattern.search(q_lower)
            if match:
                return make_date(match)

        # Keep the month/year fallback for conversational wording.
        month = MONTH.search(q_lower)
        year = YEAR.search(q_lower)
        if month and year:
            return datetime(int(year["year"]), MONTHS_HI[month["month"]], 1,
                            12, tzinfo=timezone.utc)
        return None


# Include Devanagari combining marks when checking word boundaries.
_month = r"(?<![\w\u0900-\u097f])(?P<month>" + "|".join(map(re.escape, MONTHS_HI)) + r")(?![\w\u0900-\u097f])"
_year = r"\b(?P<year>(?:19|20|१९|२०)\d{2})\b"
_day = r"\b(?P<day>\d{1,2})\b"
MONTH = re.compile(_month)
YEAR = re.compile(_year)
TEXT_DATES = (
    re.compile(rf"{_day}\s+{_month},?\s+{_year}"),
    re.compile(rf"{_month}\s+{_day},?\s+{_year}"),
    re.compile(rf"{_year}\s+{_month}\s+{_day}"),
)


def make_date(match: re.Match) -> Optional[datetime]:
    try:
        return datetime(int(match["year"]), MONTHS_HI[match["month"]],
                        int(match["day"]), 12, tzinfo=timezone.utc)
    except ValueError:
        return None
