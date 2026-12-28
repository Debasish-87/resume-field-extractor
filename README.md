# Resume Field Extractor

A Python-based tool that extracts structured information from plain-text resumes.

## Features

Extracts the following fields:
- Name
- Email
- Total years of experience
- Skills

## Project Structure

```text
resume-field-extractor/
├── data/
│   ├── expected/
│   │   └── ground_truth.json
│   └── resumes/
├── results/
│   └── evaluation.json
├── src/
│   ├── extractor.py
│   ├── experience.py
│   ├── skills.py
│   └── evaluator.py
├── tests/
├── NOTES.md
├── README.md
└── requirements.txt
```

## Setup

Clone the repository and enter the project directory.

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Extractor

```bash
python -m src.extractor
```

The example prints extracted fields as JSON.

The extraction logic can also be imported and used with plain-text resume content:

```python
from src.extractor import extract_resume

with open("resume.txt", "r", encoding="utf-8") as file:
    resume_text = file.read()

result = extract_resume(resume_text)
print(result)
```

## Run Tests

```bash
python -m pytest -v
```

## Run Evaluation

```bash
python -m src.evaluator
```

This command:
1. Loads the 20 synthetic resumes.
2. Loads manually prepared expected outputs.
3. Runs the extractor on every resume.
4. Calculates accuracy for each field.
5. Calculates skill precision, recall, and F1.
6. Reports the worst observed failures.
7. Saves the evaluation report to `results/evaluation.json`.

The evaluation uses a fixed reference date so that experience calculations involving "Present" remain reproducible.

## Evaluation Results

| Metric | Baseline |
|---|---:|
| Name accuracy | 100% |
| Email accuracy | 100% |
| Experience accuracy | 95% |
| Skills accuracy | 95% |
| Skills precision | 100% |
| Skills recall | 98.72% |
| Skills F1 | 99.35% |

See [NOTES.md](NOTES.md) for design decisions, limitations, failure analysis, and the attempted experiment.

## Approach

This project uses Python regular expressions and dictionary-based skill matching. It does not require an external LLM API.