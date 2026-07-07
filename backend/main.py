from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.chat import router as chat_router
from rag.ingest import build_vectordb

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# print("Building vector DB...")
# build_vectordb()
# print("Vector DB ready")

app.include_router(chat_router, prefix="/api")

@app.get("/")
def root():
    
    return {"message": "Welcome to the FastAPI backend!"}