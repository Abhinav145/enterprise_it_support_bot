from fastapi import FastAPI
from app.genai_engine import generate_solution

app = FastAPI(title="Enterprise IT Support Bot")

def load_data():
    with open("data/troubleshooting.txt", "r", encoding="utf-8") as f:
        guide = f.read()
    with open("data/tickets.txt", "r", encoding="utf-8") as f:
        tickets = f.read()
    return guide, tickets

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/solve")
def solve_issue(issue: str):
    guide, tickets = load_data()
    solution = generate_solution(issue, guide, tickets)
    return {"solution": solution}


