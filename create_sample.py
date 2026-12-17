import pikepdf

# Create a new PDF
pdf = pikepdf.new()

# Add one blank page
pdf.add_blank_page(page_size=(612, 792))

# Protect the PDF with a demo password
pdf.save(
    "sample_protected.pdf",
    encryption=pikepdf.Encryption(
        owner="OwnerDemo456!",
        user="Demo123!",
        R=6
    )
)

print("Password-protected sample PDF created successfully!")
print("Demo password: Demo123!")

