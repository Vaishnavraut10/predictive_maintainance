from fastapi import APIRouter, HTTPException
from db.database import alerts_collection
from bson import ObjectId

router = APIRouter()

def serialize_doc(doc):
    if doc:
        doc["_id"] = str(doc["_id"])
    return doc

@router.get("/alerts")
async def get_alerts():
    try:
        alerts = list(alerts_collection.find().sort("timestamp", -1).limit(50))
        return [serialize_doc(a) for a in alerts]
    except Exception as e:
        print(f"❌ Error fetching alerts: {e}")
        return []

@router.get("/alerts/latest")
async def get_latest_alerts():
    try:
        # Get unacknowledged alerts from last 10 minutes or top 5
        alerts = list(alerts_collection.find({"acknowledged": False}).sort("timestamp", -1).limit(5))
        return [serialize_doc(a) for a in alerts]
    except:
        return []

@router.patch("/alerts/{id}/acknowledge")
async def acknowledge_alert(id: str):
    result = alerts_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": {"acknowledged": True}}
    )
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Alert not found or already acknowledged")
    return {"message": "Alert acknowledged"}
