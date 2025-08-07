import gradio as gr
from tools import VisionTool, NutritionTool, RecipeTool

vision_tool = VisionTool()
nutrition_tool = NutritionTool()
recipe_tool = RecipeTool()

def process(image, diet_pref, workflow):
    print("Received image:", image)
    print("Diet pref:", diet_pref)
    print("Workflow:", workflow)
    try:
        ingredients = vision_tool.run(image)
        print("Ingredients:", ingredients)
        if workflow == "Analysis":
            result = nutrition_tool.run(ingredients.split(","))
        else:
            result = recipe_tool.run(ingredients.split(","), diet_pref)
        print("Result:", result)
        return result
    except Exception as e:
        print("Error in process:", e)
        return f"Error: {e}"
with gr.Blocks() as demo:
    gr.Markdown("## 🥗 AI Nutrition Coach – Multi-Agent & Multimodal Edition (Ollama)")
    with gr.Accordion("ℹ️ How this app works & Tips", open=False):
        gr.Markdown('''
**Building your own AI Nutrition Coach using a Multi-Agent System and Multimodal AI**

**Key Concepts:**
- Multi-agent system: The app uses multiple specialized agents (Vision, Nutrition, Recipe) to analyze food images and provide nutrition or recipe suggestions.
- Multimodal AI: Uses a local Ollama model (`llava:7b`) to process both images and text.

**Quick Start:**
1. Make sure Ollama is running with the `llava:7b` model.
2. Click "Upload Food Image" and select a food photo.
3. Choose your diet preference and workflow (Recipe or Analysis).
4. Click "Analyze" to get results.

**Tips for the best experience:**
- Use small, clear images for faster results.
- If the app takes more than 2-3 minutes, restart it (Ctrl+C in terminal, then `python app.py`).
- Always run the app from the NourishBot folder.
- Access the app at [http://127.0.0.1:5000](http://127.0.0.1:5000).
- If you see errors or blank results, refresh the page or restart the app.

**Troubleshooting:**
- If you get a port error, make sure only one instance of Ollama is running.
- For slow responses, try smaller images or simpler prompts.
- For persistent issues, restart both Ollama and the app.

---
**Table of Contents:**
1. Building your own AI Nutrition Coach
2. Tips for the best experience
3. Quick version - run the final app
4. Setting up your development environment
5. Pre-requisite: Multimodal AI models
6. Pre-requisite: Multi-agent system
7. Understanding NourishBot agents and tasks
8. Defining the crews
9. Defining tools for agents
10. Defining custom TaskOutput classes
11. Defining the main logic
12. Launching the application
13. Conclusion and next steps
''')
    with gr.Row():
        image_input = gr.Image(type="filepath", label="Upload Food Image")
        diet_pref = gr.Dropdown(["None", "Vegan", "Vegetarian", "Gluten-free", "Keto"], label="Diet Preference")
        workflow = gr.Dropdown(["Recipe", "Analysis"], label="Select Workflow")
    output = gr.Textbox(label="Result")
    submit = gr.Button("Analyze")
    submit.click(process, inputs=[image_input, diet_pref, workflow], outputs=output)

demo.launch(server_port=5000)