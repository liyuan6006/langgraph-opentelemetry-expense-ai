from app.telemetry.tracing import tracer


def fraud_node(state):

    with tracer.start_as_current_span(
        "fraud-check"
    ):

        amount = state["amount"]

        if amount > 5000:
            state["fraudRisk"] = "HIGH"
        else:
            state["fraudRisk"] = "LOW"

        return state