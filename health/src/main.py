from fastapi import FastAPI
from contextlib import asynccontextmanager
from .config.database import connect_db, close_db
from .routes.patients import router as patients_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_db()   # connexion MongoDB au démarrage
    yield
    await close_db()     # fermeture propre à l'arrêt

app = FastAPI(title="Health Service", version="1.0.0", lifespan=lifespan)

app.include_router(patients_router)

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "health"}
