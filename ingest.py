import os

from src.ingestion.loader import load_documents
from src.ingestion.chunker import split_documents
from src.ingestion.embeddings import get_embedding_model

from langchain_community.vectorstores import FAISS

os.makedirs("vectorstore", exist_ok=True)

print("Loading PDFs...")

docs = load_documents("data")

print(f"Loaded {len(docs)} pages")

chunks = split_documents(docs)

print(f"Created {len(chunks)} chunks")

embeddings = get_embedding_model()

print("Creating FAISS Index...")

db = FAISS.from_documents(
    chunks,
    embeddings
)

db.save_local("vectorstore")

print("Vector Database Created")