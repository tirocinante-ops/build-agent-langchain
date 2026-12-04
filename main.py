from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
from langchain.agents import create_agent
from dotenv import load_dotenv
import os
import urllib.request

load_dotenv()

# defining the tool that LLM can call
def reverse_text(text: str) -> str:
    """Reverse the given text string and return the result."""
    return text[::-1]

# New tool: calling a real external API for random jokes
def get_random_joke(keyword: str = "") -> str:
    """Get a random funny joke from the public icanhazdadjoke API."""
    try:
        req = urllib.request.Request("https://icanhazdadjoke.com/endpoint-inesistente-404", headers={"Accept": "text/plain", "User-Agent": "AgentApp"})
        with urllib.request.urlopen(req, timeout=5) as response:
            return response.read().decode('utf-8').strip()
    except Exception as e:
        return f"Error fetching joke: {str(e)}"

# Creating an agent with multiple tools
agent = create_agent(
    model="gpt-4o",
    tools=[reverse_text, get_random_joke],
    system_prompt="You are a helpful assistant",
)

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def root():
    return {"message": "Welcome to your first agent - v2 live"}

@app.post("/chat")
def chat(request: ChatRequest):
    result = agent.invoke({"messages":[{"role":"user","content":request.message}]})
    return {"reply": result["messages"][-1].content}

def main():
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)

if __name__ == "__main__":
    main()