# app/routes/stt.py

from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.stt_service import transcribe_audio
import os
import tempfile

router = APIRouter()

@router.post("/")
async def speech_to_text(audio_file: UploadFile = File(...)):
    """
    Converts a spoken audio input into written text.
    """
    if not audio_file.content_type.startswith("audio/"):
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload an audio file.")
    
    # Save the uploaded file to a temporary location
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_file:
            temp_file.write(await audio_file.read())
            temp_file_path = temp_file.name

        # Transcribe the audio file using the STT service
        transcribed_text = transcribe_audio(temp_file_path)
        return {"transcribed_text": transcribed_text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")
    finally:
        # Clean up the temporary file
        if 'temp_file_path' in locals() and os.path.exists(temp_file_path):
            os.remove(temp_file_path)
