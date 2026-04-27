import numpy as np
import os
import joblib
from datetime import datetime
from db.database import predictions_collection, alerts_collection, logs_collection, machines_collection

# Load ML Model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "../../ml/rul_model.pkl")
FEATURES_PATH = os.path.join(BASE_DIR, "../../ml/features.pkl")

try:
    model = joblib.load(MODEL_PATH)
    features = joblib.load(FEATURES_PATH)
except:
    model = None
    features = []

# Memory-based history for degradation logic
# In production, this should be in Redis or DB
machine_history = {}
MAX_HISTORY = 20

def run_prediction(machine_id: str, sensor_data: dict):
    global machine_history

    try:
        # Validate Machine
        machine = machines_collection.find_one({"machine_id": machine_id})
        if not machine:
            return {"success": False, "error": f"Machine {machine_id} not found"}

        # Update History
        if machine_id not in machine_history:
            machine_history[machine_id] = []
        
        history = machine_history[machine_id]
        history.append(sensor_data)
        if len(history) > MAX_HISTORY:
            history.pop(0)

        # Feature Engineering
        input_data = []
        for f in features:
            if f in sensor_data:
                input_data.append(sensor_data[f])
            elif "_mean_10" in f:
                base = f.replace("_mean_10", "")
                values = [h.get(base, 0) for h in history]
                input_data.append(float(np.mean(values)))
            elif "_std_10" in f:
                base = f.replace("_std_10", "")
                values = [h.get(base, 0) for h in history]
                input_data.append(float(np.std(values)))
            elif "_diff" in f:
                base = f.replace("_diff", "")
                if len(history) >= 2:
                    diff = history[-1].get(base, 0) - history[-2].get(base, 0)
                    input_data.append(float(diff))
                else:
                    input_data.append(0.0)
            else:
                input_data.append(0.0)

        # Prediction
        values = np.array(input_data, dtype=np.float32).reshape(1, -1)
        values = np.nan_to_num(values)
        
        base_rul = float(model.predict(values)[0]) if model else 150.0

        # Degradation Logic (Simplified for simulation consistency)
        step = len(history)
        decay = step * 5
        vibration = sum([h.get("Vibration_Level", 0) for h in history]) / len(history)
        damage = vibration * 20
        
        rul = base_rul - decay - damage
        
        # Monotonicity
        if hasattr(run_prediction, f"last_rul_{machine_id}"):
            last_val = getattr(run_prediction, f"last_rul_{machine_id}")
            rul = min(rul, last_val - 0.2)
        
        setattr(run_prediction, f"last_rul_{machine_id}", rul)

        if rul < 5: 
            rul *= 0.95

        # Status
        if rul < 30: status = "Critical"
        elif rul < 90: status = "Warning"
        else: status = "Healthy"

        timestamp = datetime.utcnow()

        # Store Prediction
        prediction_entry = {
            "machine_id": machine_id,
            "machine_name": machine.get("name"),
            "machine_type": machine.get("type"),
            "sensor_data": sensor_data,
            "predicted_rul": round(rul, 2),
            "status": status,
            "timestamp": timestamp
        }
        predictions_collection.insert_one(prediction_entry)

        # Alert Logic
        if rul < 30:
            existing_alert = alerts_collection.find_one({
                "machine_id": machine_id,
                "acknowledged": False
            })
            if not existing_alert:
                alerts_collection.insert_one({
                    "machine_id": machine_id,
                    "message": f"Critical Condition on {machine.get('name')}",
                    "severity": "Critical",
                    "timestamp": timestamp,
                    "acknowledged": False
                })

        return {
            "success": True,
            "data": {
                "RUL": round(rul, 2),
                "status": status,
                "timestamp": timestamp.isoformat(),
                "machine_id": machine_id
            }
        }

    except Exception as e:
        print(f"Error in prediction service: {e}")
        return {"success": False, "error": str(e)}
