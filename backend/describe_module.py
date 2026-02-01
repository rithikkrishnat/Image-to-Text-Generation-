from pathlib import Path
import ollama
from backend.config import VLM_MODEL, RUN_LOCAL, LLM_MODEL

# This function completely bypasses the Cloud/OCR checks
async def describe_image(image_path: Path, ollama_client_ignored) -> str:
    print(f"🤖 Analyzing image locally using {VLM_MODEL}...")
    
    try:
        # Call the Vision Model directly
        response = ollama.chat(
            model=VLM_MODEL,
            messages=[{
                'role': 'user',
                'content': 'Describe this image in detail.',
                'images': [str(image_path)]
            }]
        )
        return response['message']['content']
    except Exception as e:
        print(f"❌ Local Inference Error: {e}")
        return f"Error running local model: {str(e)}"