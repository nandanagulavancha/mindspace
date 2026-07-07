from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

embeddings = HuggingFaceEmbeddings(
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
)

memory_db = Chroma(
    persist_directory = "./data/memory_db",
    embedding_function=embeddings,
    collection_name="user_memory"
)