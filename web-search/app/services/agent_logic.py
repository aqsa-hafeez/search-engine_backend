from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from app.core.config import settings
from app.services.web_tool import internet_search
from langchain_core.messages import SystemMessage

# Model Configuration
llm = ChatGroq(
    model=settings.GROQ_MODEL,
    api_key=settings.GROQ_API_KEY,
    temperature=0.3
)

# System Message for Consensus
system_message = (
    "You are an expert Research Analyst. Your goal is to provide a 'Consensus Summary' "
    "by analyzing the top search results. Identify common points, highlight conflicts, "
    "and provide a final 'Consensus' (Nichor) in a structured format."
)

tools = [internet_search]

# Agent Creation
search_agent = create_react_agent(llm, tools)

# Ensure this name matches EXACTLY what you import in routes
async def run_consensus_agent(topic: str):
    system_msg = SystemMessage(content=system_message)
    user_msg = ("user", f"Provide a summarized consensus for: {topic}")
    
    response = await search_agent.ainvoke({
        "messages": [system_msg, user_msg]
    })
    return response["messages"][-1].content