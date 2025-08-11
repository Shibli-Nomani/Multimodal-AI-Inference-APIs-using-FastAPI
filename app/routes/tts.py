# app/routes/tts.py

from fastapi import APIRouter, Body, HTTPException
from fastapi.responses import FileResponse
from app.services.tts_service import text_to_speech
import os
import uuid

router = APIRouter()

@router.post("/")
def text_to_speech_gen(text: str = Body(..., embed=True, media_type="application/json")):
    """
    Generates synthesized speech from user-provided text.
    """
    if not text or len(text) == 0:
        raise HTTPException(status_code=400, detail="Text input cannot be empty.")
    
    # Define a unique filename for the output audio, now using .wav extension
    audio_filename = f"audio_output/tts_{uuid.uuid4()}.wav"
    
    try:
        # Generate the speech and save it to a file
        text_to_speech(text, audio_filename)
        
        # Return the generated audio file as a FileResponse with the correct media type
        return FileResponse(path=audio_filename, media_type="audio/wav", filename=os.path.basename(audio_filename))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")
