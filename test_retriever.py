from rag.retriever import store_documents, search_documents


# Sample text for testing only (not an actual law)
chunks = [
    "Personal data must be protected against unauthorized access.",
    "Organizations should implement appropriate security measures."
]

# Metadata for each document
metadatas = [
    {
        "jurisdiction": "TEST",
        "document": "Sample Document",
        "section": "Section 1"
    },
    {
        "jurisdiction": "TEST",
        "document": "Sample Document",
        "section": "Section 2"
    }
]


# Store documents
store_documents(chunks, metadatas)


# Search documents
results = search_documents(
    "How should personal data be protected?",
    top_k=2
)


# Display results
print("\nRetrieved Documents:")

for document in results["documents"][0]:
    print("-", document)