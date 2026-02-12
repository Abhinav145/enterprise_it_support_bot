from app.compressor import compress_text
from app.ticket_analyzer import analyze_tickets

def generate_solution(issue: str, guide: str, tickets: str) -> str:
    guide_summary = compress_text(guide)
    ticket_summary = analyze_tickets(tickets)

    return f"""
Issue:
{issue}

Troubleshooting Summary:
{guide_summary}

Past Ticket Summary:
{ticket_summary}

Recommended Action:
Follow the steps above or escalate to IT support.
"""

