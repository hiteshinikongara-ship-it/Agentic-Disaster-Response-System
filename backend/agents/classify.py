from ..state import DisasterState


def classify_disaster(state: DisasterState):

    description = state["description"].lower()


    flood_keywords = [
        "flood",
        "water",
        "heavy rain",
        "rain",
        "river",
        "overflow",
        "dam"
    ]

    fire_keywords = [
        "fire",
        "smoke",
        "burn",
        "explosion",
        "flames"
    ]

    earthquake_keywords = [
        "earthquake",
        "quake",
        "building collapsed",
        "tremor"
    ]

    cyclone_keywords = [
        "cyclone",
        "storm",
        "hurricane",
        "strong winds"
    ]

    landslide_keywords = [
        "landslide",
        "mudslide",
        "hill collapse",
        "rocks"
    ]

    chemical_keywords = [
        "chemical",
        "gas leak",
        "toxic",
        "factory leak"
    ]


    # Disaster Classification

    if any(word in description for word in flood_keywords):

        state["disaster_type"] = "Flood"
        reason = "Water related conditions detected"


    elif any(word in description for word in fire_keywords):

        state["disaster_type"] = "Fire"
        reason = "Fire related keywords detected"


    elif any(word in description for word in earthquake_keywords):

        state["disaster_type"] = "Earthquake"
        reason = "Earthquake related conditions detected"


    elif any(word in description for word in cyclone_keywords):

        state["disaster_type"] = "Cyclone"
        reason = "Storm related conditions detected"


    elif any(word in description for word in landslide_keywords):

        state["disaster_type"] = "Landslide"
        reason = "Land movement related conditions detected"


    elif any(word in description for word in chemical_keywords):

        state["disaster_type"] = "Chemical Leak"
        reason = "Chemical hazard detected"


    else:

        state["disaster_type"] = "Unknown"
        reason = "No matching disaster pattern found"



    # Agent Tracking

    if "agent_status" not in state:
        state["agent_status"] = []


    state["agent_status"].append(
        "Classification Agent Completed"
    )


    # Store explanation

    state["classification_reason"] = reason


    return state