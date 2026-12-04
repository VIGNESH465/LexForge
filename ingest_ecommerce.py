
from pathlib import Path

from rag.document_processor import ingest_pdf


BASE_DIR = Path("legal_corpus/india/ecommerce")

documents = [
    {
        "file": "Consumer_Protection_Ecommerce_Rules_2020.pdf",
        "name": "Consumer Protection (E-Commerce) Rules, 2020",
        "source_url": "https://consumeraffairs.gov.in/public/upload/files/E%20commerce%20rules_1732703966.pdf",
        "version": "2020",
        "legal_status": "Enacted; verify amendments and current applicability"
    },
    {
        "file": "Ecommerce_Amendment_Rules_2021.pdf",
        "name": "Consumer Protection (E-Commerce) (Amendment) Rules, 2021",
        "source_url": "https://consumeraffairs.gov.in/public/upload/files/Consumer%20Protection%20%28E-Commerce%29%20%28Amendment%29%20Rules%2C%202021_1732704241.pdf",
        "version": "2021",
        "legal_status": "Enacted; amendment to the 2020 Rules"
    },
    {
        "file": "Dark_Patterns_Guidelines_2023.pdf",
        "name": "Guidelines for Prevention and Regulation of Dark Patterns, 2023",
        "source_url": "https://consumeraffairs.gov.in/public/upload/files/The%20Guidelines%20for%20Prevention%20and%20Regulation%20of%20Dark%20Patterns%2C%202023_1732707717.pdf",
        "version": "2023",
        "legal_status": "Issued; verify current applicability"
    }
]


for item in documents:

    pdf_path = BASE_DIR / item["file"]

    print("\nProcessing:", item["name"])

    ingest_pdf(
        pdf_path=pdf_path,
        jurisdiction="India",
        document_name=item["name"],
        source_url=item["source_url"],
        version=item["version"],
        legal_status=item["legal_status"],
        industry="E-commerce"
    )


print("\nAll E-commerce documents processed!")
