from fastapi import APIRouter, Header, BackgroundTasks
from ..models.patient import PatientCreate
from ..models.health_data import HealthDataCreate
from ..controllers import patients as ctrl

router = APIRouter()

# ── Patients ──────────────────────────────────────────────────────
@router.post("/patients", status_code=201)
async def create_patient(
    patient: PatientCreate,
    x_user_id: str = Header(...),
    x_user_email: str = Header(...)
):
    return await ctrl.create_patient(patient, x_user_id)

@router.get("/patients")
async def get_patients(
    x_user_id: str = Header(...),
    x_user_email: str = Header(...)
):
    return await ctrl.get_patients(x_user_id)

@router.get("/patients/{patient_id}")
async def get_patient(
    patient_id: str,
    x_user_id: str = Header(...),
    x_user_email: str = Header(...)
):
    return await ctrl.get_patient(patient_id, x_user_id)

# ── Health Data ───────────────────────────────────────────────────
@router.post("/patients/{patient_id}/data", status_code=201)
async def add_health_data(
    patient_id: str,
    health_data: HealthDataCreate,
    background_tasks: BackgroundTasks,
    x_user_id: str = Header(...),
    x_user_email: str = Header(...)
):
    return await ctrl.add_health_data(patient_id, health_data, x_user_id, background_tasks)

@router.get("/patients/{patient_id}/data")
async def get_health_data(
    patient_id: str,
    x_user_id: str = Header(...),
    x_user_email: str = Header(...)
):
    return await ctrl.get_health_data(patient_id, x_user_id)

# ── Prédiction ────────────────────────────────────────────────────
@router.get("/patients/{patient_id}/prediction")
async def get_prediction(
    patient_id: str,
    x_user_id: str = Header(...),
    x_user_email: str = Header(...)
):
    return await ctrl.get_prediction(patient_id, x_user_id)

@router.post("/patients/{patient_id}/prediction", status_code=202)
async def trigger_prediction(
    patient_id: str,
    background_tasks: BackgroundTasks,
    x_user_id: str = Header(...),
    x_user_email: str = Header(...)
):
    return await ctrl.trigger_prediction(patient_id, x_user_id, background_tasks)
