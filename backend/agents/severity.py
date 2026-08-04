from ..state import DisasterState


def assess_severity(state: DisasterState):

    score = 0

    reasons = []



    # Victim count analysis

    victims = state["victims"]


    if victims >= 20:

        score += 5
        reasons.append("Large number of victims")


    elif victims >= 10:

        score += 4
        reasons.append("High victim count")


    elif victims >= 5:

        score += 3
        reasons.append("Multiple victims reported")


    elif victims >= 1:

        score += 2
        reasons.append("Victims require assistance")



    # Children analysis

    if state["children"] >= 5:

        score += 2
        reasons.append("Many children affected")


    elif state["children"] > 0:

        score += 1
        reasons.append("Children require priority care")



    # Elderly analysis

    if state["elderly"] >= 5:

        score += 2
        reasons.append("Many elderly people affected")


    elif state["elderly"] > 0:

        score += 1
        reasons.append("Elderly people require priority care")



    # Disaster risk

    disaster = state["disaster_type"]



    if disaster in ["Earthquake", "Chemical Leak"]:

        score += 3

        reasons.append(
            "High-risk disaster category"
        )


    elif disaster in ["Flood", "Fire", "Cyclone"]:

        score += 2

        reasons.append(
            "Potentially dangerous disaster category"
        )


    elif disaster == "Landslide":

        score += 1

        reasons.append(
            "Environmental hazard detected"
        )



    # Severity decision

    if score >= 9:

        state["severity"] = "Critical"


    elif score >= 6:

        state["severity"] = "High"


    elif score >= 3:

        state["severity"] = "Medium"


    else:

        state["severity"] = "Low"



    # Store explanation

    state["severity_reason"] = (
        " | ".join(reasons)
    )


    # Store risk score for frontend

    state["risk_score"] = score



    # Agent tracking

    if "agent_status" not in state:

        state["agent_status"] = []


    state["agent_status"].append(
        "Severity Assessment Agent Completed"
    )


    return state