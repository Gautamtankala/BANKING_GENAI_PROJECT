from langchain_community.document_loaders import PyPDFLoader
import os

def load_documents(folder_path):

    documents = []

    for file in os.listdir(folder_path):

        if file.endswith(".pdf"):

            path = os.path.join(folder_path, file)

            loader = PyPDFLoader(path)

            documents.extend(loader.load())

    return documents