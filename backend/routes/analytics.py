from fastapi import APIRouter, HTTPException
from db.database import predictions_collection
from datetime import datetime, timedelta

router = APIRouter()

@router.get("/analytics/{machine_id}")
async def get_machine_analytics(machine_id: str):
    try:
        # Aggregation Pipeline
        pipeline = [
            {"$match": {"machine_id": machine_id}},
            {"$group": {
                "_id": "$machine_id",
                "avg_rul": {"$avg": "$predicted_rul"},
                "min_rul": {"$min": "$predicted_rul"},
                "max_rul": {"$max": "$predicted_rul"},
                "total_predictions": {"$sum": 1},
                "status_counts": {"$push": "$status"}
            }}
        ]
        
        results = list(predictions_collection.aggregate(pipeline))
        
        if not results:
            return {"success": False, "error": "No data found for this machine"}
            
        data = results[0]
        
        # Calculate status distribution
        status_counts = {
            "Healthy": data["status_counts"].count("Healthy"),
            "Warning": data["status_counts"].count("Warning"),
            "Critical": data["status_counts"].count("Critical")
        }
        
        # Get historical trends (last 50 predictions)
        trends = list(predictions_collection.find(
            {"machine_id": machine_id}
        ).sort("timestamp", -1).limit(50))
        
        history_data = []
        for t in reversed(trends):
            history_data.append({
                "time": t["timestamp"].strftime("%H:%M:%S"),
                "rul": t["predicted_rul"],
                "status": t["status"]
            })

        return {
            "success": True,
            "data": {
                "avg_rul": round(data["avg_rul"], 2),
                "min_rul": round(data["min_rul"], 2),
                "max_rul": round(data["max_rul"], 2),
                "total_predictions": data["total_predictions"],
                "status_distribution": status_counts,
                "trends": history_data
            }
        }
    except Exception as e:
        return {"success": False, "error": str(e)}
