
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

# --- Agent, Task, Crew abstractions ---
class Task:
    def __init__(self, name, data=None):
        self.name = name
        self.data = data
        self.result = None

class Agent:
    def __init__(self, name):
        self.name = name
        self.next_agent = None

    def set_next(self, agent):
        self.next_agent = agent

    def handle(self, task):
        raise NotImplementedError

class VisionAgent(Agent):
    def __init__(self):
        super().__init__("VisionAgent")

    def handle(self, task):
        image = task.data
        # image: file path, bytes, or numpy array
        if hasattr(image, 'read'):
            img_bytes = image.read()
        elif isinstance(image, bytes):
            img_bytes = image
        elif isinstance(image, str):
            with open(image, "rb") as f:
                img_bytes = f.read()
        else:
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
        ingredients = response.json().get("response", "No response")
        task.result = ingredients
        if self.next_agent:
            task.data = [i.strip() for i in ingredients.split(",") if i.strip()]
            return self.next_agent.handle(task)
        return ingredients

class NutritionAgent(Agent):
    def __init__(self):
        super().__init__("NutritionAgent")

    def handle(self, task):
        ingredients = task.data
        prompt = f"Give a nutritional breakdown for: {', '.join(ingredients)}"
        data = {
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
        response = requests.post(OLLAMA_URL, json=data)
        nutrition = response.json().get("response", "No response")
        task.result = nutrition
        if self.next_agent:
            task.data = nutrition
            return self.next_agent.handle(task)
        return nutrition

class RecipeAgent(Agent):
    def __init__(self, diet_pref=None):
        super().__init__("RecipeAgent")
        self.diet_pref = diet_pref

    def handle(self, task):
        ingredients = task.data[0] if isinstance(task.data, tuple) else task.data
        diet_pref = task.data[1] if isinstance(task.data, tuple) else self.diet_pref
        prompt = f"Suggest a {diet_pref} recipe using: {', '.join(ingredients)}"
        data = {
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
        response = requests.post(OLLAMA_URL, json=data)
        recipe = response.json().get("response", "No response")
        task.result = recipe
        return recipe

class Crew:
    def __init__(self, agents):
        self.agents = agents
        # Chain agents
        for i in range(len(agents) - 1):
            agents[i].set_next(agents[i+1])

    def run(self, task):
        if self.agents:
            return self.agents[0].handle(task)
        return None

# --- For backward compatibility with app.py ---
class VisionTool:
    def run(self, image):
        agent = VisionAgent()
        task = Task("vision", data=image)
        return agent.handle(task)

class NutritionTool:
    def run(self, ingredients):
        agent = NutritionAgent()
        task = Task("nutrition", data=ingredients)
        return agent.handle(task)

class RecipeTool:
    def run(self, ingredients, diet_pref):
        agent = RecipeAgent(diet_pref)
        task = Task("recipe", data=ingredients)
        return agent.handle(task)