import fitz
import pdfplumber
import json
import os
import sys

pdf_path = sys.argv[1]

output_dir = "output"
os.makedirs(output_dir, exist_ok=True)

doc = fitz.open(pdf_path)

metadata = doc.metadata

with open(
    os.path.join(output_dir, "metadata.json"),
    "w",
    encoding="utf-8"
) as f:
    json.dump(metadata, f, indent=2)

full_text = ""

for page in doc:
    full_text += page.get_text()

with open(
    os.path.join(output_dir, "extracted_text.md"),
    "w",
    encoding="utf-8"
) as f:
    f.write(full_text)

tables = []

with pdfplumber.open(pdf_path) as pdf:
    for page_num, page in enumerate(pdf.pages):
        page_tables = page.extract_tables()

        if page_tables:
            tables.append({
                "page": page_num + 1,
                "tables": page_tables
            })

with open(
    os.path.join(output_dir, "tables.json"),
    "w",
    encoding="utf-8"
) as f:
    json.dump(tables, f, indent=2)

print("PDF extraction completed.")