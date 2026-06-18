# src/retrieval/retriever.py

from dotenv import load_dotenv
import os

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

# Load environment variables
load_dotenv()

# Check API Key
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError(
        "OPENAI_API_KEY not found. Please add it to your .env file."
    )

# Create embeddings
embeddings = OpenAIEmbeddings(
    api_key=api_key
)

# Load FAISS vector database
db = FAISS.load_local(
    "vectorstore",
    embeddings,
    allow_dangerous_deserialization=True
)

# Retriever
retriever = db.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)

def retrieve(query: str):
    """
    Retrieve relevant documents from vector store.
    """
    docs = retriever.invoke(query)
    return docs