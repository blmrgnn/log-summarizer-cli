# log-summarizer-cli

CLI that reads a log file and asks an LLM for a structured JSON summary (failure category, likely cause, severity).

> Status: Week 2 mini project of my AI upskilling sprint. Uses public/synthetic logs only.

## Problem
Triage of long test logs is slow and repetitive. Goal: first-pass summary in seconds, with output a script can read.

## How it works
log file -> truncate/clean -> prompt + JSON schema -> LLM -> validate JSON -> print

(Add an architecture diagram here later.)


## Setup (Windows, PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env     # then put your API key in .env (never commit it)
```

**If script execution or `pip.exe` is blocked** (common on managed laptops), skip activation and call the venv's Python directly:
```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
copy .env.example .env
```

## Usage
```powershell
.venv\Scripts\python.exe src/summarize.py sample_logs/boot_failure.log.
```

## Sample output
```json
{"failure_category": "boot", "likely_cause": "...", "severity": "high"}
```
(Replace with your real output.)

## Tests
```powershell
python -m pytest
```
Or, with the venv Python: `.venv\Scripts\python.exe -m pytest`

Test ideas: empty log, huge log, non-English text, invalid JSON from model.

## What failed / what I learned
- (Fill in as you build. Honest failures make the best README.)

## Next
- Add eval cases (Week 7): labelled logs, pass-rate report.
