from fastapi import APIRouter, HTTPException
from db.database import predictions_collection
from bson import ObjectId

router = APIRouter()

def serialize_doc(doc):
    if doc:
        doc["_id"] = str(doc["_id"])
    return doc

@router.get("/predictions/latest")
async def get_latest_predictions(limit: int = 1):
    try:
        # Get latest predictions overall
        preds = list(predictions_collection.find().sort("timestamp", -1).limit(limit))
        return {
            "success": True,
            "data": [serialize_doc(p) for p in preds]
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

@router.get("/predictions/machine/{machine_id}/latest")
async def get_latest_machine_prediction(machine_id: str):
    try:
        pred = predictions_collection.find_one(
            {"machine_id": machine_id}, 
            sort=[("timestamp", -1)]
        )
        if not pred:
            return {"success": False, "error": "No data found for machine"}
        
        return {
            "success": True,
            "data": serialize_doc(pred)
        }
    except Exception as e:
        return {"success": False, "error": str(e)}
