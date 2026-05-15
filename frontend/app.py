import streamlit as st
import requests
import uuid
import time

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="AI File Discovery",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- PREMIUM STYLING (Glassmorphism & Animations) ---
st.markdown("""
    <style>
    /* Main Background with animated gradient */
    .stApp {
        background: linear-gradient(-45deg, #0a0e17, #111827, #0f172a, #020617);
        background-size: 400% 400%;
        animation: gradientBG 15s ease infinite;
    }
    
    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* Glassmorphism Title Box */
    .title-box {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }
    
    .title-text {
        font-family: 'Inter', sans-serif;
        color: #00d2ff;
        text-shadow: 0 0 10px rgba(0, 210, 255, 0.4);
        font-weight: 800;
        font-size: 3rem !important;
        margin-bottom: 0.5rem;
    }
    
    .subtitle-text {
        color: #94a3b8;
        font-size: 1.1rem;
        font-weight: 400;
    }

    /* Adjust chat message bubbles */
    [data-testid="stChatMessage"] {
        background: rgba(255, 255, 255, 0.03);
        border-radius: 15px;
        padding: 10px;
        border: 1px solid rgba(255, 255, 255, 0.05);
        margin-bottom: 15px;
    }
    
    [data-testid="stChatMessageContent"] {
        color: #f8fafc !important; /* Ensure text is visible */
    }
    
    /* Ensure bottom container is transparent */
    div[data-testid="stBottomBlockContainer"] {
        background: transparent !important;
        background-color: transparent !important;
    }
    
    .stChatInputContainer {
        background: transparent !important;
        background-color: transparent !important;
    }
    
    /* Aggressively remove all white backgrounds from the bottom */
    div[data-testid="stBottomBlockContainer"] {
        background: transparent !important;
        background-color: transparent !important;
    }
    
    .stChatInputContainer {
        background: transparent !important;
        background-color: transparent !important;
    }

    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# --- HEADER SECTION ---
st.markdown("""
    <div class="title-box">
        <h1 class="title-text">🌌 Nexus File Discovery</h1>
        <p class="subtitle-text">Your intelligent, conversational gateway to Google Drive.</p>
    </div>
""", unsafe_allow_html=True)

# --- STATE MANAGEMENT ---
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Welcome! I am connected to your Google Drive. What files are you looking for today?"}]
if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

# --- SIDEBAR ---
with st.sidebar:
    # Premium SVG Logo for the Sidebar
    st.markdown("""
        <div style="text-align: center; padding-bottom: 20px;">
            <svg width="64" height="64" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M22 19V9a2 2 0 0 0-2-2h-6.76l-1.63-2.45A2 2 0 0 0 9.95 4H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2Z" stroke="#00d2ff" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                <path d="M11 14h2" stroke="#3a7bd5" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                <path d="M12 13v2" stroke="#3a7bd5" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                <path d="M12 9v1" stroke="#00d2ff" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
            <h2 style="margin-top: 10px; color: #00d2ff; font-weight: 600;">Control Panel</h2>
        </div>
    """, unsafe_allow_html=True)
    st.markdown("Manage your AI agent session.")
    
    st.markdown("---")
    
    # In production, use env variable. For local, use localhost.
    import os
    api_url = os.getenv("BACKEND_API_URL", "http://localhost:8000/api/v1/chat")
    
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = [{"role": "assistant", "content": "Memory cleared. How can I help you now?"}]
        st.session_state.thread_id = str(uuid.uuid4())
        st.rerun()
        
    st.markdown("---")
    st.markdown("#### 💡 Suggested Queries:")
    st.markdown("- *\"Find my PDF files\"*")
    st.markdown("- *\"Show me spreadsheets from last month\"*")
    st.markdown("- *\"Do I have any project reports?\"*")

# --- CHAT DISPLAY ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- CHAT INPUT & LOGIC ---
if prompt := st.chat_input("Ask me to find anything in your Drive..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Add AI response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        with st.spinner("Analyzing Drive..."):
            try:
                response = requests.post(
                    api_url,
                    json={"message": prompt, "thread_id": st.session_state.thread_id},
                    timeout=120
                )
                
                if response.status_code == 200:
                    ai_response = response.json().get("response", "I could not find any relevant information.")
                    
                    # Typing animation effect preserving formatting (newlines, lists)
                    import re
                    full_response = ""
                    # Split by whitespace but keep the whitespace characters
                    chunks = re.split(r'(\s+)', ai_response)
                    for chunk in chunks:
                        full_response += chunk
                        if chunk.strip(): # only delay for actual words
                            time.sleep(0.02)
                        message_placeholder.markdown(full_response + "▌")
                        
                    message_placeholder.markdown(full_response)
                    st.session_state.messages.append({"role": "assistant", "content": full_response})
                    
                else:
                    # Smart Error Handling for Production
                    try:
                        error_detail = response.json().get("detail", response.text)
                    except:
                        error_detail = response.text
                        
                    err_str = str(error_detail).lower()
                    if "api_key" in err_str or "unauthorized" in err_str:
                        st.error("🔑 **API Error:** The Groq API key is invalid or missing. Please update your environment variables.")
                    elif "model" in err_str or "decommissioned" in err_str:
                        st.error("🧠 **AI Model Error:** The selected AI model is offline or deprecated.")
                    elif "credentials" in err_str or "google" in err_str:
                        st.error("📁 **Drive Error:** Google Drive authentication failed. Please check `service_account.json`.")
                    elif "rate limit" in err_str or "429" in err_str:
                        st.error("⏳ **Rate Limited:** The AI is receiving too many requests. Please try again in a minute.")
                    else:
                        st.error(f"⚠️ **Backend Error ({response.status_code}):** {error_detail}")
                        
            except requests.exceptions.ConnectionError:
                st.error("🔌 **Connection Error:** Cannot reach the backend. Please ensure the FastAPI server is running.")
            except Exception as e:
                st.error(f"⚠️ **Unexpected Error:** {str(e)}")
