from db.chroma_client import ChromaManager

def retrieve_context(query : str, top_k: int = 4):
    
    chroma_manager = ChromaManager()
    collection = chroma_manager.get_chroma_collection()
    
    res = collection.query(
        query_texts=[query],
        n_results=top_k
    )
    
    docs = res.get( "documents", [[]])[0]
    if not docs:
        return []
    return docs