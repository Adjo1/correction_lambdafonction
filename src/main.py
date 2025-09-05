from typing import Union

from fastapi import FastAPI
from mangum import Mangum

app = FastAPI(title="Incident Managment API", version="1.0.0")


#Données fictives pour les incidents
incidents = []


#Ajouter un nouvel incident avec pour argument description de l'incident qui retourne l'ID avec description

@app.post("/incidents")
def create_incident(description:str):
    incident_id=len(incidents) + 1
    incident={"id":incident_id, "description":description}
    incidents.append(incident)
    return incident

#Lister tous les incidents
@app.get("/incidents")
def get_incidents():
    return incidents

#Récupérer un incident par son ID
@app.get("/incidents/{incident_id}")
def get_incident_by_id(incident_id: int):
    return{"incident_id":incident_id, "description": "This is a sample incident"}


handler = Mangum(app)