import os 
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

client = AsyncIOMotorClient(MONGO_URI)
db = client["euron"]
euron_data = db["euron_coll"]

app = FastAPI() 

class EuronItem(BaseModel):
    name :str 
    phone : str 
    city : str 
    course : str 

@app.post("/euron/insert")
async def euron_data_insert_helper(data:EuronItem):
    result = await euron_data.insert_one(data.dict())
    return{"inserted_id":str(result.inserted_id)}

def euron_heper(doc):
    doc["id"] = str(doc["id"])
    del doc["id"]
    return doc 

@app.get("/euron/getdata")
async def get_euron_data(): 
    items = []
    curosor = euron_data.find({})
    async for document in cursor: 
        items.append(euron_helper(document))
    return items

