
"""
rag_query.py
-------------
Test retrieval from Pinecone
"""

from langchain_pinecone import PineconeVectorStore
from langchain_community.embeddings import HuggingFaceEmbeddings

from config import PINECONE_API_KEY, PINECONE_INDEX_NAME

# Load embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Connect to Pinecone
vectordb = PineconeVectorStore(
    index_name=PINECONE_INDEX_NAME,
    embedding=embeddings
)

retriever = vectordb.as_retriever(
    search_kwargs={"k": 4}
)


# ── Test multiple queries ──────────────────────────────

queries = [
    "Which eTOM process handles Service Problem Management?",
    "Explain the eTOM Problem Management process.",
    "What are the processes responsible for identifying, managing and resolving service problems in telecom?",
    "Explain Service Problem Management, Problem Handling, and Resource Trouble Management in the eTOM framework."
]

for query in queries:

    print("\n" + "=" * 80)
    print(f"QUESTION: {query}")
    print("=" * 80)

    docs = retriever.invoke(query)

    for i, doc in enumerate(docs, 1):

        metadata = doc.metadata

        print(f"\n--- Result {i} ---")
        print(f"Domain: {metadata.get('domain', 'N/A')}")
        print(f"File: {metadata.get('file_name', 'N/A')}")
        print(f"Page: {metadata.get('page', 'N/A')}")
        print(doc.page_content[:1200])

