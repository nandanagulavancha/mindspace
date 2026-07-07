import chromadb
from chromadb.config import Settings

class ChromaManager:
    
    def __init__(self,path : str = "./chroma_db",collection_name : str = "psychology_docs"):
        self._client = chromadb.PersistentClient(
                path=path
        )
        self._collection_name = collection_name
        self._collection = None

    def get_chroma_collection(self):
        if self._collection is None:
            self._collection = self._client.get_or_create_collection(
                name = self._collection_name
            )
        return self._collection