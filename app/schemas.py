from pydantic import BaseModel

class IssueRequest(BaseModel):
    issue: str

class IssueResponse(BaseModel):
    solution: str
