# NourishBot – AI Nutrition Coach

NourishBot is an AI-powered nutrition assistant that helps users analyze food images, get nutritional breakdowns, and receive recipe suggestions tailored to dietary preferences.

## Features
- **Food Image Analysis:** Upload a food image and let the AI identify ingredients.
- **Nutritional Analysis:** Get a nutritional breakdown of the identified ingredients.
- **Recipe Suggestions:** Receive creative recipes based on ingredients and dietary preferences (Vegan, Vegetarian, Gluten-free, Keto, etc).
- **User-Friendly Interface:** Powered by Gradio for easy interaction.

## How It Works
1. **Upload a Food Image:** The AI vision agent identifies ingredients in the image.
2. **Select Dietary Preference:** Choose from None, Vegan, Vegetarian, Gluten-free, or Keto.
3. **Choose Workflow:** Select either 'Recipe' for recipe suggestions or 'Analysis' for nutritional breakdown.
4. **Get Results:** The app displays the result in a simple textbox.

## Project Structure
```
├── app.py           # Gradio UI and main entry point
├── crew.py          # Workflow logic
├── agents.py        # Agent definitions (Vision, Nutrition, Recipe)
├── tools.py         # Tool implementations for each agent
└── README.md        # Project documentation
```

## Getting Started

### Prerequisites
- Python 3.10+
- [crewai](https://github.com/joaomdmoura/crewAI)
- gradio
- pydantic

### Installation
1. Clone the repository or copy the project files.
2. Create and activate a virtual environment:
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```cmd
   pip install crewai gradio pydantic
   ```
4. Run the app:
   ```cmd
   py app.py
   ```
5. Open your browser and go to `http://localhost:5000`.

## Customization
- Replace the dummy logic in `tools.py` with real model/API calls for production use.
- Extend agents and tools for more advanced workflows.

## License
MIT

---
**NourishBot** – Your AI-powered nutrition companion!
