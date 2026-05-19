from app.telemetry.tracing import tracer


def final_node(state):

    with tracer.start_as_current_span(
        "final-decision"
    ):

        if state["approvalRequired"]:
            state["finalDecision"] = (
                "PENDING_MANAGER_APPROVAL"
            )
        else:
            state["finalDecision"] = (
                "APPROVED"
            )

        return state