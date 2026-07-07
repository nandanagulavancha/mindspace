from langchain_core.documents import Document
from memory.vectorStore import memory_db

def store_memory(user_id: str, session_id: str, summary: str):

    doc = Document(
        page_content=summary,
        metadata={
            "user_id": user_id,
            "session_id": session_id
        }
    )

    memory_db.add_documents([doc])