# PDF Password Verification Tool

A Python-based command-line application designed to verify user-provided passwords for password-protected PDF documents and generate unlocked copies using the `pikepdf` library.

This project demonstrates practical Python programming concepts, PDF file handling, secure password input, command-line argument parsing, and exception handling.
## Features

- Verify passwords for protected PDF files.
- Secure password input using Python's `getpass` module.
- Detect missing and invalid PDF files.
- Display PDF page count after successful verification.
- Save an unlocked copy of an authorized PDF.
- Validate input and output file extensions.
- Prevent accidental overwriting of the original PDF.
- Handle incorrect passwords and PDF processing errors.

## Technologies Used

- Python 3
- pikepdf
- argparse
- getpass
- os

## Installation

Clone the repository:

```bash
git clone https://github.com/sanketasatish-ctrl/PDF-Cracker-Tool.git
```

Navigate to the project directory:

```bash
cd "PDF Cracker Tool"
```

Install the required dependency:

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python pdf_cracker.py sample_protected.pdf -o unlocked.pdf
```

Enter the PDF password when prompted.

If the password is correct, the application verifies the PDF and saves an unlocked copy.

## Create a Test PDF

You can generate your own password-protected PDF using:

```bash
python create_sample.py
```

Demo password: `Demo123!`

## Project Structure

```text
PDF Cracker Tool/
│
├── pdf_cracker.py
├── create_sample.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Learning Objectives

- Python file handling
- Command-line argument parsing
- PDF processing with pikepdf
- Password verification
- Exception handling
- Secure password input

## Ethical Use

This project is intended for authorized PDF password verification and testing.

Only use it with PDF files that you own or have explicit permission to access.

## Screenshots

### 1. Successful PDF Password Verification

![Successful Verification](screenshots/successful-verification.png)

### 2. Incorrect Password Handling

![Incorrect Password](screenshots/incorrect-password.png)

### 3. Missing PDF File Validation

![Missing File Validation](screenshots/missing-file-validation.png)

## Author

Sanketa Satyanand Naik
