from ..state import DisasterState


def allocate_resources(state: DisasterState):

    disaster = state["disaster_type"]

    severity = state["severity"]


    resources = []

    reason = ""



    if disaster == "Flood":

        resources = [
            "Rescue Boats",
            "Life Jackets",
            "Medical Kits"
        ]

        reason = (
            "Flood situation requires water rescue "
            "equipment and medical support."
        )



    elif disaster == "Fire":

        resources = [
            "Fire Engines",
            "Fire Extinguishers",
            "Ambulances"
        ]

        reason = (
            "Fire emergency requires suppression "
            "and evacuation resources."
        )



    elif disaster == "Earthquake":

        resources = [
            "Rescue Cranes",
            "Medical Teams",
            "Ambulances"
        ]

        reason = (
            "Collapsed structures require rescue "
            "and medical teams."
        )



    elif disaster == "Cyclone":

        resources = [
            "Relief Trucks",
            "Food Packets",
            "Medical Teams"
        ]

        reason = (
            "Cyclone affected areas require relief "
            "and emergency supplies."
        )



    elif disaster == "Landslide":

        resources = [
            "Excavators",
            "Rescue Teams",
            "Medical Kits"
        ]

        reason = (
            "Landslide response requires debris removal "
            "and rescue support."
        )



    elif disaster == "Chemical Leak":

        resources = [
            "Hazmat Team",
            "Protective Suits",
            "Medical Teams"
        ]

        reason = (
            "Chemical hazards require specialized "
            "protective equipment."
        )



    else:

        resources = [
            "Emergency Response Team"
        ]

        reason = (
            "General emergency support required."
        )



    # Severity based additional allocation

    if severity == "Critical":

        resources.extend([
            "Additional Ambulances",
            "Disaster Management Team",
            "Emergency Shelters"
        ])

        reason += (
            " Critical severity requires additional emergency support."
        )



    elif severity == "High":

        resources.append(
            "Extra Medical Team"
        )

        reason += (
            " High severity requires additional medical assistance."
        )



    # Store results

    state["resources"] = resources

    state["resource_reason"] = reason



    # Agent tracking

    if "agent_status" not in state:

        state["agent_status"] = []


    state["agent_status"].append(
        "Resource Allocation Agent Completed"
    )


    return state