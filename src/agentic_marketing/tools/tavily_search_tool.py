from crewai_tools import TavilySearchTool

# Initialize the official CrewAI Tavily tool
# This automatically uses TAVILY_API_KEY from environment variables
tavily_tool = TavilySearchTool()
