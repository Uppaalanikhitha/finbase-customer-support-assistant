import pymupdf as fitz
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "data"

CATEGORIES = {
    "sample_1.pdf": "fixed_deposits_wealth",
    "sample_2.pdf": "payments_upi",
    "sample_3.pdf": "credit_cards",
    "sample_4.pdf": "savings_banking",
    "sample_5.pdf": "personal_loans",
    "sample_6.pdf": "kyc_security"
}
def extract_tables(page):
    table_text = []

    for table in page.find_tables().tables:
        rows = table.extract()

        if not rows:
            continue

        headers = rows[0]

        for row in rows[1:]:
            values = []

            for header, value in zip(headers, row):
                if header and value:
                    values.append(f"{header}: {value}")

            table_text.append(" | ".join(values))

    return "\n".join(table_text)

def load_pdf(file_path):
    records = []

    with fitz.open(file_path) as document:
        for page_number, page in enumerate(document):
            text = page.get_text("text")
            table_text = extract_tables(page)
            if table_text:
                text += "\n\nStructured Table Data:\n" + table_text

            records.append({
                "text": text,
                "metadata": {
                    "source": file_path.name,
                    "page": page_number + 1,
                    "category": CATEGORIES[file_path.name]
                }
            })

    return records


def load_all_pdfs():
    all_records = []

    for filename in CATEGORIES:
        file_path = DATA_DIR / filename
        records = load_pdf(file_path)
        all_records.extend(records)

    return all_records