from typing import TypedDict, List


class DisasterState(TypedDict):

    # =====================
    # User Input
    # =====================

    location: str
    description: str
    victims: int
    children: int
    elderly: int


    # =====================
    # Classification Agent
    # =====================

    disaster_type: str
    classification_reason: str


    # =====================
    # Severity Agent
    # =====================

    severity: str
    severity_reason: str
    risk_score: int


    # =====================
    # Resource Agent
    # =====================

    resources: List[str]
    resource_reason: str


    # =====================
    # Rescue Team Agent
    # =====================

    rescue_team: str
    team_reason: str
    rescue_priority: str


    # =====================
    # Medical Agent
    # =====================

    hospital: str
    hospital_reason: str
    medical_support: str


    # =====================
    # Route Agent
    # =====================

    route: str
    route_reason: str
    safety_instruction: str
    evacuation_priority: str


    # =====================
    # Notification Agent
    # =====================

    notification: str
    notification_status: str
    communication_channels: List[str]


    # =====================
    # Agent Monitoring
    # =====================

    agent_status: List[str]


    # =====================
    # Final Coordinator Output
    # =====================

    final_report: str