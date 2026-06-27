from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import ollama

app = FastAPI(title="Local LLM Chatbot API")

# Allow requests from Streamlit
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request body
class PromptRequest(BaseModel):
    prompt: str

# Home route
@app.get("/")
def home():
    return {
        "message": "Local LLM Chatbot API is running!"
    }

# Chat endpoint
@app.post("/generate")
def generate(data: PromptRequest):
    try:
        response = ollama.chat(
            model="llama3",
            messages=[
                {
                    "role": "user",
                    "content": data.prompt
                }
            ]
        )

        return {
            "response": response["message"]["content"]
        }

    except Exception as e:
        return {
            "error": str(e)
        }
    return {
        "response": response["message"]["content"]
    }