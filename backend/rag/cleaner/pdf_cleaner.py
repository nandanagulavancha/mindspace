from langchain_community.document_loaders import PyPDFLoader
import re
from .text_cleaner import TextCleaner
from langchain_core.documents import Document
from typing import List

cleaner = TextCleaner()

def load_and_clean_pdf(path : str) -> List[Document]:
    loader = PyPDFLoader(path)
    pages = loader.load()
    
    cleaned_docs = []
    for page in pages:
        cleaned_text = cleaner.clean(page.page_content)
        cleaned_docs.append(
            Document(
                page_content = cleaned_text,
                metadata = page.metadata
            )
        )
    return cleaned_docs