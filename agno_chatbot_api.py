from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agno.agent import Agent
from agno.models.openai.chat import OpenAIChat
from agno.db.in_memory import InMemoryDb
import uuid
import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = FastAPI(title="Agno Chatbot API")

# Check API key
api_key = os.getenv('OPENAI_API_KEY')
if not api_key:
    print("ERROR: OPENAI_API_KEY environment variable not set!")
else:
    print(f"OPENAI_API_KEY is set (length: {len(api_key)})")

# Enable CORS for web embedding
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for sessions
sessions = {}

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    session_id: str

def create_agent():
    """Create a new Agno agent instance"""
    return Agent(
        model=OpenAIChat(id="gpt-5-nano"),
        db=InMemoryDb(),
        add_history_to_context=True,
        num_history_runs=5,
        stream=False,  # Disable streaming for simple HTTP API
        markdown=True,
        telemetry=False,
    )

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Handle chat messages"""
    print(f"Received request: message='{request.message}', session_id='{request.session_id}'")
    try:
        # Get or create session
        session_id = request.session_id or str(uuid.uuid4())

        if session_id not in sessions:
            sessions[session_id] = create_agent()

        agent = sessions[session_id]

        # Get response from agent
        response = agent.run(request.message)

        return ChatResponse(
            response=response.content,
            session_id=session_id
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"status": "running", "message": "Agno Chatbot API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)