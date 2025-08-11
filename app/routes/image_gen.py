# app/routes/image_gen.py

from fastapi import APIRouter, Body, HTTPException
from fastapi.responses import StreamingResponse
from app.services.image_service import generate_image
import io

router = APIRouter()

@router.post("/generate-image")
def generate_image_endpoint(prompt: str = Body(..., embed=True)):
    """
    Generates an image from a provided textual prompt.

    Args:
        prompt (str): The text description for the image.

    Returns:
        StreamingResponse: An image file with the media type image/jpeg.
    """
    if not prompt or len(prompt) == 0:
        raise HTTPException(status_code=400, detail="Prompt cannot be empty.")
    
    try:
        # The generate_image function returns a BytesIO object
        image_data_stream = generate_image(prompt)
        
        # Use StreamingResponse to return the image bytes
        return StreamingResponse(image_data_stream, media_type="image/jpeg")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")
