from app.telemetry.tracing import tracer


def validate_node(state):

    with tracer.start_as_current_span(
        "validate-expense"
    ):

        amount = state["amount"]

        state["validationPassed"] = (
            amount > 0
        )

        return state