from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class HealthDataCreate(BaseModel):
    Age: int
    BMI: float
    Smoking: int                  # 0-10
    Alcohol_Use: int              # 0-10
    Obesity: int                  # 0-10
    Family_History: bool
    Diet_Red_Meat: int            # 0-10
    Diet_Salted_Processed: int    # 0-10
    Fruit_Veg_Intake: int         # 0-10
    Physical_Activity: int        # 0-10
    Physical_Activity_Level: int  # 0-10
    Air_Pollution: int            # 0-10
    Occupational_Hazards: int     # 0-10
    Calcium_Intake: int           # 0-10
    BRCA_Mutation: bool
    H_Pylori_Infection: bool

class HealthDataResponse(BaseModel):
    id: str
    patientId: str
    data: HealthDataCreate
    prediction: Optional[str] = None   # None | 'Low' | 'Medium' | 'High'
    createdAt: datetime