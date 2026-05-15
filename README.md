<div align="center">
  <img src="https://images.unsplash.com/photo-1620712943543-bcc4688e7485?q=80&w=2000&auto=format&fit=crop" alt="AI Agent Banner" width="100%" height="250" style="object-fit: cover; border-radius: 10px;">

  # 🌌 Nexus AI: File Discovery Agent
  **Your intelligent, conversational gateway to Google Drive.**

  [![Python](https://img.shields.io/badge/Python-3.12+-blue.svg?logo=python&logoColor=white)](https://python.org)
  [![FastAPI](https://img.shields.io/badge/FastAPI-Production_Ready-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
  [![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B.svg?logo=streamlit&logoColor=white)](https://streamlit.io)
  [![LangChain](https://img.shields.io/badge/LangChain-Agents-black.svg?logo=langchain)](https://langchain.com)
  [![Groq](https://img.shields.io/badge/Groq-Llama_3.3-f55036.svg)](https://groq.com)

  <br/>

  ### 🚀 [Try the Live Demo Here!](https://fastapi-langchain-drive-agent-eauy384xfuyvs7eyadqhpx.streamlit.app/)
</div>

<br/>

## 📖 Overview

**Nexus AI** is a professional, production-ready AI assistant that allows users to seamlessly search, filter, and discover files across Google Drive using natural English. 

Instead of dealing with complex Drive search queries, you can simply ask:
> *"Find all my PDF reports from last month"* or *"Show me the Excel sheet named 'Financials'"*

The system features a highly decoupled architecture: a **FastAPI backend** running LangChain Tool-Calling Agents powered by Groq's lightning-fast inference, and a beautiful, glassmorphic **Streamlit frontend**.

---

## ✨ Key Features

- 🧠 **Conversational Intelligence:** Powered by `llama-3.3-70b-versatile` via Groq.
- 🛠️ **Autonomous Tool Calling:** The AI automatically extracts your intent and builds complex Google Drive `q` parameter queries behind the scenes.
- 🔒 **Secure Authentication:** Utilizes Google Cloud Service Accounts for secure, headless Drive access.
- 🎨 **Premium UI/UX:** A bespoke Streamlit interface featuring animated CSS gradients, glassmorphism containers, and typing animations.
- 🛡️ **Production-Grade Error Handling:** Smart frontend interceptors gracefully handle expired API keys, deprecated models, and rate limits.

---

## 🏗️ Architecture

```mermaid
graph LR
    A[User] -->|Natural Language| B(Streamlit Frontend)
    B -->|REST API Request| C{FastAPI Backend}
    C -->|Invokes Agent| D[LangChain Agent]
    D <-->|LLM Reasoning| E((Groq AI Model))
    D -->|Tool Execution| F[Google Drive Service]
    F <-->|Query API| G[(Google Drive)]
    D -->|Final Response| C
    C -->|JSON| B
```

---

## 💻 Tech Stack

* **Backend Framework:** FastAPI, Uvicorn, Pydantic
* **AI & Orchestration:** LangChain, LangGraph, Groq Cloud API
* **Frontend:** Streamlit, Custom HTML/CSS
* **Cloud Integration:** Google Drive API (`google-api-python-client`), OAuth2

---

## 🚀 Getting Started (Local Development)

### 1. Clone & Setup
```bash
git clone https://github.com/your-username/ai-file-discovery.git
cd ai-file-discovery
```

### 2. Configure Environment Variables
Create a `.env` file in the `backend/` directory:
```env
GROQ_API_KEY=gsk_your_groq_api_key
GOOGLE_DRIVE_FOLDER_ID=your_target_folder_id_if_applicable
SERVICE_ACCOUNT_FILE=credentials/service_account.json
```

### 3. Add Google Credentials
Place your `service_account.json` obtained from the Google Cloud Console inside the `credentials/` folder.

### 4. Start the Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m app.main
```
*The backend will run on `http://localhost:8000`*

### 5. Start the Frontend
Open a **new terminal** in the project root:
```bash
pip install -r requirements.txt
python -m streamlit run frontend/app.py
```
*The frontend will be available at `http://localhost:8501`*

---

## 🌐 Production Deployment

This project is decoupled for easy deployment.
1. **Backend (Render / Railway):** Host the `backend/` folder as a web service. Ensure you add `GROQ_API_KEY` and your Google credentials to the environment secrets. Set the start command to `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.
2. **Frontend (Streamlit Cloud):** Point Streamlit Community Cloud to `frontend/app.py`. Under advanced settings, set the environment variable `BACKEND_API_URL` to point to your live FastAPI endpoint.

---
<div align="center">
  <i>Designed and built by Mohammed Afzal</i>
</div>
