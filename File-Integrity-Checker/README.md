
# FileWatch – File Integrity Monitor

## Project Overview

FileWatch is a Python-based File Integrity Monitoring (FIM) tool that uses SHA-256 hashing to identify changes in files.

The application creates a trusted baseline of file hashes and compares subsequent scans against that baseline to detect added, modified and deleted files.

## Features

- SHA-256 file hashing
- Baseline creation and storage using JSON
- Detection of added files
- Detection of modified files
- Detection of deleted files
- Recursive folder scanning, including subdirectories
- Relative file paths for portable baseline records
- Automated testing using pytest

## Project Structure

```text
File-Integrity-Checker/
├── filewatch.py
├── README.md
├── evidence/
│   └── baseline.json
├── test_folder/
├── tests/
│   └── test_filewatch.py
└── requirements.txt
```

## Requirements

- Python 3
- pytest

## Installation

Clone the repository:

```bash
git clone [YOUR GITHUB REPOSITORY URL]
cd File-Integrity-Checker
```

Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Usage

Create a baseline:

```bash
python3 filewatch.py baseline
```

Check file integrity:

```bash
python3 filewatch.py check
```

## Testing

Run automated tests:

```bash
python3 -m pytest -v
```

Seven automated tests were implemented to verify hashing, folder scanning, nested directories, baseline storage and file change detection.

## Security and Ethical Considerations

This project is intended for educational and defensive cybersecurity purposes.

Testing should only be performed on files and systems that I own or have explicit permission to monitor.

The SHA-256 baseline is used to identify changes in file contents. The baseline itself should be protected against unauthorised modification because changing it could undermine the integrity checks.

## Technologies Used

- Python
- SHA-256
- JSON
- pathlib
- pytest
- Git and GitHub

## Author

Oregon Mokgatle
