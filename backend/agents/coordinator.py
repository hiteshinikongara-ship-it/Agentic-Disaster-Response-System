from ..state import DisasterState
def generate_final_report(state):

    report = f"""
🚨 DISASTER RESPONSE REPORT

Disaster Type:
{state.get('disaster_type', 'Unknown')}

Location:
{state.get('location', 'Not Provided')}

Severity:
{state.get('severity', 'Unknown')}

Reason:
{state.get('severity_reason', 'Analysis completed')}


👥 Victim Details

Total Victims:
{state.get('victims', 0)}

Children:
{state.get('children', 0)}

Elderly:
{state.get('elderly', 0)}


🚑 Rescue Team Assigned

{state.get('rescue_team', 'Not Assigned')}


🏥 Recommended Hospital

{state.get('hospital', 'Not Assigned')}


📦 Resources Allocated

"""

    for item in state.get("resources", []):
        report += f"• {item}\n"


    report += f"""

🛣 Safe Evacuation Route

{state.get('route', 'Not Available')}


📢 Notification Status

{state.get('notification', 'Pending')}


AI Agent Workflow Completed Successfully.
"""


    state["final_report"] = report


    if "agent_status" not in state:
        state["agent_status"] = []


    state["agent_status"].append(
        "Coordinator Agent Completed"
    )


    return state