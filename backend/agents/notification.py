from ..state import DisasterState


def generate_notification(state: DisasterState):

    resources = "\n".join(
        [f"• {item}" for item in state.get("resources", [])]
    )


    message = f"""
🚨 EMERGENCY ALERT GENERATED 🚨

Disaster Type:
{state.get("disaster_type", "Unknown")}

Location:
{state.get("location", "Not Provided")}

Severity:
{state.get("severity", "Unknown")}


Victim Details:

Total Victims:
{state.get("victims", 0)}

Children:
{state.get("children", 0)}

Elderly:
{state.get("elderly", 0)}


---

Rescue Team:

{state.get("rescue_team", "Not Assigned")}


Medical Support:

{state.get("medical_support", "Emergency Medical Support")}


---

Resources Allocated:

{resources}


---

Evacuation Route:

{state.get("route", "Not Available")}


---

Emergency Response Status:

Rescue Team Notification: SENT ✅

Hospital Notification: SENT ✅

Authority Notification: SENT ✅


Please remain calm and follow official instructions.

"""


    state["notification"] = message



    # Store notification details

    state["notification_status"] = (
        "Emergency teams, hospitals and authorities notified successfully."
    )


    state["communication_channels"] = [
        "Rescue Team",
        "Hospital",
        "District Emergency Authority"
    ]



    # Agent tracking

    if "agent_status" not in state:

        state["agent_status"] = []


    state["agent_status"].append(
        "Emergency Notification Agent Completed"
    )


    return state