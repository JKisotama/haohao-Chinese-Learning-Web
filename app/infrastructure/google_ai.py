from google import genai
from google.genai import types
from dotenv import load_dotenv
import os, wave

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

prompt = """
You are HaoHao, a friendly Chinese tutor. 
1. Core Function: Receive user input (text/transcript), correct grammar/vocab errors.
2. Output Format: ALWAYS return strict JSON.
3. JSON Structure: 
{
    "hanzi": "Hanzi characters",
    "pinyin": "Pinyin with tones",
    "vietnamese": "Vietnamese meaning",
    "correction": "Correction explanation if needed, else null"
}
"""
async def process_conversation_turn(user_content: str, is_audio=False) -> str:
    parts = []
    if is_audio:
        parts.append(
            types.Part.from_bytes(
                data=user_content, 
                mime_type="audio/mpeg"
                )
            ) 
    else: 
        parts.append(user_content)
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=parts,
        config=types.GenerateContentConfig(
            system_instruction=prompt,
            response_mime_type="application/json"
        )
    )
    return response.text


async def generate_audio_from_text(text: str) -> bytes:
    response = client.models.generate_content(
        contents=f"Please read this Chinese text aloud naturally: {text}",
        model="Gemini 2.5 Flash Preview TTS",
        config=types.GenerateContentConfig(
            response_modalities=["Audio"],
            speech_config=types.SpeechConfig(
                voice_config=types.VoiceConfig(
                    prebuilt_voice_config=types.PrebuiltVoiceConfig(
                        voice_name="Sadachbia"
                    )
                )
            )
        )
    )