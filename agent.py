from langchain_openai import AzureChatOpenAI
import os
from dotenv import load_dotenv
from tools import analyze_csv_data

load_dotenv()

# Initialize Azure OpenAI model
llm = AzureChatOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version="2025-01-01-preview",
    deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
    temperature=0
)

def process_query(query: str, filepath: str) -> str:
    """Process user query about CSV data using the AI agent."""
    # Directly call the tool function
    result = analyze_csv_data(filepath, query)
    return result
