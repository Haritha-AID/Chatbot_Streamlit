
import os
import streamlit as st
from pydantic_ai import Agent
from pydantic_ai.common_tools.tavily import tavily_search_tool

# Get API Keys securely
groq_api_key = st.secrets["GROQ_API_KEY"]
tavily_api_key = st.secrets["TAVILY_API_KEY"]

# Set Groq API Key
os.environ["GROQ_API_KEY"] = groq_api_key

# Create Tavily Search Tool
search_tool = tavily_search_tool(tavily_api_key)

# Create AI Agent
agent = Agent(
    "groq:openai/gpt-oss-20b",
    tools=[search_tool],
    system_prompt=(
        "You are a helpful AI assistant. "
        "Answer user questions clearly and accurately. "
        "Use Tavily web search to find current information "
        "when required."
    )
)

# Search Function
async def search_result(query: str):
    try:
        response = await agent.run(query)
        return response.output

    except Exception as e:
        return f"Error: {str(e)}"
