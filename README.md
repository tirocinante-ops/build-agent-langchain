# AI Agent with LangChain, FastAPI, and Sevalla

Build and deploy your first AI agent using LangChain, FastAPI, and Sevalla.

## Overview

This project walks through building an AI agent that reads messages, reasons about them, and calls functions on its own. The agent is wrapped in a FastAPI server and deployed to Sevalla.

## What You'll Learn

- What LangChain is and how to build an agent
- How to wrap your agent with FastAPI
- How to deploy your AI agent to Sevalla

## Prerequisites

- Python 3.8+
- An OpenAI API key
- A Sevalla account (for deployment)

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
cd build-agent-langchain
```

### 2. Install dependencies

```bash
pip install fastapi uvicorn langchain python-dotenv
```

### 3. Set up a virtual environment (Recommended)

Create and activate a virtual environment before installing dependencies:

**On macOS and Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:"

```bash
python -m venv venv
venv\Scripts\activate.bat
```

### 4. Set up environment variables

Create a `.env` file in the project root and add your OpenAI API key:

```
OPENAI_API_KEY=<your-openai-api-key>
```

### 5. Run the agent locally

```bash
python main.py
```

The server will start on `http://0.0.0.0:8000` (or the port specified by the `PORT` environment variable).

## Project Structure

```
build-agent-langchain/
├── main.py          # FastAPI server wrapping the LangChain agent
├── .env             # Environment variables (OPENAI_API_KEY)
├── requirements.txt # Python dependencies
└── README.md        # This file
```

## API Endpoints

### GET /

Returns a welcome message.

```json
{
  "message": "Welcome to your first agent"
}
```

### POST /chat

Sends a message to the agent and returns a reply.

**Request:**

```json
{
  "message": "What is the weather in san francisco?"
}
```

**Response:**

```json
{
  "reply": "It's always sunny in san francisco!"
}
```

## Example Usage

### With cURL

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is the weather in san francisco?"}'
```

### With Python

```python
import requests

response = requests.post(
    "http://localhost:8000/chat",
    json={"message": "What is the weather in san francisco?"}
)
print(response.json())
```

## Deployment to Sevalla

1. Push this project to GitHub.
2. Log in to [Sevalla](https://app.sevalla.com/login).
3. Go to Applications → Create new application.
4. Link your GitHub repository and use the default settings.
5. Add your `OPENAI_API_KEY` as an environment variable in the Sevella dashboard.
6. Click Deploy now.

Once deployed, visit your app URL (ending with `sevalla.app`) and test the `/chat` endpoint.

## Extending the Agent

You can extend this agent by:

- Adding more tools (e.g., real weather API, database queries, calculators)
- Replacing the mock `get_weather` function with a real API integration
- Adding more complex system prompts and agent logic
- Plugging in different language models supported by LangChain

## License

This project is based on the freeCodeCamp article: [How to Build and Deploy an AI Agent with LangChain, FastAPI, and Sevalla](https://www.freecodecamp.org/news/build-ai-agent-with-langchain-fastapi-and-sevalla/)