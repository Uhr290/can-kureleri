import os
from google import genai
from google.genai import types
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI()

def generate_stream(prompt: str):
    client = genai.Client(
        api_key=os.environ.get("GEMINI_API_KEY"),
    )
    model = "gemini-3-flash-preview"
    contents = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=prompt)],
        ),
    ]
    generate_content_config = types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            thinking_level="HIGH",
        ),
    )

    for chunk in client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    ):
        if text := chunk.text:
            yield text

@app.get("/")
def home():
    return {"status": "Tapping App is running!", "endpoint": "/generate?prompt=mesajiniz"}

@app.get("/generate")
def generate(prompt: str = "Merhaba"):
    return StreamingResponse(generate_stream(prompt), media_type="text/plain")