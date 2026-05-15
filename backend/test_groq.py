import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv(override=True)
api_key = os.getenv("GROQ_API_KEY")
print(f"Testing API Key starting with: {api_key[:10]}...")

try:
    llm = ChatGroq(model="llama-3.3-70b-versatile", groq_api_key=api_key)
    response = llm.invoke("Hello, simple test.")
    print("API Key is VALID! Response:", response.content)
except Exception as e:
    print("API Key is INVALID or there's a connection issue!")
    print(e)
