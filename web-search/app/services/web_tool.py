from langchain.tools import tool
from ddgs import DDGS  # Pehle duckduckgo_search tha

@tool
def internet_search(query: str) -> str:
    """Search the internet for multiple sources to find a consensus."""
    try:
        with DDGS() as ddgs:
            # Kam se kam 7-8 results lein taake top 5 achay mil sakein
            results = [r for r in ddgs.text(query, max_results=8)]
            if not results:
                return "No articles found for this topic."
            
            # Formatting for the LLM to understand different sources
            formatted = ""
            for i, r in enumerate(results, 1):
                formatted += f"\nSource {i}: {r['title']}\nContent: {r['body']}\n"
            return formatted
    except Exception as e:
        return f"Search error: {str(e)}"