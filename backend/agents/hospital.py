from ..state import DisasterState


def assign_hospital(state: DisasterState):

    location = state["location"].strip().lower()

    severity = state["severity"]


    hospitals = {

        "hyderabad": "Apollo Hospital",

        "warangal": "MGM Hospital",

        "karimnagar": "District Government Hospital",

        "khammam": "Mamata Hospital",

        "nizamabad": "Government General Hospital",

        "adilabad": "RIMS Hospital",

        "mahbubnagar": "SVS Medical College Hospital",

        "nalgonda": "Government Hospital",

        "medak": "Area Hospital Medak",

        "rangareddy": "Government District Hospital"

    }


    hospital = hospitals.get(
        location,
        "Nearest Government Hospital"
    )


    # Medical requirement based on severity

    if severity == "Critical":

        medical_support = (
            "Emergency Trauma Care + ICU Support"
        )

        reason = (
            "Critical disaster severity requires "
            "advanced medical facilities."
        )


    elif severity == "High":

        medical_support = (
            "Emergency Care + Additional Medical Team"
        )

        reason = (
            "High severity requires immediate "
            "medical assistance."
        )


    elif severity == "Medium":

        medical_support = (
            "Basic Emergency Treatment"
        )

        reason = (
            "Medical support required for affected victims."
        )


    else:

        medical_support = (
            "First Aid Support"
        )

        reason = (
            "Low severity requires basic medical assistance."
        )



    # Store output

    state["hospital"] = hospital

    state["medical_support"] = medical_support

    state["hospital_reason"] = reason



    # Agent tracking

    if "agent_status" not in state:

        state["agent_status"] = []


    state["agent_status"].append(
        "Medical Assistance Agent Completed"
    )


    return state