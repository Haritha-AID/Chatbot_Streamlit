
import os
import streamlit as st
from pydantic_ai import Agent
from pydantic_ai.common_tools.tavily import tavily_search_tool

# Get API Keys
groq_api_key = st.secrets["GROQ_API_KEY"]
tavily_api_key = st.secrets["TAVILY_API_KEY"]

# Configure Groq
os.environ["GROQ_API_KEY"] = groq_api_key

# Tavily Search Tool
search_tool = tavily_search_tool(tavily_api_key)

# Create Agent
agent = Agent(
    "groq:openai/gpt-oss-20b",
    tools=[search_tool],
    system_prompt=(
        "You are a helpful assistant that can answer "
        "questions about the current world using web search."
    )
)

# Search Function
async def search_result(query):
    response = await agent.run(query)
    return response.output
