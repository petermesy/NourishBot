# crew.py


from crewai import Crew
from agents import vision_agent

def run_workflow(image_path):
    crew = Crew(
        agents=[vision_agent],
        tasks=[{
            "agent": vision_agent,
            "description": f"Analyze the food items in this image: {image_path}",
            "expected_output": "A list of food items"
        }]
    )
    result = crew.kickoff()
    print(result)
