from app.telemetry.tracing import tracer


def policy_node(state):

    with tracer.start_as_current_span(
        "policy-check"
    ):

        amount = state["amount"]

        if amount > 3000:
            state["policyResult"] = (
                "MANAGER_APPROVAL"
            )
        else:
            state["policyResult"] = (
                "AUTO_APPROVED"
            )

        return state