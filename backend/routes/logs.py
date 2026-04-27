from fastapi import APIRouter
from db.database import logs_collection

router = APIRouter()

def serialize_doc(doc):
    if doc:
        doc["_id"] = str(doc["_id"])
    return doc

@router.get("/logs")
async def get_logs():
    try:
        # Fetch logs sorted by latest first
        logs = list(logs_collection.find().sort("timestamp", -1).limit(100))
        return [serialize_doc(l) for l in logs]
    except Exception as e:
        print(f"❌ Error fetching logs: {e}")
        return []
