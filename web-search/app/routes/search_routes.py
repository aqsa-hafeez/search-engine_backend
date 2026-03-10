from fastapi import APIRouter, HTTPException
from app.models.schemas import SearchRequest, SearchResponse
# Naam yahan change karein
from app.services.agent_logic import run_consensus_agent

router = APIRouter()

@router.post("/search", response_model=SearchResponse)
async def perform_search(payload: SearchRequest):
    try:
        # Yahan bhi naya naam use karein
        result = await run_consensus_agent(payload.question)
        return SearchResponse(answer=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))