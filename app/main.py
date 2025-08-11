# app/main.py

from fastapi import FastAPI
from app.routes import stt, tts, image_gen
import uvicorn
import os

# Create the output directories if they don't exist
os.makedirs("audio_output", exist_ok=True)
os.makedirs("image_output", exist_ok=True)

# Initialize the FastAPI application
app = FastAPI(
    title="Multimodal AI Inference API",
    description="A modular FastAPI application for Speech-to-Text, Text-to-Speech, and Image Generation.",
    version="1.0.0",
)

# Include the routers from the routes directory
app.include_router(stt.router, prefix="/stt", tags=["Speech-to-Text"])
app.include_router(tts.router, prefix="/tts", tags=["Text-to-Speech"])
app.include_router(image_gen.router, prefix="/image-gen", tags=["Image Generation"])

if __name__ == "__main__":
    # Run the application with uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8002, reload=True)

