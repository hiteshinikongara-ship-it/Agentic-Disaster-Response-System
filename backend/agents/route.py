from ..state import DisasterState


def find_safe_route(state: DisasterState):

    location = state["location"].strip().lower()

    disaster = state["disaster_type"]

    severity = state["severity"]



    routes = {

        "hyderabad": {

            "Flood":
                "Outer Ring Road → Relief Camp 1",

            "Fire":
                "Road No. 36 → Fire Assembly Point",

            "Earthquake":
                "Open Ground at Gachibowli Stadium",

            "Cyclone":
                "NH-44 → Government Shelter",

            "Landslide":
                "Alternative Route via Shamshabad",

            "Chemical Leak":
                "Evacuate towards Secunderabad"
        },


        "warangal": {

            "Flood":
                "Kazipet Relief Camp",

            "Fire":
                "Hanamkonda Emergency Exit Route",

            "Earthquake":
                "Public Ground near Collector Office",

            "Cyclone":
                "District Shelter Home",

            "Landslide":
                "Bypass Road",

            "Chemical Leak":
                "Industrial Safety Zone"
        }

    }



    # Route selection

    if location in routes and disaster in routes[location]:

        state["route"] = routes[location][disaster]

        route_reason = (
            "Route selected based on disaster type "
            "and affected location."
        )


    else:

        state["route"] = (
            "Follow the nearest official evacuation route."
        )

        route_reason = (
            "No predefined route available. "
            "Use government evacuation guidance."
        )



    # Safety instructions

    if disaster == "Flood":

        safety_instruction = (
            "Avoid waterlogged roads and move "
            "towards higher safe locations."
        )


    elif disaster == "Fire":

        safety_instruction = (
            "Avoid smoke affected areas and "
            "follow emergency exits."
        )


    elif disaster == "Earthquake":

        safety_instruction = (
            "Move away from damaged buildings "
            "and stay in open areas."
        )


    elif disaster == "Chemical Leak":

        safety_instruction = (
            "Avoid exposure and use protective equipment."
        )


    else:

        safety_instruction = (
            "Follow official emergency instructions."
        )



    # Priority

    if severity in ["Critical", "High"]:

        evacuation_priority = "Immediate"


    else:

        evacuation_priority = "Normal"



    # Store outputs

    state["route_reason"] = route_reason

    state["safety_instruction"] = safety_instruction

    state["evacuation_priority"] = evacuation_priority



    # Agent tracking

    if "agent_status" not in state:

        state["agent_status"] = []


    state["agent_status"].append(
        "Evacuation Planning Agent Completed"
    )


    return state