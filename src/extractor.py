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
    import json
    import sys
    from pathlib import Path

    if len(sys.argv) > 1:
        resume_path = Path(sys.argv[1])
    else:
        resume_path = Path("data/resumes/sample.txt")

    if not resume_path.exists():
        print(f"Error: File not found: {resume_path}")
        sys.exit(1)

    resume_text = resume_path.read_text(encoding="utf-8")

    result = extract_resume(resume_text)

    print(json.dumps(result, indent=4))
