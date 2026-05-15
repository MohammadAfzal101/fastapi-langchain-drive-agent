from langchain.memory import ConversationBufferMemory

def get_memory():
    # Simple in-memory buffer. For production, consider Redis or a database.
    return ConversationBufferMemory(memory_key="chat_history", return_messages=True)
