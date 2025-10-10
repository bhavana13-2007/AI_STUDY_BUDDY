# AI Study Buddy 🧠
## 🚀 **[Try AI Study Buddy Here!!!](https://huggingface.co/spaces/suryavamshibhavana/AI_STUDY_BUDDY)**
This is a simple web application built with Python and Gradio that uses the Gemini API to function as an interactive study assistant.

## How It Works

* **Technology:** Python, Gradio (for the chat interface), and the Google GenAI SDK.
* **Purpose:** To explain concepts, give examples, and quiz the user on any topic.

## Deployment Instructions

This app is designed to be deployed on a platform like **Render** or **Hugging Face Spaces**.I have used the Hugging Face platform.

### 1. Key Files

The project needs these two files:
1.  `app.py` (The application code)
2.  `requirements.txt` (Lists the needed libraries: `google-genai` and `gradio`)

### 2. Required Secret (API Key)

**YOU MUST NOT** put your Gemini API Key in the code. Instead, set it securely as a secret environment variable on your deployment platform:

* **Variable Name:** `GEMINI_API_KEY`
* **Value:** In secret of Huggingface spaces

### 3. Deployment Commands

When setting up the web service, use these commands:

* **Build:** `pip install -r requirements.txt`
* **Start:** `python app.py`

Once deployed, the service will provide the permanent link to your live chat app.

Check out the configuration reference at https://huggingface.co/docs/hub/spaces-config-reference
