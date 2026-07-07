import uuid
from fastapi import APIRouter
from pydantic import BaseModel
from rag.retriever import retrieve_context
from llm.generator import GeminiGenerator
from db.sqlite_Manager import SQLiteManager
from memory.retrieve import retrieve_memory
from memory.summarizer import ConnversationSummarizer
from memory.store import store_memory
import os

router = APIRouter()
db_manager = SQLiteManager()

class ChatRequest(BaseModel):
    session_id: str
    user_id: str
    message: str

class SessionCreateRequest(BaseModel):
    user_id: str

class SessionCreateResponse(BaseModel):
    session_id: str

class ChatResponse(BaseModel):
    response: str

@router.post("/chat/session", response_model=SessionCreateResponse)
def create_session(req: SessionCreateRequest):
    new_session_id = "chat_" + str(uuid.uuid4())
    db_manager.create_session(session_id=new_session_id, user_id=req.user_id)
    return {"session_id": new_session_id}


@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):

    usr_msg = req.message

    db_manager.add_message(
        session_id=req.session_id,
        sender="user",
        message=usr_msg
    )

    history = db_manager.get_last_messages(
        session_id=req.session_id,
        limit=5
    )

    context_chunks = retrieve_context(usr_msg)

    memory = retrieve_memory(
        user_id=req.user_id,
        query=usr_msg
    )

    # 5. Generate response
    gemini_generator = GeminiGenerator(
        api_key=(os.getenv("GENAI_API_KEY") or "YOUR_API_KEY_HERE")
    )

    response = gemini_generator.generate_response(
        user_message=usr_msg,
        context=context_chunks,
        history=history,
        memory=memory
    )

    # 6. Store AI message
    db_manager.add_message(
        session_id=req.session_id,
        sender="ai",
        message=response
    )

    # 7. ---- MEMORY CREATION LOGIC (EVERY 10 MESSAGES) ----
    total_messages = db_manager.count_messages(req.session_id)

    if total_messages % 10 == 0:

        full_history = db_manager.get_last_messages(
            session_id=req.session_id,
            limit=10
        )
        summarizer = ConnversationSummarizer()
        summary = summarizer.summarize(full_history)

        store_memory(
            user_id=req.user_id,
            session_id=req.session_id,
            summary=summary
        )

    return {"response": response}

@router.get("/chat/history/{session_id}")
def get_chat_history(session_id: str):
    messages = db_manager.get_all_messages(session_id=session_id)
    return {"messages": messages}

@router.get("/chat/sessions/{user_id}")
def get_user_sessions(user_id: str):
    sessions = db_manager.get_user_sessions(user_id=user_id)
    return {"sessions": sessions}