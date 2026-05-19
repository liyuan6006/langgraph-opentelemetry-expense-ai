from fastapi import FastAPI

from app.models.expense_models import (
    ExpenseRequest
)

from app.graph.expense_graph import (
    graph
)

app = FastAPI()


@app.post("/submit-expense")
async def submit_expense(
    request: ExpenseRequest
):

    result = graph.invoke({

        "employeeId":
            request.employeeId,

        "merchant":
            request.merchant,

        "amount":
            request.amount,

        "description":
            request.description
    })

    return result