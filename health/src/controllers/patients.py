from fastapi import HTTPException, BackgroundTasks
from bson import ObjectId
from datetime import datetime

from ..config.database import get_db
from ..models.patient import PatientCreate
from ..models.health_data import HealthDataCreate
from ..services.ml import compute_prediction

def serialize(doc):
    if doc is None:
        return None
    doc["id"] = str(doc.pop("_id"))
    return doc

# ── Patients ──────────────────────────────────────────────────────

async def create_patient(patient: PatientCreate, doctor_id: str):
    db = get_db()
    doc = {
        **patient.model_dump(),
        "doctorId": doctor_id,
        "createdAt": datetime.utcnow()
    }
    result = await db.patients.insert_one(doc)
    doc["_id"] = result.inserted_id
    return serialize(doc)

async def get_patients(doctor_id: str):
    db = get_db()
    cursor = db.patients.find({"doctorId": doctor_id})
    patients = []
    async for doc in cursor:
        patients.append(serialize(doc))
    return patients

async def get_patient(patient_id: str, doctor_id: str):
    db = get_db()
    doc = await db.patients.find_one({
        "_id": ObjectId(patient_id),
        "doctorId": doctor_id
    })
    if not doc:
        raise HTTPException(status_code=404, detail="Patient non trouvé")
    return serialize(doc)

# ── Health Data ───────────────────────────────────────────────────

async def add_health_data(patient_id: str, health_data: HealthDataCreate, doctor_id: str, background_tasks: BackgroundTasks):
    db = get_db()

    patient = await db.patients.find_one({
        "_id": ObjectId(patient_id),
        "doctorId": doctor_id
    })
    if not patient:
        raise HTTPException(status_code=404, detail="Patient non trouvé")

    doc = {
        "patientId": patient_id,
        "data": health_data.model_dump(),
        "prediction": None,
        "createdAt": datetime.utcnow()
    }
    result = await db.health_data.insert_one(doc)
    health_data_id = str(result.inserted_id)

    background_tasks.add_task(compute_prediction, patient_id, health_data_id)

    return {
        "message": "Données soumises, prédiction en cours de calcul...",
        "healthDataId": health_data_id
    }

async def get_health_data(patient_id: str, doctor_id: str):
    db = get_db()

    patient = await db.patients.find_one({
        "_id": ObjectId(patient_id),
        "doctorId": doctor_id
    })
    if not patient:
        raise HTTPException(status_code=404, detail="Patient non trouvé")

    # Prendre le dernier document (sort par date décroissante)
    doc = await db.health_data.find_one(
        {"patientId": patient_id},
        sort=[("createdAt", -1)]
    )
    if not doc:
        raise HTTPException(status_code=404, detail="Données non disponibles")
    return serialize(doc)

# ── Prédiction ────────────────────────────────────────────────────

async def get_prediction(patient_id: str, doctor_id: str):
    db = get_db()

    patient = await db.patients.find_one({
        "_id": ObjectId(patient_id),
        "doctorId": doctor_id
    })
    if not patient:
        raise HTTPException(status_code=404, detail="Patient non trouvé")

    # Prendre le dernier document
    doc = await db.health_data.find_one(
        {"patientId": patient_id},
        sort=[("createdAt", -1)]
    )
    if not doc:
        raise HTTPException(status_code=404, detail="Données non disponibles")

    if doc.get("prediction") is None:
        return {"prediction": None, "message": "Prédiction en cours de calcul..."}

    return {"prediction": doc["prediction"]}

async def trigger_prediction(patient_id: str, doctor_id: str, background_tasks: BackgroundTasks):
    db = get_db()

    patient = await db.patients.find_one({
        "_id": ObjectId(patient_id),
        "doctorId": doctor_id
    })
    if not patient:
        raise HTTPException(status_code=404, detail="Patient non trouvé")

    # Prendre le dernier document
    doc = await db.health_data.find_one(
        {"patientId": patient_id},
        sort=[("createdAt", -1)]
    )
    if not doc:
        raise HTTPException(status_code=404, detail="Données requises avant une prédiction")

    health_data_id = str(doc["_id"])
    background_tasks.add_task(compute_prediction, patient_id, health_data_id)

    return {"message": "Calcul de prédiction lancé..."}