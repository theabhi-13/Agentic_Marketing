from crewai.tools import tool
from tavily import TavilyClient
import os
from typing import List, Dict


@tool("Tavily Market Intelligence Search")
def tavily_search(query: str) -> List[Dict]:
    """
    Perform real-time web research using Tavily.

    Use this tool to:
    - Discover 2026 industry and domain trends
    - Identify competitors in a specific niche
    - Find B2B companies in a target industry
    - Detect public pain signals (news, jobs, reviews)

    Input:
    - query (str): A well-formed research query

    Output:
    - List of structured search results containing:
      title, url, and snippet
    """
    
    tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    response = tavily_client.search(query, max_results=5)
    results = response.get("results", [])

    structured_results = []

    for item in results:
        structured_results.append({
            "title": item.get("title"),
            "url": item.get("url"),
            "snippet": item.get("content") or item.get("content")
        })

    return structured_results
