from pydantic import BaseModel
from datetime import datetime

class PatientCreate(BaseModel):
    firstName: str
    lastName: str
    birthDate: str   # Format: 'YYYY-MM-DD'
    gender: int      # 0 = Female, 1 = Male

class PatientResponse(BaseModel):
    id: str
    firstName: str
    lastName: str
    birthDate: str
    gender: int
    doctorId: str
    createdAt: datetime