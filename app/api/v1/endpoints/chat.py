import json
from typing import Optional
from app.schema.chat import AIResponse
from app.schema.voices import TTSRequest
from app.infrastructure.google_ai import process_conversation_turn
from fastapi import APIRouter, UploadFile, File, Form, HTTPException

router = APIRouter()

@router.post("/", response_model=AIResponse)
async def chat_with_ai(
    message_text: Optional[str] = Form(None),
    file: Optional[UploadFile] = File(None)
):
    try:
        if file:
            audio_bytes = await file.read()
            response_json = await process_conversation_turn(audio_bytes, is_audio=True)
        elif message_text:
            response_json = await process_conversation_turn(message_text, is_audio=False)
        else:
            raise HTTPException(status_code=400, detail="Missing message_text or file")
        
        response_data = json.loads(response_json)

        return response_data
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/tts")
async def text_to_speech(request: TTSRequest):
    try:
        audio_bytes = await generate_audio_from_text(request.text)
        if not audio_bytes:
            raise HTTPException(status_code=500, detail="Failed to generate audio")
        
        return Response(audio_bytes, media_type="audio/mp3")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
