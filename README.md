# Resume Field Extractor

A Python-based tool that extracts structured information from plain-text resumes and returns the results in JSON format.

## Features

Extracts the following fields:

- Name
- Email
- Total years of experience
- Skills

Additional capabilities:

- Command-line input for custom TXT resume files.
- Email extraction using regular expressions.
- Employment duration calculation with overlapping date handling.
- Dictionary-based skill extraction.
- JSON output.
- Reproducible evaluation on 20 synthetic resumes.
- Unit tests using pytest.

## Project Structure

```text
resume-field-extractor/
├── data/
│   ├── expected/
│   │   └── ground_truth.json
│   └── resumes/
│       ├── resume_01.txt
│       ├── ...
│       ├── resume_20.txt
│       └── sample.txt
├── results/
│   └── evaluation.json
├── src/
│   ├── __init__.py
│   ├── extractor.py
│   ├── experience.py
│   ├── skills.py
│   └── evaluator.py
├── tests/
│   ├── test_experience.py
│   ├── test_extractor.py
│   └── test_skills.py
├── NOTES.md
├── README.md
└── requirements.txt
```

## Requirements

- Python 3.10 or newer
- pip

## Setup

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/resume-field-extractor.git
cd resume-field-extractor
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Extractor

### 1. Run with the default sample resume

```bash
python -m src.extractor
```

By default, the extractor reads:

```text
data/resumes/sample.txt
```

### 2. Run with a custom resume file

```bash
python -m src.extractor data/resumes/resume_01.txt
```

You can provide the path to any existing plain-text resume:

```bash
python -m src.extractor path/to/your_resume.txt
```

The extractor reads the file and prints the extracted information as JSON.

If the specified file does not exist, it displays a file-not-found error.

## Example JSON Output

```json
{
    "name": "Rahul Sharma",
    "email": "rahul@gmail.com",
    "total_years_experience": 4.0,
    "skills": [
        "Python",
        "Django",
        "SQL",
        "AWS"
    ]
}
```

## Use as a Python Module

The extraction function can also be imported and used directly:

```python
from src.extractor import extract_resume

with open("resume.txt", "r", encoding="utf-8") as file:
    resume_text = file.read()

result = extract_resume(resume_text)

print(result)
```

## Run Tests

Execute the unit test suite:

```bash
python -m pytest -v
```

The tests cover:

- Experience calculation.
- Current employment dates.
- Overlapping employment periods.
- Invalid date ranges.
- Skill extraction.
- Case-insensitive matching.
- Skill aliases.
- Duplicate prevention.
- Substring false-positive prevention.

## Run Evaluation

Run the complete evaluation with one command:

```bash
python -m src.evaluator
```

The evaluator:

1. Loads the 20 synthetic resumes.
2. Loads manually prepared ground-truth JSON.
3. Runs the extractor on each resume.
4. Calculates accuracy for each field.
5. Calculates skill precision, recall, and F1 score.
6. Reports the worst observed failures.
7. Saves the evaluation report to `results/evaluation.json`.

A fixed reference date is used so that experience calculations involving "Present" remain reproducible.

## Evaluation Results

Baseline evaluation on 20 synthetic resumes:

| Metric | Result |
|---|---:|
| Name accuracy | 100% |
| Email accuracy | 100% |
| Experience accuracy | 95% |
| Skills exact-match accuracy | 95% |
| Skills precision | 100% |
| Skills recall | 98.72% |
| Skills F1 score | 99.35% |


See [NOTES.md](NOTES.md) for detailed design decisions, failure analysis, known limitations, and the attempted experiment.

