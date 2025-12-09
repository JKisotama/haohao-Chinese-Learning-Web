from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID
from datetime import datetime

# 1. Request Model (Input)
class ChatRequest(BaseModel):
    message_text: Optional[str] = None
    conversation_id: Optional[UUID] = None

# 2. AI Response Model (Output từ Google)
class AIResponse(BaseModel):
    hanzi: str
    pinyin: str
    vietnamese: str
    correction: Optional[str] = None

# 3. DTO đầy đủ trả về Frontend (Nếu cần dùng sau này)
class ChatMessageDTO(BaseModel):
    id: UUID
    role: str
    content_text: str
    content_pinyin: Optional[str] = None
    content_vietnamese: Optional[str] = None
    audio_url: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True