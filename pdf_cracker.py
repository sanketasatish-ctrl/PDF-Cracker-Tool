import pikepdf
import argparse
import os
import getpass

def get_pdf_password():
    password = getpass.getpass("Enter the PDF password: ")
    return password

def validate_pdf(pdf_file, output_file):
    if not os.path.exists(pdf_file):
        print("Error: PDF file not found.")
        return False

    if not pdf_file.lower().endswith(".pdf"):
        print("Error: Please provide a PDF file.")
        return False

    if not output_file.lower().endswith(".pdf"):
        print("Error: Output file must have a .pdf extension.")
        return False

    if os.path.abspath(pdf_file) == os.path.abspath(output_file):
        print("Error: Input and output files cannot be the same.")
        return False

    return True

def check_pdf_validity(pdf_file):
    try:
        with pikepdf.open(pdf_file):
            return True

    except pikepdf.PasswordError:
        # The PDF is valid but requires a password.
        return True

    except pikepdf.PdfError as error:
        print("Invalid PDF file:", error)
        return False
    

def verify_pdf_password(pdf_file, password):
    try:
        with pikepdf.open(pdf_file, password=password) as pdf:
            print("PDF opened successfully!")
            print("Total pages:", len(pdf.pages))
            return True

    except pikepdf.PasswordError:
        print("Incorrect PDF password.")
        return False

    except pikepdf.PdfError as error:
        print("PDF processing error:", error)
        return False


def save_unlocked_pdf(pdf_file, output_file, password):
    try:
        with pikepdf.open(pdf_file, password=password) as pdf:
            pdf.save(output_file)

        print("Unlocked PDF saved successfully!")
        print("Output file:", output_file)
        return True

    except pikepdf.PdfError as error:
        print("Error saving PDF:", error)
        return False


def main():
    parser = argparse.ArgumentParser(
        description="PDF Password Verification Tool"
    )

    parser.add_argument("pdf_file", help="Path to the PDF file")
    parser.add_argument(
        "-o", "--output",
        default="unlocked.pdf",
        help="Output PDF filename"
    )

    args = parser.parse_args()

    if not validate_pdf(args.pdf_file, args.output):
        return

    if not check_pdf_validity(args.pdf_file):
        return

    password = get_pdf_password()

    if verify_pdf_password(args.pdf_file, password):
        save_unlocked_pdf(
            args.pdf_file,
            args.output,
            password
        )


if __name__ == "__main__":
    main()

