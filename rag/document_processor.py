
from pathlib import Path
import re
import pymupdf

from rag.embeddings import split_text_into_chunks
from rag.retriever import store_documents


def extract_section_segments(page_text, current_section):

    pattern = re.compile(
        r"(?m)^[ \t]*(\d{1,3})\.[ \t]+(?=\(\d+\)|[A-Z])"
    )

    matches = list(pattern.finditer(page_text))

    if not matches:
        return [(current_section, page_text)], current_section

    segments = []

    if matches[0].start() > 0:
        segments.append((
            current_section,
            page_text[:matches[0].start()]
        ))

    for index, match in enumerate(matches):

        section_number = match.group(1)

        if index + 1 < len(matches):
            end = matches[index + 1].start()
        else:
            end = len(page_text)

        section_text = page_text[match.start():end]

        segments.append((section_number, section_text))

        current_section = section_number

    return segments, current_section


def ingest_pdf(
    pdf_path,
    jurisdiction,
    document_name,
    source_url,
    version,
    legal_status,
    industry="General"
):

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    all_chunks = []
    all_metadatas = []

    current_section = "Not identified"

    document = pymupdf.open(pdf_path)

    try:

        for page_number, page in enumerate(document, start=1):

            page_text = page.get_text("text")

            if not page_text.strip():
                continue

            segments, current_section = extract_section_segments(
                page_text,
                current_section
            )

            for section_number, section_text in segments:

                chunks = split_text_into_chunks(section_text)

                for chunk in chunks:

                    if not chunk.strip():
                        continue

                    all_chunks.append(chunk)

                    all_metadatas.append({
                        "jurisdiction": jurisdiction,
                        "industry": industry,
                        "document": document_name,
                        "section": section_number,
                        "section_heading": "Not extracted automatically",
                        "page": page_number,
                        "source_url": source_url,
                        "version": version,
                        "legal_status": legal_status
                    })

    finally:
        document.close()

    if not all_chunks:
        raise ValueError(
            "No extractable text found. This PDF may require OCR."
        )

    store_documents(all_chunks, all_metadatas)

    print("PDF ingestion completed!")
    print("Document:", document_name)
    print("Industry:", industry)
    print("Total chunks:", len(all_chunks))

    identified_sections = {
        metadata["section"]
        for metadata in all_metadatas
        if metadata["section"] != "Not identified"
    }

    print("Identified sections:", len(identified_sections))

    print("Section numbers:", sorted(
        identified_sections,
        key=lambda value: int(value)
    ))
