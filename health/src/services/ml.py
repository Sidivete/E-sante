import asyncio
import json
import numpy as np
import pandas as pd
import joblib
from datetime import datetime
from bson import ObjectId
from pathlib import Path

from ..config.database import get_db

BASE_DIR = Path(__file__).parent

_pipeline = None
_model_cls = None
_cls_risk_level = None

def load_models():
    global _pipeline, _model_cls, _cls_risk_level

    if _pipeline is None:
        _pipeline = joblib.load(BASE_DIR / "pipeline.joblib")
        print("✅ Pipeline chargé")

    if _model_cls is None:
        import tensorflow as tf
        _model_cls = tf.keras.models.load_model(BASE_DIR / "model_cls.keras")
        print("✅ Modèle classification chargé")

    if _cls_risk_level is None:
        with open(BASE_DIR / "cls_risk_level.json") as f:
            _cls_risk_level = json.load(f)
        print("✅ Labels chargés")

async def compute_prediction(patient_id: str, health_data_id: str):
    print(f"🔄 Calcul prédiction pour patient {patient_id}...")

    db = get_db()

    try:
        doc = await db.health_data.find_one({"_id": ObjectId(health_data_id)})
        if not doc:
            print(f" Données non trouvées pour {health_data_id}")
            return

        health_data = doc["data"]

        patient = await db.patients.find_one({"_id": ObjectId(patient_id)})
        gender = patient.get("gender", 0) if patient else 0

        # Construire un DataFrame avec TOUTES les colonnes attendues par le pipeline
        # Les colonnes supprimées (Patient_ID, Cancer_Type, Overall_Risk_Score, Risk_Level)
        # doivent être présentes mais seront droppées par le pipeline
        row = {
            "Patient_ID": 0,
            "Cancer_Type": "Unknown",
            "Age": health_data["Age"],
            "Gender": gender,
            "Smoking": health_data["Smoking"],
            "Alcohol_Use": health_data["Alcohol_Use"],
            "Obesity": health_data["Obesity"],
            "Family_History": int(health_data["Family_History"]),
            "Diet_Red_Meat": health_data["Diet_Red_Meat"],
            "Diet_Salted_Processed": health_data["Diet_Salted_Processed"],
            "Fruit_Veg_Intake": health_data["Fruit_Veg_Intake"],
            "Physical_Activity": health_data["Physical_Activity"],
            "Air_Pollution": health_data["Air_Pollution"],
            "Occupational_Hazards": health_data["Occupational_Hazards"],
            "BRCA_Mutation": int(health_data["BRCA_Mutation"]),
            "H_Pylori_Infection": int(health_data["H_Pylori_Infection"]),
            "Calcium_Intake": health_data["Calcium_Intake"],
            "Overall_Risk_Score": 0,
            "BMI": health_data["BMI"],
            "Physical_Activity_Level": health_data["Physical_Activity_Level"],
            "Risk_Level": "Low",  # valeur placeholder, sera droppée
        }

        def run_model():
            load_models()
            X = pd.DataFrame([row])
            X_transformed = _pipeline.transform(X)
            probs = _model_cls.predict(X_transformed)
            class_idx = str(int(np.argmax(probs, axis=1)[0]))
            return _cls_risk_level[class_idx]

        loop = asyncio.get_event_loop()
        prediction = await loop.run_in_executor(None, run_model)

    except Exception as e:
        print(f"❌ Erreur prédiction : {e}")
        prediction = "Unknown"

    await db.health_data.update_one(
        {"_id": ObjectId(health_data_id)},
        {"$set": {
            "prediction": prediction,
            "predictedAt": datetime.utcnow()
        }}
    )

    print(f"Prédiction : {prediction} pour patient {patient_id}")