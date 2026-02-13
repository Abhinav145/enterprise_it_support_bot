# 📘 Enterprise IT Support Bot – Project Documentation

## 1. Introduction
Large enterprises handle thousands of IT issues daily. Manual resolution using long troubleshooting guides and scattered ticket history leads to slow response times and increased operational costs.

This project implements an **Enterprise IT Support Bot** using GenAI-inspired techniques to compress knowledge sources and generate concise IT solutions.

---

## 2. Objectives
- Reduce IT issue resolution time
- Compress large troubleshooting documents
- Utilize historical ticket data effectively
- Build a scalable and enterprise-ready backend
- Design a CPU-friendly GenAI pipeline

---

## 3. System Architecture

User → FastAPI Backend → GenAI Processing → Solution Generator → Response

---

## 4. Technology Stack

- Language: Python 3.12  
- Backend Framework: FastAPI  
- API Server: Uvicorn  
- AI Logic: GenAI-inspired summarization  
- Platform: CPU-based (Intel friendly)

---

## 5. Project Structure

enterprise_it_support_bot/
├── app/
│ ├── main.py
│ ├── genai_engine.py
│ ├── compressor.py
│ ├── ticket_analyzer.py
│ └── init.py
├── data/
│ ├── troubleshooting.txt
│ └── tickets.txt
├── docs/
│ └── index.md
├── requirements.txt
└── README.md


---

## 6. Functional Workflow
1. User submits an IT issue via API
2. Backend loads troubleshooting guide and ticket history
3. Text data is compressed to reduce processing overhead
4. Relevant insights are combined
5. A concise IT solution is generated

---

## 7. API Endpoints

### Health Check
GET /

Response:
```json
{"status":"running"}
Solve IT Issue
POST /solve

Request:

{
  "issue": "Laptop is slow and freezing"
}
Response:

{
  "solution": "Suggested troubleshooting steps..."
}
8. How to Run the Project
python -m pip install -r requirements.txt
python -m uvicorn app.main:app
Open:
http://127.0.0.1:8000/docs

9. Results and Benefits
Faster IT issue resolution

Reduced support cost

Improved productivity

Scalable enterprise architecture

10. Future Enhancements
Full LLM integration

Vector database (FAISS)

Intel OpenVINO optimization

Web-based dashboard

11. Conclusion
This project demonstrates how GenAI-based summarization combined with a robust backend can improve enterprise IT support efficiency while remaining cost-effective and scalable.

12. Author
Abhinav Bhardwaj
B.Tech CSE (AI)