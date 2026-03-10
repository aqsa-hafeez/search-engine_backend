from fastapi import FastAPI
# main.py mein line 2 ko aise karein:
from app.routes import search_routes # 's' add karein

app = FastAPI(title="AI Web Search API")

@app.get("/", tags=["General"])
def read_root():
    return {"status": "Online", "message": "Search Agent is ready!"}

app.include_router(search_routes.router, prefix="/api/v1", tags=["Search"])