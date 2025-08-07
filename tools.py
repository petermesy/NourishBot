import google.generativeai as genai
from dotenv import load_dotenv
import os
import base64

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
print(list(genai.list_models()))
class VisionTool:
    def run(self, image):
        import io
        import os

        # If image is a file path (str), read as bytes
        if isinstance(image, str) and os.path.exists(image):
            with open(image, "rb") as img_file:
                image_bytes = img_file.read()
        # If image is bytes (from Gradio), use directly
        elif isinstance(image, bytes):
            image_bytes = image
        # If image is a numpy array (from Gradio), convert to bytes
        else:
            try:
                from PIL import Image
                import numpy as np
                if isinstance(image, np.ndarray):
                    img = Image.fromarray(image)
                    buf = io.BytesIO()
                    img.save(buf, format="JPEG")
                    image_bytes = buf.getvalue()
                else:
                    raise ValueError("Unsupported image type")
            except Exception as e:
                raise ValueError(f"Unsupported image input: {e}")

        # Gemini expects a dict with mime_type and base64-encoded data
        image_dict = {
            "mime_type": "image/jpeg",
            "data": base64.b64encode(image_bytes).decode("utf-8")
        }

        model = genai.GenerativeModel('gemini-1.5-pro')
        response = model.generate_content([
            "List the foods you see in this image, separated by commas. Be detailed.",
            image_dict
        ])
        return response.text
class NutritionTool:
    def run(self, ingredients):
        # You can use Gemini for this too, or hardcode for now
        prompt = f"Give a nutritional breakdown for: {', '.join(ingredients)}"
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(prompt)
        return response.text

class RecipeTool:
    def run(self, ingredients, diet_pref):
        prompt = f"Suggest a {diet_pref} recipe using: {', '.join(ingredients)}"
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(prompt)
        return response.text