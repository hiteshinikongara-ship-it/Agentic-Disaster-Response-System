from ..state import DisasterState


def assign_team(state: DisasterState):

    disaster = state["disaster_type"]

    severity = state["severity"]


    reason = ""



    # Select rescue team

    if disaster == "Flood":

        team = "NDRF Water Rescue Team"

        reason = (
            "Flood situation requires specialized "
            "water rescue personnel."
        )


    elif disaster == "Fire":

        team = "Fire & Emergency Services"

        reason = (
            "Fire incident requires firefighting "
            "and evacuation specialists."
        )


    elif disaster == "Earthquake":

        team = "Urban Search & Rescue Team"

        reason = (
            "Earthquake response requires "
            "collapsed structure rescue experts."
        )


    elif disaster == "Cyclone":

        team = "Disaster Relief Force"

        reason = (
            "Cyclone affected areas require "
            "relief and rescue operations."
        )


    elif disaster == "Landslide":

        team = "Mountain Rescue Team"

        reason = (
            "Landslide requires terrain-based "
            "rescue operations."
        )


    elif disaster == "Chemical Leak":

        team = "Hazmat Response Team"

        reason = (
            "Chemical incidents require "
            "specialized hazardous material teams."
        )


    else:

        team = "Local Emergency Response Team"

        reason = (
            "General emergency response required."
        )



    # Add additional support based on severity

    if severity == "Critical":

        team += " + National Backup Team"

        priority = "CRITICAL"


    elif severity == "High":

        team += " + District Support Team"

        priority = "HIGH"


    elif severity == "Medium":

        priority = "MEDIUM"


    else:

        priority = "LOW"



    # Store result

    state["rescue_team"] = team

    state["team_reason"] = reason

    state["rescue_priority"] = priority



    # Agent tracking

    if "agent_status" not in state:

        state["agent_status"] = []


    state["agent_status"].append(
        "Rescue Coordination Agent Completed"
    )


    return state