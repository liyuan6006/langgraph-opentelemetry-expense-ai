from app.telemetry.tracing import tracer


def risk_node(state):

    with tracer.start_as_current_span(
        "risk-score"
    ):

        score = 0

        if state["fraudRisk"] == "HIGH":
            score += 80

        if state["policyResult"] == "MANAGER_APPROVAL":
            score += 20

        state["riskScore"] = score

        return state