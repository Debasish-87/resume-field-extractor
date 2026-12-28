
from datetime import date

from src.experience import (
    calculate_experience,
    merge_intervals,
    extract_date_ranges
)


def test_four_years_experience():
    resume = "Software Engineer: January 2021 - December 2024"

    assert calculate_experience(
        resume,
        as_of=date(2026, 12, 28)
    ) == 4.0


def test_present_date():
    resume = "Developer: January 2024 - Present"

    assert calculate_experience(
        resume,
        as_of=date(2026, 12, 28)
    ) == 3.0


def test_overlapping_jobs():
    resume = """
    Job A: January 2021 - December 2022
    Job B: January 2022 - December 2023
    """

    assert calculate_experience(
        resume,
        as_of=date(2026, 12, 28)
    ) == 3.0


def test_no_experience():
    assert calculate_experience("Fresh graduate") == 0.0


def test_invalid_date_range():
    resume = "Developer: December 2024 - January 2021"

    assert calculate_experience(
        resume,
        as_of=date(2026, 12, 28)
    ) == 0.0


def test_merge_intervals():
    intervals = [
        (24252, 24263),
        (24258, 24275),
        (24276, 24287)
    ]

    assert merge_intervals(intervals) == [
        (24252, 24287)
    ]

