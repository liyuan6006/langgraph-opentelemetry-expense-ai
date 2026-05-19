from langgraph.graph import StateGraph
from app.graph.state import ExpenseState

from app.graph.nodes.validate_node import (
    validate_node
)

from app.graph.nodes.fraud_node import (
    fraud_node
)

from app.graph.nodes.policy_node import (
    policy_node
)

from app.graph.nodes.risk_node import (
    risk_node
)

from app.graph.nodes.approval_node import (
    approval_node
)

from app.graph.nodes.final_node import (
    final_node
)

builder = StateGraph(
    ExpenseState
)

builder.add_node(
    "validate",
    validate_node
)

builder.add_node(
    "fraud",
    fraud_node
)

builder.add_node(
    "policy",
    policy_node
)

builder.add_node(
    "risk",
    risk_node
)

builder.add_node(
    "approval",
    approval_node
)

builder.add_node(
    "final",
    final_node
)

builder.set_entry_point(
    "validate"
)

builder.add_edge(
    "validate",
    "fraud"
)

builder.add_edge(
    "fraud",
    "policy"
)

builder.add_edge(
    "policy",
    "risk"
)

builder.add_edge(
    "risk",
    "approval"
)

builder.add_edge(
    "approval",
    "final"
)

graph = builder.compile()