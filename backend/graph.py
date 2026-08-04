from langgraph.graph import StateGraph, END

from .state import DisasterState

from .agents.classify import classify_disaster
from .agents.severity import assess_severity
from .agents.resources import allocate_resources
from .agents.team import assign_team
from .agents.hospital import assign_hospital
from .agents.route import find_safe_route
from .agents.notification import generate_notification
from .agents.coordinator import generate_final_report

workflow = StateGraph(DisasterState)
workflow.add_node("Classification", classify_disaster)
workflow.add_node("Severity", assess_severity)
workflow.add_node("Resources", allocate_resources)
workflow.add_node("Team", assign_team)
workflow.add_node("Hospital", assign_hospital)
workflow.add_node("Route", find_safe_route)
workflow.add_node("Notification", generate_notification)
workflow.add_node("Coordinator", generate_final_report)

workflow.set_entry_point("Classification")

workflow.add_edge("Classification", "Severity")
workflow.add_edge("Severity", "Resources")
workflow.add_edge("Resources", "Team")
workflow.add_edge("Team", "Hospital")
workflow.add_edge("Hospital", "Route")
workflow.add_edge("Route", "Notification")
workflow.add_edge("Notification", "Coordinator")
workflow.add_edge("Coordinator", END)

graph = workflow.compile()