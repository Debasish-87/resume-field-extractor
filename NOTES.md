# Engineering Notes

## Approach

I built a rule-based resume field extractor using Python's regular expressions and a predefined skill dictionary.

The extractor reads plain-text resume content and returns:
- Name
- Email
- Total years of experience
- Skills

I chose this approach instead of an LLM or external API because the task is small, the output fields are structured, and a deterministic solution is easier to test and reproduce.

## Design Decisions

### 1. Rule-based extraction instead of an LLM

I used regular expressions for email and name extraction.

An LLM could handle more varied resume formats, but it would introduce additional complexity, possible nondeterministic output, and API or model dependencies.

### 2. Merge overlapping employment periods

I merge overlapping employment date ranges before calculating total experience.

For example, if two jobs overlap, the same months should not be counted twice.

A simple sum of individual job durations would overestimate experience.

## Evaluation

I created a synthetic evaluation dataset of 20 resumes and manually wrote the expected outputs.

Baseline results:

| Field / Metric | Result |
|---|---:|
| Name accuracy | 100% |
| Email accuracy | 100% |
| Experience accuracy | 95% |
| Skills exact-match accuracy | 95% |
| Skills precision | 100% |
| Skills recall | 98.72% |
| Skills F1 | 99.35% |

The evaluation can be reproduced using:

`python -m src.evaluator`

## Worst Failure Cases

Only two resumes produced incorrect fields:

1. `resume_11.txt`: The experience extractor does not currently support year-only date ranges. Expected: 3.0 years; actual: 0.0 years.
2. `resume_13.txt`: The skill extractor did not identify standalone "Go" as a programming language. Expected skills included Go, Rust, and Docker; actual skills included Rust and Docker.

The evaluator reports the actual failures rather than inventing additional failure cases.

## Experiment That Did Not Improve Overall Accuracy

I attempted to add the standalone "go" alias to the Go programming language skill.

Baseline:
- Precision: 100%
- Recall: 98.72%
- F1: 99.35%
- Exact-match skill accuracy: 95%

After adding the alias:
- Precision: 98.73%
- Recall: 100%
- F1: 99.36%
- Exact-match skill accuracy: 95%

The change recovered the Go skill in one resume, but incorrectly detected the ordinary word "go" in the sentence "Willing to go onsite."

This introduced one false positive while removing one false negative. Exact-match accuracy remained unchanged, so I reverted the change.

Lesson: Broad aliases can improve recall while reducing precision.

## Known Limitations

- Year-only employment date ranges are not supported.
- Name extraction relies on the first few non-empty lines and may fail with unusual resume layouts.
- Skill extraction depends on a predefined dictionary and may miss unknown skills or ambiguous aliases.
- The evaluation uses synthetic resumes, so results may not represent performance on real-world resumes.

## What I Would Improve With One More Day

- Add support for year-only employment date ranges.
- Improve name extraction for different resume layouts.
- Expand the skill dictionary and handle ambiguous terms more carefully.
- Test against a larger collection of real-world resumes.
- Add PDF-to-text input support as an additional feature.
