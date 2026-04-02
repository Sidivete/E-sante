from motor.motor_asyncio import AsyncIOMotorClient
from pymongo.server_api import ServerApi
import os

MONGO_URL = os.getenv("MONGO_URL", "mongodb://health-db:27017")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "health_db")

# client = la connexion à MongoDB
client: AsyncIOMotorClient = None

async def connect_db():
    global client
    try:
        client = AsyncIOMotorClient(MONGO_URL, server_api=ServerApi('1'))
        await client.admin.command('ping')
        print("Connexion MongoDB établie")
    except Exception as e:
        print(f"Erreur connexion MongoDB : {e}")
        raise e

async def close_db():
    global client
    if client:
        client.close()

def get_db():
    return client[MONGO_DB_NAME]
