# CV Screening Automation V2
An AI-powered CV screening workflow built with n8n to automate initial candidate evaluation, data processing, and screening status tracking.

## Project Overview

This project automates the initial CV screening process using n8n and AI.

Candidates submit their applications through Google Forms, while their CV files are stored in Google Drive. The workflow retrieves candidate information, extracts text from PDF files, and uses AI to evaluate candidates based on the applied position.

The screening results are stored in Google Sheets, allowing the recruitment team to monitor evaluation results and processing statuses.

## Key Features

- **Automated Data Collection:** Retrieves candidate application data from Google Forms and Google Sheets.
- **CV Processing:** Downloads candidate CV files from Google Drive and extracts text from PDF documents.
- **AI-Powered Evaluation:** Uses AI to evaluate candidates based on their applied position and screening criteria.
- **Result Storage:** Saves screening scores, recommendations, and evaluation results in Google Sheets.
- **Status Tracking:** Tracks each candidate's processing status using PENDING, PROCESSING, SUCCESS, and FAILED.
- **Error Handling:** Handles processing errors, including password-protected PDF files, and records error messages.

## Technology Stack

- **Workflow Automation:** n8n
- **Data Collection:** Google Forms
- **File Storage:** Google Drive
- **Results Storage:** Google Sheets
- **AI Evaluation:** AI model integrated with n8n
- **Document Processing:** PDF text extraction
- **Development Environment:** Debian Linux and Visual Studio Code
- **Version Control:** Git and GitHub

## Workflow Architecture

1. **Candidate Submission:** Candidates submit their application through Google Forms.
2. **Data Collection:** Candidate information and CV links are recorded in Google Sheets.
3. **Pending Queue:** n8n retrieves candidates with PENDING status.
4. **Processing:** The workflow updates the candidate status to PROCESSING.
5. **CV Extraction:** The CV is downloaded from Google Drive and text is extracted from the PDF.
6. **AI Evaluation:** AI evaluates the candidate based on the applied position and screening criteria.
7. **Result Storage:** Screening results are saved to Google Sheets.
8. **Status Update:** The candidate status is updated to SUCCESS or FAILED, depending on the processing result.

## Testing and Error Handling

The workflow has been tested using the following scenarios:

| Test Scenario | Expected Result | Status |
|---|---|---|
| Valid PDF CV | CV is processed and evaluated by AI | Passed |
| Password-protected PDF | Processing stops and an error is recorded | Passed |
| Candidate processing | Status changes from PENDING to PROCESSING and then SUCCESS | Passed |

## Limitations and Future Improvements

### Current Limitations
- The workflow currently supports PDF CV files.
- AI screening results should be reviewed by a human recruiter before making hiring decisions.

### Future Improvements
- Support additional document formats such as DOCX.
- Improve AI evaluation consistency.
- Add notification features for processing results.

## Security and Privacy

- No real candidate personal data is included in this repository.
- API keys, credentials, and access tokens are not included in the workflow files.
- Google services are connected using authorized credentials configured in n8n.
- AI-generated screening results are intended to support recruiters, not replace human decision-making.

## Project Version

Current Version: 1.0.0

Initial project documentation and repository setup completed.

## Development Notes

This section is used to document ongoing development activities.

- Development branch created.
- Testing Git branch and merge workflow.

## Pull Request Practice

This section demonstrates the GitHub Pull Request workflow.

- Creating changes in a development branch.
- Submitting changes for review before merging into main.


