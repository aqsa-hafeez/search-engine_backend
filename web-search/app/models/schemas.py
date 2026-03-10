from pydantic import BaseModel, Field

class SearchRequest(BaseModel):
    question: str = Field(..., example="What is the latest news about SpaceX Starship?")

class SearchResponse(BaseModel):
    answer: str