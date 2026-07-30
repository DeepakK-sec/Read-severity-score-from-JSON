# JSON Severity Reader

A simple Python program that reads a security vulnerability finding from a JSON file and extracts its severity score.

## How to Run
1. Ensure you have a file named `finding.json` in the same directory.
2. Run the script using Python 3:
   ```bash
   python read_severity.py
   ```

## Expected JSON Format
The `finding.json` file must contain a `severity` key. Example:
```json
{
  "id": "CVE-2026-1234",
  "severity": 8.5,
  "description": "Sample vulnerability details."
}
```
