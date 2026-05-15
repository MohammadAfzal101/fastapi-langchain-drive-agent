from app.agent.agent import get_agent_executor

print("Initializing agent...")
executor = get_agent_executor()

print("Invoking agent with query...")
try:
    response = executor.invoke({"input": "find all the pdf file"})
    print("Full Agent Response Object:")
    print(response)
except Exception as e:
    print("Agent failed:", e)
