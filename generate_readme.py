
from pathlib import Path

README_FILE = Path("README.md")

readme_content = """# CV Screening Automation

An AI-powered CV screening workflow built with n8n, OpenRouter, and Google Sheets.

## Overview

This project automates the initial CV screening process by extracting candidate information and evaluating candidates based on the position they apply for.

## Workflow Features

- Automatically retrieves candidate submissions from Google Sheets.
- Downloads uploaded CV files.
- Extracts text from CV documents.
- Uses AI to extract candidate information.
- Evaluates candidates based on the applied position.
- Assigns a score from 0 to 100.
- Classifies candidates as PASS or FAIL.
- Stores screening results in Google Sheets.

## Information Extracted

The workflow extracts:

- Full name
- Email
- Phone number
- Education
- Work experience
- Skills
- Projects
- LinkedIn profile

## Evaluation Criteria

The AI evaluator assesses candidates based on:

- Education
- Relevant work experience
- Relevant skills
- Projects

Scoring rules:

- PASS: Score >= 70
- FAIL: Score < 70

The AI is instructed not to invent information that is not available in the CV.

## Technology Stack

- n8n — Workflow automation
- OpenRouter — AI model integration
- Google Sheets — Candidate data and screening results
- Python — Workflow sanitization and README generation

## Project Structure

```text
CV-Screening-Automation/
├── workflow/
│   └── CV-Screening-Automation.json
├── sanitize_workflow.py
├── generate_readme.py
└── README.md
```

## Setup

1. Import the sanitized workflow JSON into your n8n instance.
2. Configure your Google Sheets credentials.
3. Select your own Google Spreadsheet and worksheet.
4. Configure your OpenRouter API credentials.
5. Review the workflow nodes and their settings.
6. Test using dummy candidate data before production use.

## Security Notice

The workflow JSON shared in this repository is intended to be sanitized.

Do not publish:
- API keys
- Credentials
- Private candidate information
- Original workflow exports containing sensitive data

## Disclaimer

This project is a portfolio demonstration of AI-powered workflow automation. Screening results should be reviewed by a human recruiter before making hiring decisions.
"""

README_FILE.write_text(readme_content, encoding="utf-8")

print("README berhasil dibuat!")
print("Lokasi:", README_FILE.resolve())
