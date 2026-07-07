import os
from typing import List
from langchain_community.document_loaders import TextLoader,DirectoryLoader
from langchain_community.document_loaders import PyPDFLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from langchain_community.embeddings import HuggingFaceEmbeddings
from rag.cleaner.pdf_cleaner import load_and_clean_pdf
from rag.chunker import chunk_document
import os

# loader text from ./data/texts
def load_texts_from_directory(directory_path : str = "./data/texts") -> List[Document]:
    if not os.path.exists(directory_path):
        raise ValueError(f"Directory {directory_path} does not exist.")

    loader = DirectoryLoader(
        directory_path,
        glob="**/*.txt",
        loader_cls=TextLoader,
        show_progress=True
    )
    
    documents = loader.load()
    return documents

def load_pdfs_from_directory(directory_path : str = "./data/pdfs") -> List[Document]:
    if not os.path.exists(directory_path):
        raise ValueError(f"Directory {directory_path} does not exist.")

    docs = []
    for file in os.listdir(directory_path):
        if file.endswith('.pdf'):
            path = os.path.join(directory_path,file)
            docs.extend(load_and_clean_pdf(path))
    return docs

def split_documents(documents: List[Document]) -> List[Document]:
    all_chunks = []
    for doc in documents:
        all_chunks.extend(chunk_document(doc))
    return all_chunks

def embed_and_store_documents(documents: List[Document], collection_name="psychology_docs",dir="./chroma_db") -> Chroma:
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    
    vectorstore = Chroma.from_documents(
        documents,
        embeddings,
        persist_directory=dir,
        collection_name=collection_name
    )
    
    # vectorstore.persist()
    return vectorstore

def build_vectordb() -> Chroma:
    documents : List[Document] = load_pdfs_from_directory()
    split_docs : List[Document] = split_documents(documents)
    vectorstore : Chroma = embed_and_store_documents(split_docs)
    return vectorstore