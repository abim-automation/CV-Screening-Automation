
import json
import re
import sys
from pathlib import Path

PROJECT = Path("/projects/CV-Screening-Automation")

FILES_TO_CHECK = [
    PROJECT / "README.md",
    PROJECT / ".gitignore",
    PROJECT / "workflow/CV-Screening-Automation.json",
]

PATTERNS = {
    "Possible API key": r"sk-[A-Za-z0-9_-]{20,}",
    "Bearer token": r"Bearer\s+[A-Za-z0-9._-]+",
    "Possible access token": r"(?:access_token|api_key|secret_key|password)\s*[:=]\s*['\"]?(?!YOUR_|PLACEHOLDER)[A-Za-z0-9._-]{8,}",
    "Email address": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    "Possible Indonesian phone number": r"(?:\+62|62|0)8[0-9][\s.-]?[0-9][0-9\s.-]{6,}",
}

errors = []
warnings = []

for file in FILES_TO_CHECK:
    if not file.is_file():
        errors.append(f"Missing file: {file.name}")
        continue

    content = file.read_text(encoding="utf-8")

    for label, pattern in PATTERNS.items():
        if re.search(pattern, content, re.IGNORECASE):
            errors.append(f"{label} detected in {file.name}")

workflow_file = PROJECT / "workflow/CV-Screening-Automation.json"

if workflow_file.is_file():
    try:
        data = json.loads(workflow_file.read_text(encoding="utf-8"))

        for node in data.get("nodes", []):
            if node.get("credentials"):
                errors.append(
                    f"Credential object found in node: {node.get('name')}"
                )

        if data.get("pinData"):
            errors.append("Workflow contains pinData")

        if data.get("staticData"):
            errors.append("Workflow contains staticData")

        # Check Google Sheets document ID
        for node in data.get("nodes", []):
            params = node.get("parameters", {})
            doc = params.get("documentId", {})

            if isinstance(doc, dict):
                value = doc.get("value", "")
                if value and value != "YOUR_GOOGLE_SHEET_ID":
                    errors.append(
                        f"Possible real Google Sheet ID in node: {node.get('name')}"
                    )

    except json.JSONDecodeError:
        errors.append("Workflow JSON is invalid")

# Confirm original workflow is excluded from Git
gitignore = PROJECT / ".gitignore"

if gitignore.is_file():
    ignore_text = gitignore.read_text(encoding="utf-8")
    if "Skrining CV V2 (1).json" not in ignore_text:
        errors.append("Original workflow ignore rule is missing")

if errors:
    print("SECURITY CHECK FAILED")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("SECURITY CHECK PASSED")
print("All expected public files exist")
print("No common secret patterns detected")
print("No credential objects detected")
print("No pinData or staticData detected")
print("Original workflow ignore rule exists")
print("NOTE: Manual review is still required.")
