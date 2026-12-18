
import streamlit as st
from agent import search_result
import asyncio

# Page Configuration
st.set_page_config(
    page_title="Groq AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# Title
st.title("🤖 Groq AI Assistant")
st.write("Ask any question and get answers using AI and web search.")

# User Input
data = st.text_input(
    "Ask a question about Groq AI:",
    key="query"
)

# Search Button
if st.button("Search"):

    if data.strip():

        with st.spinner("Searching..."):

            result = asyncio.run(search_result(data))

        st.success("Search completed!")
        st.write(result)

    else:
        st.warning("Please enter a question before searching.")
