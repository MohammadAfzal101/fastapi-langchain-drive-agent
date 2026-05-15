import os
from langchain_groq import ChatGroq
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain import hub
from .tools import search_drive
from .prompts import SYSTEM_PROMPT
from .memory import get_memory
from ..config import Config

def get_agent_executor():
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        groq_api_key=Config.GROQ_API_KEY
    )
    
    tools = [search_drive]
    
    # Use the modern tool calling prompt
    prompt = hub.pull("hwchase17/openai-tools-agent")
    
    agent = create_tool_calling_agent(llm, tools, prompt)
    
    return AgentExecutor(
        agent=agent, 
        tools=tools, 
        verbose=True,
        memory=get_memory()
    )
