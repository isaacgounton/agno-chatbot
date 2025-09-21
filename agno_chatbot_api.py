from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, Optional
import uvicorn
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from agents.customer_service_agent import customer_service_agent
from teams.team_customer_service import get_sequential_responses, sequential_team
import asyncio

app = FastAPI(title="Agno Chatbot API", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Session storage for conversations
class SessionManager:
    def __init__(self):
        self.sessions: Dict[str, Dict[str, Any]] = {}

    def get_session(self, session_id: str) -> Optional[Dict[str, Any]]:
        return self.sessions.get(session_id)

    def create_session(self, session_id: str) -> Dict[str, Any]:
        session = {
            "id": session_id,
            "created_at": datetime.now(),
            "messages": [],
            "conversation_history": []
        }
        self.sessions[session_id] = session
        return session

    def add_message(self, session_id: str, role: str, content: str):
        session = self.get_session(session_id)
        if session:
            session["messages"].append({
                "role": role,
                "content": content,
                "timestamp": datetime.now()
            })
            session["conversation_history"].append(f"{role}: {content}")

session_manager = SessionManager()

class ChatRequest(BaseModel):
    message: str
    sessionId: str

class ChatResponse(BaseModel):
    response: str
    sessionId: str
    timestamp: datetime

class TeamChatResponse(BaseModel):
    responses: list
    sessionId: str
    timestamp: datetime
    isTeamResponse: bool = True

@app.get("/")
async def root():
    return {"message": "Agno Chatbot API is running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now()}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        # Get or create session
        session = session_manager.get_session(request.sessionId)
        if not session:
            session = session_manager.create_session(request.sessionId)

        # Add user message to session
        session_manager.add_message(request.sessionId, "user", request.message)

        # Get response from Agno agent
        agent_response = customer_service_agent.run(request.message)
        response = str(agent_response.content)

        # Add bot response to session
        session_manager.add_message(request.sessionId, "bot", response)

        return ChatResponse(
            response=response,
            sessionId=request.sessionId,
            timestamp=datetime.now()
        )

    except Exception as e:
        print(f"Error processing chat request: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.post("/chat/team", response_model=TeamChatResponse)
async def chat_team(request: ChatRequest):
    try:
        # Get or create session
        session = session_manager.get_session(request.sessionId)
        if not session:
            session = session_manager.create_session(request.sessionId)

        # Add user message to session
        session_manager.add_message(request.sessionId, "user", request.message)

        # Get sequential responses from team
        team_response = await get_sequential_responses(request.message, "sequential")

        if team_response["success"]:
            # Add each team response to session
            for response in team_response["responses"]:
                session_manager.add_message(request.sessionId, response["agent"], response["content"])

            return TeamChatResponse(
                responses=team_response["responses"],
                sessionId=request.sessionId,
                timestamp=datetime.now()
            )
        else:
            # Fallback to single agent if team fails
            agent_response = customer_service_agent.run(request.message)
            response = str(agent_response.content)
            session_manager.add_message(request.sessionId, "bot", response)

            return TeamChatResponse(
                responses=[{"agent": "Customer Service Agent", "role": "fallback", "content": response}],
                sessionId=request.sessionId,
                timestamp=datetime.now()
            )

    except Exception as e:
        print(f"Error processing team chat request: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/sessions/{session_id}")
async def get_session(session_id: str):
    session = session_manager.get_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session

@app.delete("/sessions/{session_id}")
async def delete_session(session_id: str):
    if session_id not in session_manager.sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    del session_manager.sessions[session_id]
    return {"message": "Session deleted successfully"}

@app.get("/sessions")
async def list_sessions():
    return {"sessions": list(session_manager.sessions.keys())}

if __name__ == "__main__":
    uvicorn.run(
        "agno_chatbot_api:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )