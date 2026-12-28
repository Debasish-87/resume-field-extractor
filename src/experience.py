
import re
from datetime import date
from typing import Optional


MONTHS = {
    "jan": 1, "january": 1,
    "feb": 2, "february": 2,
    "mar": 3, "march": 3,
    "apr": 4, "april": 4,
    "may": 5,
    "jun": 6, "june": 6,
    "jul": 7, "july": 7,
    "aug": 8, "august": 8,
    "sep": 9, "sept": 9, "september": 9,
    "oct": 10, "october": 10,
    "nov": 11, "november": 11,
    "dec": 12, "december": 12
}


def parse_date(value: str) -> Optional[tuple[int, int]]:
    """
    Parse month-year values such as:
    Jan 2021, January 2021, 01/2021.
    """
    value = value.strip().lower()

    match = re.fullmatch(
        r"([a-z]+)\s+(\d{4})",
        value
    )

    if match:
        month_name, year = match.groups()
        month = MONTHS.get(month_name)

        if month:
            return int(year), month

    match = re.fullmatch(
        r"(\d{1,2})/(\d{4})",
        value
    )

    if match:
        month, year = map(int, match.groups())

        if 1 <= month <= 12:
            return year, month

    return None


def extract_date_ranges(
    text: str,
    as_of: Optional[date] = None
) -> list[tuple[int, int]]:
    """
    Extract employment date ranges from resume text.
    Returns inclusive (start_month, end_month) intervals.
    """

    if as_of is None:
        as_of = date.today()

    month_pattern = (
        r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|"
        r"Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|"
        r"Aug(?:ust)?|Sep(?:t(?:ember)?)?|"
        r"Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
        r"\s+\d{4}"
        r"|\d{1,2}/\d{4}"
    )

    end_pattern = (
        rf"(?:{month_pattern}|Present|Current|Now)"
    )

    range_pattern = re.compile(
        rf"({month_pattern})\s*"
        rf"(?:-|–|—|to)\s*"
        rf"({end_pattern})",
        re.IGNORECASE
    )

    ranges = []

    current_month = as_of.year * 12 + as_of.month - 1

    for match in range_pattern.finditer(text):
        start = parse_date(match.group(1))
        end_text = match.group(2).strip().lower()

        if end_text in {"present", "current", "now"}:
            end = (as_of.year, as_of.month)
        else:
            end = parse_date(end_text)

        if start is None or end is None:
            continue

        start_month = start[0] * 12 + start[1] - 1
        end_month = end[0] * 12 + end[1] - 1

        if start_month > end_month:
            continue

        if end_month > current_month:
            continue

        ranges.append((start_month, end_month))

    return ranges


def merge_intervals(
    intervals: list[tuple[int, int]]
) -> list[tuple[int, int]]:
    """
    Merge overlapping or consecutive employment intervals.
    """

    if not intervals:
        return []

    intervals = sorted(intervals)

    merged = [intervals[0]]

    for start, end in intervals[1:]:
        previous_start, previous_end = merged[-1]

        if start <= previous_end + 1:
            merged[-1] = (
                previous_start,
                max(previous_end, end)
            )
        else:
            merged.append((start, end))

    return merged


def calculate_experience(
    text: str,
    as_of: Optional[date] = None
) -> float:
    """
    Calculate total unique employment experience in years.
    """

    intervals = extract_date_ranges(text, as_of)

    merged = merge_intervals(intervals)

    total_months = sum(
        end - start + 1
        for start, end in merged
    )

    return round(total_months / 12, 2)

