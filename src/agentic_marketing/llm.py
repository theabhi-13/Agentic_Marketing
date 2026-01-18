import os 
from crewai import LLM
from dotenv import load_dotenv

load_dotenv()

openrouter_llm=LLM(
    model=os.getenv("MODEL"),
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("OPENROUTER_API_KEY")
)

