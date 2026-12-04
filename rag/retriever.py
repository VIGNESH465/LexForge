
import chromadb
import hashlib
import json

from rag.embeddings import generate_embeddings


chroma_client = chromadb.PersistentClient(
    path="database/chroma_db"
)

collection = chroma_client.get_or_create_collection(
    name="lexforge_legal_documents"
)


def store_documents(chunks, metadatas):

    if len(chunks) != len(metadatas):
        raise ValueError("Each chunk must have matching metadata.")

    embeddings = generate_embeddings(chunks)

    ids = []

    for chunk, metadata in zip(chunks, metadatas):

        unique_content = chunk + json.dumps(
            metadata, sort_keys=True
        )

        document_id = hashlib.sha256(
            unique_content.encode("utf-8")
        ).hexdigest()

        ids.append(document_id)

    collection.upsert(
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas,
        ids=ids
    )

    print("Documents stored successfully!")


def search_documents(query, top_k=5, industry=None):

    if collection.count() == 0:
        return {
            "documents": [[]],
            "metadatas": [[]],
            "distances": [[]]
        }

    query_embedding = generate_embeddings([query])

    query_args = {
        "query_embeddings": query_embedding,
        "n_results": min(top_k, collection.count())
    }

    if industry:
        query_args["where"] = {
            "industry": industry
        }

    results = collection.query(**query_args)

    return results


def reset_collection():

    global collection

    chroma_client.delete_collection(
        name="lexforge_legal_documents"
    )

    collection = chroma_client.get_or_create_collection(
        name="lexforge_legal_documents"
    )

    print("Collection reset successfully!")
