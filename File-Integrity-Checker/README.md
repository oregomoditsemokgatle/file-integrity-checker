
# File Integrity Checker

## Project Overview

This project is a Python-based file integrity checker that uses SHA-256 hashing to monitor files for unexpected changes.

The tool creates a baseline of trusted file hashes and compares future file scans against the saved baseline to identify modified, unchanged, new, or missing files.

## Objectives

- Calculate SHA-256 hashes for files.
- Read files in 4096-byte chunks.
- Create and store a trusted hash baseline.
- Compare current file hashes against the original baseline.
- Detect modified, unchanged, new, and missing files.
- Handle file access and reading errors.

## Technologies Used

- Python 3
- hashlib
- JSON
- pathlib
- VS Code

## Project Structure

```text
File-Integrity-Checker/
├── evidence/
│   ├── baseline.json
│   ├── 01-sha256-verification.png
│   ├── modification_detection.png
│   └── new_file_detection.png
├── test_folder/
│   ├── sample1.txt
│   ├── sample2.txt
│   ├── sample3.txt
│   ├── sample4.txt
│   └── sample5.txt
├── file_integrity_checker.py
└── README.md
```

## How It Works

1. The program reads text files from the test folder.
2. SHA-256 hashes are calculated for each file.
3. Original hashes are stored in a JSON baseline.
4. During later scans, current hashes are compared against the saved baseline.
5. The program reports whether files are unchanged, modified, new, or missing.

## Testing and Results

The project was tested using five sample text files.

Testing included:
- Generating and verifying SHA-256 hashes.
- Confirming unchanged files retain the same hash.
- Modifying a file and detecting the change.
- Adding a new file and detecting it.
- Deleting a file and detecting that it is missing.

### Evidence

Screenshots demonstrating the test results are stored in the `evidence` folder:

1. `01-sha256-verification.png` – Demonstrates SHA-256 hash generation and verification.
2. `modification_detection.png` – Shows successful detection of a modified file.
3. `new_file_detection.png` – Shows successful detection of a newly added file.

The `baseline.json` file stores the trusted SHA-256 hashes used for comparison.

## Security Relevance

File integrity monitoring helps identify unexpected changes to files and can support investigations into possible tampering or unauthorised modifications.

A changed hash does not automatically indicate malicious activity. Further investigation is required to establish the cause.

## Ethical Considerations

This project was developed for educational and defensive cybersecurity purposes.

Testing was performed only on files created for this project. File integrity tools should only be used on systems and files that the user is authorised to access.

## Internship

This project was built during the remote [cybersecurity internship](https://www.skill-me-intern.in/internships/cybersecurity?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe cybersecurity internship](https://img.shields.io/static/v1?label=SkillMe&message=cybersecurity%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=5456)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=5456

## Author

Oregomoditse Mokgatle
