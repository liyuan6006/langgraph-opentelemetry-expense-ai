from pydantic import BaseModel


class ExpenseRequest(BaseModel):
    employeeId: str
    merchant: str
    amount: float
    description: str