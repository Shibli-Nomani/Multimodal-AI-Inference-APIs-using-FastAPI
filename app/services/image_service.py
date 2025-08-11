# app/services/image_service.py

import os
import random
import sys
import torch
from io import BytesIO
from diffusers import StableDiffusionPipeline
from PIL import Image

# Global variable to hold the image generation pipeline
image_pipeline = None

def load_image_model():
    """
    Loads a pre-trained Stable Diffusion model from a single file.
    This is designed to be called once for performance.
    """
    global image_pipeline
    if image_pipeline is None:
        try:
            device = "cuda" if torch.cuda.is_available() else "cpu"
            print(f"Loading image generation model on device: {device}")
            
            # Use the correct argument name for the model link
            model_link_or_path = "https://huggingface.co/WarriorMama777/OrangeMixs/blob/main/Models/AbyssOrangeMix3/AOM3_orangemixs.safetensors"

            # Define loading arguments conditionally
            pipeline_args = {
                "pretrained_model_link_or_path": model_link_or_path,
                "use_safetensors": True,
                "safety_checker": None,
                "requires_safety_checker": False
            }

            if device == "cuda":
                pipeline_args["torch_dtype"] = torch.float16
                pipeline_args["variant"] = "fp16"
            else:
                # For CPU, use float32
                pipeline_args["torch_dtype"] = torch.float32

            image_pipeline = StableDiffusionPipeline.from_single_file(**pipeline_args)
            image_pipeline = image_pipeline.to(device)
            print("Image generation model loaded successfully.")

        except Exception as e:
            print(f"Error loading image generation model: {e}")
            image_pipeline = None

def generate_image(prompt: str, width: int = 128, height: int = 128, seed: int = None) -> BytesIO:
    """
    Generates an image from a text prompt.
    
    Args:
        prompt (str): The text description for the image.
        width (int): The width of the generated image.
        height (int): The height of the generated image.
        seed (int): An optional seed for reproducibility.
        
    Returns:
        BytesIO: The image data as a BytesIO object.
    """
    if image_pipeline is None:
        load_image_model()
        if image_pipeline is None:
            raise Exception("Image generation model could not be loaded.")
    
    try:
        # If no seed is provided, generate a random one
        if seed is None:
            seed = random.randint(0, sys.maxsize)
        
        negative_prompt = "bad-picture-chill-75v, ng_deepnegative_v1_75t, badhandv4, (worst quality:2), (low quality:2), (normal quality:2), (lowres:2), (bad anatomy:2), (bad hands:2), (watermark:2), (mole:1.5), (freckles:1.5)"

        # Generate the image
        images = image_pipeline(
            prompt=prompt,
            width=width,
            height=height,
            negative_prompt=negative_prompt,
            generator=torch.Generator().manual_seed(seed)
        ).images

        # Convert the PIL image to a BytesIO object
        image_bytes = BytesIO()
        images[0].save(image_bytes, format='JPEG')
        image_bytes.seek(0)
        
        return image_bytes
        
    except Exception as e:
        raise Exception(f"Failed to generate image: {e}")
