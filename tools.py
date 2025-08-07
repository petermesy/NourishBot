import requests
from PIL import Image
import io
import base64

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llava:7b"

def image_to_base64(image_path_or_bytes):
    if isinstance(image_path_or_bytes, str):
        with open(image_path_or_bytes, "rb") as f:
            img_bytes = f.read()
    else:
        img_bytes = image_path_or_bytes
    return base64.b64encode(img_bytes).decode("utf-8")

class VisionTool:
    def run(self, image):
        # image: file path, bytes, or numpy array
        if hasattr(image, 'read'):
            img_bytes = image.read()
        elif isinstance(image, bytes):
            img_bytes = image
        elif isinstance(image, str):
            with open(image, "rb") as f:
                img_bytes = f.read()
        else:
            # likely numpy array from gradio
            img = Image.fromarray(image)
            buf = io.BytesIO()
            img.save(buf, format="JPEG")
            img_bytes = buf.getvalue()
        img_b64 = image_to_base64(img_bytes)
        prompt = "List the foods you see in this image, separated by commas. Be detailed."
        data = {
            "model": MODEL,
            "prompt": prompt,
            "images": [img_b64],
            "stream": False
        }
        response = requests.post(OLLAMA_URL, json=data)
        return response.json().get("response", "No response")

class NutritionTool:
    def run(self, ingredients):
        prompt = f"Give a nutritional breakdown for: {', '.join(ingredients)}"
        data = {
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
        response = requests.post(OLLAMA_URL, json=data)
        return response.json().get("response", "No response")

class RecipeTool:
    def run(self, ingredients, diet_pref):
        prompt = f"Suggest a {diet_pref} recipe using: {', '.join(ingredients)}"
        data = {
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
        response = requests.post(OLLAMA_URL, json=data)
        return response.json().get("response", "No response")