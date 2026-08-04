from agents.classify import classify_disaster

state = {
    "description": "Heavy rain caused flood water to enter houses.",
    "disaster_type": "",
    "location": "Hyderabad",
    "victims": 5,
    "children": 2,
    "elderly": 1,
    "severity": "",
    "resources": [],
    "rescue_team": "",
    "hospital": "",
    "route": "",
    "notification": ""
}

result = classify_disaster(state)

print(result["disaster_type"])