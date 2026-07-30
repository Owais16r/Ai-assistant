from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database.db import get_db
from database.repository import Repository
from engine.auth import create_access_token, get_current_user
from database.models import User
from engine.llm_service import LLMService
from engine.rag_service import RAGService
from engine.vision_service import VisionService
from engine.audio_service import AudioService
from engine.classifier import IntentClassifier
from engine.chunking import DocumentChunker
from engine.documents import DocumentParser
from engine.tools.calculator import CalculatorTool
from engine.tools.calendar_tool import CalendarTool
import shutil
import os

router = APIRouter()

class UserRegister(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class ChatRequest(BaseModel):
    conversation_id: int
    prompt: str

@router.post("/auth/register")
def register(user_data: UserRegister, db: Session = Depends(get_db)):
    existing = Repository.get_user_by_username(db, user_data.username)
    if existing:
        raise HTTPException(status_code=400, detail="Username already registered")
    user = Repository.create_user(db, user_data.username, user_data.email, user_data.password)
    return {"message": "User created successfully", "username": user.username}

@router.post("/auth/login")
def login(form_data: UserLogin, db: Session = Depends(get_db)):
    user = Repository.get_user_by_username(db, form_data.username)
    if not user:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    token = create_access_token({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}

@router.post("/chat")
def chat_endpoint(req: ChatRequest, db: Session = Depends(get_db)):
    intent = IntentClassifier.detect_intent(req.prompt)
    tool_result = None
    
    if intent == "calculator":
        tool_result = CalculatorTool.evaluate(req.prompt)
    elif intent == "calendar":
        tool_result = CalendarTool.get_current_time()
        
    Repository.add_message(db, req.conversation_id, "user", req.prompt)
    
    final_prompt = req.prompt
    if tool_result:
        final_prompt += f"\n[Tool Output: {tool_result}]"
        
    response_text = LLMService.generate_response(final_prompt)
    Repository.add_message(db, req.conversation_id, "assistant", response_text)
    
    return {"response": response_text, "intent": intent, "tool_result": tool_result}

@router.post("/upload")
def upload_document(file: UploadFile = File(...)):
    os.makedirs("uploads", exist_ok=True)
    temp_path = os.path.join("uploads", file.filename)
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    ext = os.path.splitext(file.filename)[1].lower()
    
    if ext in ['.pdf', '.docx', '.txt']:
        text = DocumentParser.parse_file(temp_path, ext)
        rag = RAGService()
        chunks = DocumentChunker.chunk_text(text)
        rag.add_documents(file.filename, chunks)
        summary = LLMService.generate_response(f"Please provide a comprehensive summary and key takeaways of this document:\n\n{text[:3000]}")
        os.remove(temp_path)
        return {"message": "Document processed successfully", "summary": summary, "chunks_indexed": len(chunks)}
    elif ext in ['.png', '.jpg', '.jpeg']:
        analysis = VisionService.analyze_image(temp_path, "Summarize this image in detail.")
        os.remove(temp_path)
        return {"message": "Image analyzed successfully", "summary": analysis}
    elif ext in ['.mp3', '.wav', '.m4a', '.ogg']:
        transcript = AudioService.speech_to_text(temp_path)
        os.remove(temp_path)
        return {"message": "Audio transcribed successfully", "summary": f"Transcript: {transcript}"}
    
    os.remove(temp_path)
    return {"message": "File uploaded successfully."}
