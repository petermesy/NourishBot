# app.py
import gradio as gr
from crew import run_workflow

def process(image, diet_pref, workflow):
    result = run_workflow(image, diet_pref, workflow)
    return str(result)

with gr.Blocks() as demo:
    gr.Markdown("## 🥗 AI Nutrition Coach – NourishBot")
    
    with gr.Row():
        image_input = gr.Image(type="filepath", label="Upload Food Image")
        diet_pref = gr.Dropdown(["None", "Vegan", "Vegetarian", "Gluten-free", "Keto"], label="Diet Preference")
        workflow = gr.Dropdown(["Recipe", "Analysis"], label="Select Workflow")
    
    output = gr.Textbox(label="Result")
    submit = gr.Button("Analyze")
    submit.click(process, inputs=[image_input, diet_pref, workflow], outputs=output)

demo.launch(server_port=5000)
