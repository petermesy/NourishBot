# agents.py
from crewai import Agent
from tools import NutritionTool, RecipeTool, VisionTool


vision_agent = Agent(
    name="VisionAgent",
    description="Identifies food items from an image",
    role="Vision Analyst",
    goal="Identify all food items in the provided image.",
    backstory="An expert in visual food recognition, assisting users in identifying ingredients from images.",
    tools=[VisionTool()]
)


nutrition_agent = Agent(
    name="NutritionAgent",
    description="Provides nutritional breakdown for identified foods",
    role="Nutrition Specialist",
    goal="Analyze ingredients and provide nutritional information.",
    backstory="A nutrition expert who calculates and explains the nutritional value of foods.",
    tools=[NutritionTool()]
)


recipe_agent = Agent(
    name="RecipeAgent",
    description="Suggests recipes based on ingredients and dietary preferences",
    role="Recipe Creator",
    goal="Suggest creative recipes based on available ingredients and dietary preferences.",
    backstory="A culinary expert who crafts delicious recipes tailored to user needs.",
    tools=[RecipeTool()]
)
