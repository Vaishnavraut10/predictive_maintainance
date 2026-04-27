from fastapi import APIRouter, HTTPException
from db.database import machines_collection
from datetime import datetime
from bson import ObjectId
from models.machine import MachineCreate
import uuid

router = APIRouter()

def serialize_doc(doc):
    if doc:
        doc["_id"] = str(doc["_id"])
    return doc

def generate_machine_id():
    # Simple ID generation M001, M002...
    try:
        count = machines_collection.count_documents({})
        return f"M{str(count + 1).zfill(3)}"
    except:
        return f"M-{str(uuid.uuid4())[:8]}"

@router.get("/machines")
async def list_machines():
    try:
        machines = list(machines_collection.find().sort("created_at", -1).limit(100))
        return {
            "success": True,
            "data": [serialize_doc(m) for m in machines]
        }
    except Exception as e:
        print(f"Error fetching machines: {e}")
        return {"success": False, "error": str(e), "data": []}

@router.post("/machines")
async def add_machine(machine: MachineCreate):
    try:
        # Check if machine name already exists to prevent duplicates (optional logic)
        existing = machines_collection.find_one({"name": machine.name})
        if existing:
            raise HTTPException(status_code=400, detail="Machine with this name already exists")

        import random
        new_machine = machine.dict()
        new_machine["machine_id"] = generate_machine_id()
        new_machine["created_at"] = datetime.utcnow()
        
        # If coordinates are 0.0, give them randomish locations for demo variety
        if new_machine.get("latitude") == 0.0:
            new_machine["latitude"] = 34.0522 + random.uniform(-10, 10)
        if new_machine.get("longitude") == 0.0:
            new_machine["longitude"] = -118.2437 + random.uniform(-20, 20)
        
        result = machines_collection.insert_one(new_machine)
        new_machine["_id"] = str(result.inserted_id)
        
        return {
            "success": True,
            "message": "Asset added successfully",
            "data": serialize_doc(new_machine)
        }
    except HTTPException as he:
        raise he
    except Exception as e:
        print(f"Error adding machine: {e}")
        return {"success": False, "error": str(e)}

@router.get("/machines/{machine_id}")
async def get_machine(machine_id: str):
    try:
        machine = machines_collection.find_one({"machine_id": machine_id})
        if not machine:
            try:
                machine = machines_collection.find_one({"_id": ObjectId(machine_id)})
            except:
                pass
                
        if not machine:
            return {"success": False, "error": "Machine not found"}
            
        return {
            "success": True, 
            "data": serialize_doc(machine)
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

@router.delete("/machines/{machine_id}")
async def delete_machine(machine_id: str):
    try:
        result = machines_collection.delete_one({"machine_id": machine_id})
        if result.deleted_count == 0:
            # Try by _id
            try:
                result = machines_collection.delete_one({"_id": ObjectId(machine_id)})
            except:
                pass
        
        if result.deleted_count == 0:
            return {"success": False, "error": "Machine not found"}
            
        return {"success": True, "message": "Machine deleted successfully"}
    except Exception as e:
        return {"success": False, "error": str(e)}
