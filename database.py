import os
from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27018")

client = AsyncIOMotorClient(MONGO_URL)
db = client.curso_db