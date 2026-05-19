from app.telemetry.tracing import tracer


def approval_node(state):

    with tracer.start_as_current_span(
        "approval-decision"
    ):

        state["approvalRequired"] = (
            state["riskScore"] >= 50
        )

        return state