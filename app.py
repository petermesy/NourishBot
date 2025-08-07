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
    gr.Markdown("## 🥗 AI Nutrition Coach – Gemini Edition")
    with gr.Row():
        image_input = gr.Image(type="filepath", label="Upload Food Image")
        diet_pref = gr.Dropdown(["None", "Vegan", "Vegetarian", "Gluten-free", "Keto"], label="Diet Preference")
        workflow = gr.Dropdown(["Recipe", "Analysis"], label="Select Workflow")
    output = gr.Textbox(label="Result")
    submit = gr.Button("Analyze")
    submit.click(process, inputs=[image_input, diet_pref, workflow], outputs=output)

demo.launch(server_port=5000)