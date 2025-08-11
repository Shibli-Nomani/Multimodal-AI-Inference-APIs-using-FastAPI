# app/services/tts_service.py

import torch
from TTS.utils.radam import RAdam
import torch.serialization
from TTS.api import TTS
import os

# Define a global variable to hold the TTS model
tts_model = None

def load_tts_model():
    """
    Loads a pre-trained Text-to-Speech model from the TTS library.
    This is designed to be called once for efficiency.
    """
    global tts_model
    if tts_model is None:
        try:
            # We need to add RAdam to safe globals for model loading.
            torch.serialization.add_safe_globals([RAdam])
            print("Loading TTS model...")
            # Use a pre-trained model for English speech synthesis
            tts_model = TTS("tts_models/en/ljspeech/glow-tts")
            print("TTS model loaded successfully.")
        except Exception as e:
            print(f"Error loading TTS model: {e}")
            tts_model = None

def text_to_speech(text: str, output_path: str):
    """
    Generates an audio file from the provided text using the TTS library.
    
    Args:
        text (str): The text to be converted to speech.
        output_path (str): The file path to save the generated audio.
    """
    if tts_model is None:
        load_tts_model()
        if tts_model is None:
            raise Exception("TTS model could not be loaded.")
    
    try:
        # The TTS library generates a .wav file by default
        tts_model.tts_to_file(text=text, file_path=output_path)
    except Exception as e:
        # Clean up the file if an error occurred during creation
        if os.path.exists(output_path):
            os.remove(output_path)
        raise Exception(f"Failed to generate text-to-speech audio: {e}")

if __name__ == "__main__":
    # Test block to run this file directly
    test_text = "Hello, this is a test of the new TTS service."
    test_output_path = "test_output.wav"
    try:
        print("--- Running TTS Model Load Test ---")
        load_tts_model()
        if tts_model:
            print("--- Running TTS Audio Generation Test ---")
            text_to_speech(test_text, test_output_path)
            print(f"✅ Test successful! Audio saved to {test_output_path}")
            os.remove(test_output_path)
            print(f"Cleaned up test file: {test_output_path}")
    except Exception as e:
        print(f"❌ Test failed: {e}")
