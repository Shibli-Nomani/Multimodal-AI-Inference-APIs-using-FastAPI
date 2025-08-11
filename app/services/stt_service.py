# app/services/stt_service.py

import torch
from transformers import AutoModelForSpeechSeq2Seq, AutoProcessor, pipeline
import os

# Define a variable to hold the STT model pipeline
stt_pipeline = None

def load_stt_model():
    """
    Loads a pre-trained Speech-to-Text model and processor, then creates the pipeline.
    This is designed to be called once for performance.
    """
    global stt_pipeline
    if stt_pipeline is None:
        try:
            device = "cuda:0" if torch.cuda.is_available() else "cpu"
            torch_dtype = torch.float16 if torch.cuda.is_available() else torch.float32
            model_id = "openai/whisper-tiny"

            print(f"Loading STT model on device: {device} with dtype: {torch_dtype}")
            
            # Load the model
            model = AutoModelForSpeechSeq2Seq.from_pretrained(
                model_id,
                torch_dtype=torch_dtype,
                low_cpu_mem_usage=True,
                use_safetensors=True
            )
            model.to(device)

            # Load the processor
            processor = AutoProcessor.from_pretrained(model_id)

            # Create the pipeline
            stt_pipeline = pipeline(
                "automatic-speech-recognition",
                model=model,
                tokenizer=processor.tokenizer,
                feature_extractor=processor.feature_extractor,
                torch_dtype=torch_dtype,
                device=device,
            )
            print("STT model loaded successfully.")
        except Exception as e:
            print(f"Error loading STT model: {e}")
            stt_pipeline = None  # Ensure it's None if loading fails

def transcribe_audio(audio_path: str) -> str:
    """
    Transcribes the audio file at the given path into text.
    
    Args:
        audio_path (str): The file path to the audio file.
        
    Returns:
        str: The transcribed text.
    """
    # Ensure the model is loaded before transcribing
    if stt_pipeline is None:
        load_stt_model()
        if stt_pipeline is None:
            raise Exception("STT model could not be loaded.")
            
    try:
        # The pipeline automatically handles various audio formats.
        # chunk_length_s splits the audio into chunks for processing, which is useful for
        # long audio files to prevent memory issues. 
        # return_timestamps="word" will provide each words with timestamps.
        # return_timestamps= True will provides chunk  of words level timestamps.
        result = stt_pipeline(audio_path,  return_timestamps=True)
        print("Transcription successful!")
        return result["text"]
    except Exception as e:
        raise Exception(f"Failed to transcribe audio: {e}")

#if __name__ == "__main__":
    # This block will run only when the script is executed directly
    #print("--- Running STT Model Load Test ---")
    #load_stt_model()

    # You can also add code here to test the transcription functionality,
    # for example, with a local audio file.
    # audio_file_path = "path/to/your/audio.mp3"
    # if os.path.exists(audio_file_path):
    #     try:
    #         transcribed_text = transcribe_audio(audio_file_path)
    #         print(f"Transcribed Text: {transcribed_text}")
    #     except Exception as e:
    #         print(f"Transcription Test Failed: {e}")
    # else:
    #     print(f"Audio file not found at: {audio_file_path}")
