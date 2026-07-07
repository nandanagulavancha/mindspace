import re
from langchain_core.documents import Document
from typing import List

def is_heading(line: str):
    line = line.strip()

    return (
        2 < len(line) < 100 and
        (
            line.isupper() or
            bool(re.match(r"^[0-9]+(\.[0-9]+)*\s", line)) or
            line.istitle() or
            (":" in line and line.split(":")[0].istitle())
        )
    )

def group_by_concepts(text: str) -> List[str]:
    lines = text.split("\n")

    chunks = []
    current_chunk = []
    last_heading = ""

    for line in lines:
        if is_heading(line):
            if current_chunk:
                chunks.append(last_heading + "\n" + "\n".join(current_chunk))

            current_chunk = []
            last_heading = line
        else:
            current_chunk.append(line)

    if current_chunk:
        chunks.append(last_heading + "\n" + "\n".join(current_chunk))

    return chunks



def filter_chunks(chunks: List[str]) -> List[str]:
    filtered = []

    for chunk in chunks:
        cleaned = chunk.strip()
        if not cleaned:
            continue

        words = cleaned.split()
        has_meaning = len(words) > 40
        has_structure = any(is_heading(line) for line in cleaned.split("\n"))

        if has_meaning or has_structure:
            filtered.append(cleaned)

    return filtered

def chunk_document(doc: Document) -> List[Document]:
    text = doc.page_content

    raw_chunks = group_by_concepts(text)
    clean_chunks = filter_chunks(raw_chunks)

    final_docs = []

    for chunk in clean_chunks:
        final_docs.append(
            Document(
                page_content=chunk,
                metadata=doc.metadata
            )
        )

    return final_docs