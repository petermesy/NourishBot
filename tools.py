# tools.py
from crewai.tools import BaseTool


class VisionTool(BaseTool):
    name: str = "VisionTool"
    description: str = "Identifies food items from an image."

    def _run(self, image_path: str) -> list:
        # In real app, call Llama Vision model here
        return ["apple", "banana", "yogurt"]


class NutritionTool(BaseTool):
    name: str = "NutritionTool"
    description: str = "Provides nutritional breakdown for identified foods."

    def _run(self, ingredients: list) -> dict:
        # Dummy nutrient data (replace with API)
        return {
            "Calories": 250,
            "Protein": "8g",
            "Carbs": "30g",
            "Fat": "10g"
        }


class RecipeTool(BaseTool):
    name: str = "RecipeTool"
    description: str = "Suggests recipes based on ingredients and dietary preferences."

    def _run(self, ingredients: list, diet_pref: str) -> str:
        if diet_pref.lower() == "vegan":
            return f"Vegan smoothie with {', '.join(ingredients)} and almond milk."
        return f"Fruit parfait with {', '.join(ingredients)} and yogurt."
