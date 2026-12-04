
import os
import re
import time

from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)


def split_text_into_chunks(text, chunk_size=1000, overlap=200):

    paragraphs = [
        p.strip() for p in text.split("\n")
        if p.strip()
    ]

    sentences = []

    for paragraph in paragraphs:
        parts = re.split(r'(?<=[.!?])\s+', paragraph)
        sentences.extend(
            part.strip() for part in parts if part.strip()
        )

    chunks = []
    current_chunk = ""
    previous_sentences = []

    for sentence in sentences:

        if len(current_chunk) + len(sentence) + 1 > chunk_size:

            if current_chunk:
                chunks.append(current_chunk.strip())

            overlap_text = ""

            for previous in reversed(previous_sentences):

                if len(overlap_text) + len(previous) + 1 > overlap:
                    break

                overlap_text = previous + " " + overlap_text

            current_chunk = overlap_text.strip()

        if current_chunk:
            current_chunk += " " + sentence
        else:
            current_chunk = sentence

        previous_sentences.append(sentence)

    if current_chunk.strip():
        chunks.append(current_chunk.strip())

    return chunks


def generate_embeddings(text_chunks):

    if not text_chunks:
        return []

    batch_size = 50
    wait_seconds = 65

    all_embeddings = []

    total_chunks = len(text_chunks)
    total_batches = (total_chunks + batch_size - 1) // batch_size

    for batch_number, start in enumerate(
        range(0, total_chunks, batch_size), start=1
    ):

        # Wait between batches to respect the free-tier rate limit.
        if batch_number > 1:
            print(
                f"Waiting {wait_seconds} seconds before "
                f"batch {batch_number}..."
            )
            time.sleep(wait_seconds)

        batch = text_chunks[start:start + batch_size]

        print(
            f"Processing batch {batch_number}/{total_batches} "
            f"({len(batch)} chunks)..."
        )

        response = client.models.embed_content(
            model="gemini-embedding-001",
            contents=batch
        )

        batch_embeddings = [
            item.values for item in response.embeddings
        ]

        if len(batch_embeddings) != len(batch):
            raise ValueError(
                "Embedding count does not match input batch size."
            )

        all_embeddings.extend(batch_embeddings)

        print(
            f"Generated embeddings: "
            f"{len(all_embeddings)}/{total_chunks}"
        )

    return all_embeddings
