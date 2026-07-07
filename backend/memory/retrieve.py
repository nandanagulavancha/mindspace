from memory.vectorStore import memory_db

def retrieve_memory(user_id: str, query: str, k: int = 3):
    """
    Fetch relevant long-term memories for a user based on semantic similarity.
    """

    docs = memory_db.similarity_search(
        query=query,
        k=k,
        filter={"user_id": user_id}
    )

    return [doc.page_content for doc in docs]