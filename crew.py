# crew.py
from crewai import Crew
from agents import vision_agent, nutrition_agent, recipe_agent

nourishbot_crew = Crew(
    agents=[vision_agent, nutrition_agent, recipe_agent]
)

def run_workflow(image_path, diet_pref, workflow):
    # Step 1: Vision
    ingredients = vision_agent.tools[0].run(image_path)
    
    if workflow.lower() == "analysis":
        # Step 2: Nutrition
        return nutrition_agent.tools[0].run(ingredients)
    
    elif workflow.lower() == "recipe":
        # Step 3: Recipe
        return recipe_agent.tools[0].run(ingredients, diet_pref)
