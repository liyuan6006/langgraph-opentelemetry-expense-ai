from typing import TypedDict


class ExpenseState(TypedDict):

    employeeId: str
    merchant: str
    amount: float
    description: str

    validationPassed: bool

    fraudRisk: str
    policyResult: str
    riskScore: int

    approvalRequired: bool

    finalDecision: str