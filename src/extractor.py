import re
from typing import Optional
from src.experience import calculate_experience
from src.skills import extract_skills
from datetime import date

def extract_email(text: str) -> Optional[str]:

    pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"

    matches = re.findall(pattern, text)

    return matches[0] if matches else None

def extract_name(text: str) -> Optional[str]:

    lines = [line.strip() for line in text.splitlines() if line.strip()]

    for line in lines[:5]:
        if extract_email(line):
            continue

        if line.lower() in {
            "resume",
            "curriculum vitae",
            "cv",
            "profile"
        }:
            continue

        if re.search(r"\d{5,}", line):
            continue

        if re.fullmatch(r"[A-Za-z]+(?:[ '-][A-Za-z]+)*", line):
            return line

    return None

def extract_resume(text: str, as_of: Optional[date] = None) -> dict:
    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "total_years_experience": calculate_experience(
            text, as_of=as_of
        ),
        "skills": extract_skills(text)
    }

if __name__ == "__main__":
    sample_resume = """
    Rahul Sharma
    Email: rahul@gmail.com

    Software Engineer
    ABC Technologies

    January 2021 - December 2024

    Skills: Python, Django, SQL, AWS
    """

    result = extract_resume(sample_resume)

    import json
    print(json.dumps(result, indent=4))

