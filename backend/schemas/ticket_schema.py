from pydantic import BaseModel, Field


class TicketRequest(BaseModel):
    employee_name: str
    email: str
    department: str
    issue: str = Field(min_length=5)


class TicketResponse(BaseModel):
    analysis: dict
    response: str | None
    review: dict | None
    decision: str
    status: str