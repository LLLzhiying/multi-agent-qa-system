
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
from agents import LegalAgent, TechAgent, FinanceAgent, MedicalAgent
from core import DialogueManager

app = FastAPI(title="Multi-Agent QA System", version="1.0.0")

agents = [
    LegalAgent(),
    TechAgent(),
    FinanceAgent(),
    MedicalAgent()
]

dialogue_manager = DialogueManager(agents)

class QueryRequest(BaseModel):
    query: str
    reset: bool = False

class QueryResponse(BaseModel):
    response: str
    confidence: float
    source: str
    is_final: bool

@app.get("/")
async def root():
    return {"message": "Multi-Agent QA System API"}

@app.get("/agents")
async def get_agents():
    return [agent.get_info() for agent in agents]

@app.post("/query", response_model=QueryResponse)
async def process_query(request: QueryRequest):
    try:
        if request.reset:
            dialogue_manager.reset_conversation()
        
        result = dialogue_manager.process_query(request.query)
        
        return QueryResponse(
            response=result.content,
            confidence=result.confidence,
            source=result.source,
            is_final=result.is_final
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/reset")
async def reset_conversation():
    dialogue_manager.reset_conversation()
    return {"message": "Conversation reset successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
