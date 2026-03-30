# 🤖 Personal Assistant (ADK Multi-Agent System)

This project is a multi-agent AI system built using the **Google Cloud Agentic Development Kit (ADK)**. It coordinates Task, Calendar, and Notes agents to help you manage your digital life.

## 🌟 Key Features
*   **Orchestrator**: A root agent that understands your intent and delegates to specialized sub-agents.
*   **Task Manager**: Create and list tasks stored in a PostgreSQL database.
*   **Notes Keeper**: Capture and retrieve personal notes.
*   **Calendar Assistant**: Schedule and view events.
*   **ADK Web UI**: A clean, interactive chat interface for interacting with your agents.

## 🏗️ Project Structure
```
personal-assistant/
├── agent.py            # 🧠 ADK Agents (Root + Sub-agents)
├── tools.py            # 🛠️ Database tools used by agents
├── db.py               # 💾 SQLAlchemy Models & Session
├── Dockerfile          # 🐳 Cloud Run container configuration
├── requirements.txt    # 📦 Project dependencies
└── deploy.sh           # 🚀 Deployment script
```

## 🚀 Quick Start (Local Development)

1.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Set up Environment**:
    Create a `.env` file (based on `.env.example` or your credentials):
    ```env
    GOOGLE_API_KEY="AIzaSy..."
    DATABASE_URL="sqlite:///./personal_assistant.db"
    ```

3.  **Launch the ADK Web UI**:
    ```bash
    adk web . --port 8080
    ```
    Open `http://localhost:8080` to start chatting!

## ☁️ Deployment to Google Cloud Run

The project is optimized for deployment to **Google Cloud Run**.

1.  **Authenticate**:
    ```bash
    gcloud auth login
    gcloud auth application-default login
    ```

2.  **Deploy using the script**:
    ```bash
    chmod +x deploy.sh
    ./deploy.sh
    ```
    *Alternatively, use the ADK CLI directly*:
    ```bash
    adk deploy cloud_run --project YOUR_PROJECT_ID --region YOUR_REGION
    ```

## 🛠️ Built With
*   [Agentic Development Kit (ADK)](https://github.com/google/adk)
*   [Gemini 1.5 Flash](https://deepmind.google/technologies/gemini/)
*   [SQLAlchemy](https://www.sqlalchemy.org/)
*   [Cloud Run](https://cloud.google.com/run)
