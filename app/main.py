import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai_agent import initialize_agent
import state

app = FastAPI(title="GenAI Grammar Agent")

class QueryRequest(BaseModel):
    question: str

@app.on_event("startup")
async def startup_event():
    initialize_agent()

@app.post("/query")
async def query_agent(request: QueryRequest):
    if not request.question:
        raise HTTPException(status_code=400, detail="Question is required")

    if state.agent_executor is None:
        return {"answer": "Agent is not initialized. Please check logs."}

    try:
        response = state.agent_executor.invoke(
            {"input": request.question},
            config={"configurable": {"session_id": "default_session"}}
        )
        return {"answer": response["output"]}
    except Exception as e:
        logging.error(f"Error during agent execution: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy", "agent_ready": state.agent_executor is not None}