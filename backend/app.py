from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .graph import graph

app = FastAPI(
    title="Agentic Disaster Response System"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class DisasterRequest(BaseModel):
    location: str
    description: str
    victims: int
    children: int
    elderly: int


@app.get("/")
def home():
    return {
        "message": "Agentic Disaster Response System is Running!"
    }


@app.post("/predict")
def predict(request: DisasterRequest):

    state = {
        "location": request.location,
        "description": request.description,
        "victims": request.victims,
        "children": request.children,
        "elderly": request.elderly,
    }

    result = graph.invoke(state)

    return result