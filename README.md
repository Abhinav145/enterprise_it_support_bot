🧠 Enterprise IT Support Bot (GenAI-Based)

📌 Project Overview
The Enterprise IT Support Bot is a backend-based GenAI project designed to help organizations resolve IT issues faster and at lower cost.
It works by compressing troubleshooting guides and historical IT tickets and generating concise, actionable solutions for common IT problems.

This project demonstrates enterprise-grade backend design, GenAI integration, and cost-aware AI architecture.

🎯 Problem Statement

In large organizations:

IT troubleshooting guides are very long

Past ticket histories are scattered and hard to search

Human IT support is expensive and slow

❌ Traditional Issues

Engineers waste time reading long documents

Repeated issues increase support costs

Slow response time for employees

✅ Proposed Solution

This project builds a GenAI-powered IT Support Bot that:

Compresses large troubleshooting documents

Summarizes historical IT tickets

Generates short, relevant solutions for new IT issues

Reduces response time and operational cost

🏗️ System Architecture
User / Client
     |
     |  HTTP Request (Issue)
     v
FastAPI Backend
     |
     |-- Loads Troubleshooting Guide
     |-- Loads Ticket History
     |-- Compresses Data
     |
     v
Solution Generator
     |
     v
Concise IT Resolution

🛠️ Tech Stack
Component	Technology
Language	Python 3.12
Backend Framework	FastAPI
API Server	Uvicorn
AI Logic	GenAI-inspired summarization
Data Format	Text files
Platform	CPU-based (Intel friendly)

📂 Project Structure
enterprise_it_support_bot/
│
├── app/
│   ├── __init__.py          # Marks app as a Python package
│   ├── main.py              # FastAPI entry point
│   ├── genai_engine.py      # Core solution logic
│   ├── compressor.py        # Text compression logic
│   ├── ticket_analyzer.py   # Ticket history analyzer
│   └── schemas.py           # Data models (optional)
│
├── data/
│   ├── troubleshooting.txt # IT troubleshooting guide
│   └── tickets.txt         # Historical IT tickets
│
├── requirements.txt
└── README.md

⚙️ How the System Works (Step-by-Step)

User sends an IT issue via API

Backend loads:

Troubleshooting guide

Historical ticket data

Large text is compressed to reduce processing overhead

Relevant information is combined

A concise IT solution is generated

Response is returned to the user

🔄 API Endpoints
1️⃣ Health Check

GET /

{
  "status": "running"
}

2️⃣ Solve IT Issue

POST /solve

Request Body
{
  "issue": "My laptop is slow and freezes frequently"
}

Response
{
  "solution": "Recommended troubleshooting steps and past resolutions..."
}

▶️ How to Run the Project
1️⃣ Clone or Open Project
cd enterprise_it_support_bot

2️⃣ Install Dependencies
python -m pip install -r requirements.txt

3️⃣ Start Server
python -m uvicorn app.main:app

4️⃣ Open API Docs
http://127.0.0.1:8000/docs

🧪 Sample Data
Troubleshooting Guide (troubleshooting.txt)
Check CPU usage, memory consumption, background applications,
and update drivers if the system is slow.

Ticket History (tickets.txt)
Ticket 101: System slowdown fixed by disabling startup apps.
Ticket 204: Laptop freeze resolved after driver update.

🧠 Key Learnings

Backend-first GenAI design

Importance of stable imports and project structure

Safe incremental integration of AI logic

Enterprise API best practices

Cost-aware AI processing (compression before inference)

💡 Why This Project is Enterprise-Ready

✔ Scalable backend architecture
✔ GenAI-inspired summarization
✔ CPU-friendly (Intel optimized)
✔ Clear separation of concerns
✔ Easy to extend with LLMs or vector databases

🚀 Future Enhancements

Add real LLM summarization

Integrate vector database (FAISS)

Intel OpenVINO optimization

Web UI (Streamlit / React)

Role-based IT routing

Logging and monitoring

🎓 Intel GenAI Program Relevance

This project aligns with Intel GenAI goals by:

Using efficient AI pipelines

Optimizing for CPU execution

Demonstrating enterprise use-cases

Focusing on cost and performance

👤 Author

Abhinav Bhardwaj
B.Tech CSE (AI)
GenAI & Backend Developer

