# app.py

import os
import gradio as gr
from google import genai

# 1. Load the API Key securely from an Environment Variable.
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

# 2. Crucial Check: Stop the app if the key is missing.
if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY environment variable is not set. "
        "You must set this key securely on your deployment platform's configuration page."
    )

# 3. Initialize the Gemini client.
try:
    client = genai.Client(api_key=GEMINI_API_KEY)
except Exception as e:
    print(f"Error initializing Gemini client: {e}")
    raise

def study_buddy_response(user_prompt, history):
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=[user_prompt]
        )
        return response.text
    except Exception as e:
        return f"API ERROR: {e}"

gr_interface = gr.ChatInterface(
    fn=study_buddy_response,
    chatbot=gr.Chatbot(height=500, type='messages'),
    textbox=gr.Textbox(placeholder="Ask me anything about your studies!", container=False, scale=7),
    title="🧠 AI Study Buddy",
    description="I'm here to help you learn! Ask me to explain a concept, give an example, or quiz you on a topic."
)

if __name__ == "__main__":
    gr_interface.launch()
