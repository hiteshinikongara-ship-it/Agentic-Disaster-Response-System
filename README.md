# Agentic AI with LangGraph: Agentic Disaster Response System

## Overview

The **Agentic Disaster Response System** is an AI-powered emergency management application that assists in disaster assessment and response planning. The system analyzes disaster information submitted by users, predicts the disaster category and severity, and generates a coordinated response using an Agentic AI workflow built with LangGraph.

The application provides recommendations such as resource allocation, rescue team assignment, hospital suggestions, evacuation routes, emergency notifications, and a final disaster response report.

---

## Features

* Disaster classification
* Severity prediction
* Resource allocation
* Rescue team assignment
* Hospital recommendation
* Safe evacuation route generation
* Emergency notification generation
* Final AI-generated disaster response report
* Interactive web interface
* FastAPI REST API backend
* Agentic AI workflow using LangGraph

---

## Technology Stack

### Frontend

* HTML5
* CSS3
* JavaScript

### Backend

* FastAPI
* Python 3.x

### Agentic AI

* LangGraph

### Machine Learning

* Scikit-learn
* Pandas
* NumPy

### Other Libraries

* Pydantic
* Uvicorn

---

## Project Structure

```
Agentic-Disaster-Response-System/
│
├── backend/
│   ├── agents/
│   ├── app.py
│   ├── graph.py
│   ├── state.py
│   └── ...
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   ├── script.js
│   └── ...
│
├── requirements.txt
└── README.md
```

---

## Workflow

1. User enters disaster information.
2. FastAPI receives the request.
3. Disaster Classification Agent identifies the disaster type.
4. Severity Agent evaluates the disaster severity.
5. Resource Allocation Agent recommends emergency resources.
6. Rescue Team Agent assigns suitable response teams.
7. Hospital Agent suggests the nearest medical facility.
8. Route Agent generates a safe evacuation route.
9. Notification Agent prepares emergency alerts.
10. Coordinator Agent compiles the final disaster response report.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/hiteshinikongara-ship-it/Agentic-Disaster-Response-System.git
```

Navigate to the project directory:

```bash
cd Agentic-Disaster-Response-System
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the FastAPI application:

```bash
uvicorn backend.app:app --reload
```

Open the frontend in your browser and interact with the application.

---

## Future Enhancements

* Real-time weather integration
* Live disaster alerts
* GIS-based mapping
* IoT sensor integration
* Mobile application support
* Multi-language assistance
* AI-powered rescue optimization

---

## Author

**Hiteshini Kongara**

Matrusri Engineering College

Hackathon Project – Agentic AI with LangGraph: Agentic Disaster Response System
