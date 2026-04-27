import asyncio
import random
from services.prediction_service import run_prediction
from db.database import machines_collection
import time

async def start_simulation():
    print("🚀 Starting Sensor Data Simulation...")
    while True:
        try:
            # Get all active machines
            machines = list(machines_collection.find())
            
            if not machines:
                # print("No machines found for simulation. Waiting...")
                await asyncio.sleep(10)
                continue

            for machine in machines:
                machine_id = machine.get("machine_id")
                
                # Generate Random Sensor Data
                # Ranges from requirement: temp (50-120), vib (0-10), press (20-100)
                sensor_data = {
                    "machine_id": machine_id,
                    "Temperature": round(random.uniform(60, 110), 2),
                    "Vibration_Level": round(random.uniform(1, 8), 2),
                    "Pressure": round(random.uniform(30, 90), 2),
                    "Operating_Hours": round(random.uniform(100, 5000), 1),
                    "Sensor_1": round(random.uniform(0, 1), 4),
                    "Efficiency_Index": round(random.uniform(85, 99), 1)
                }

                # Run prediction internally
                run_prediction(machine_id, sensor_data)
                # print(f"Simulated data for {machine_id}")

            # Wait 3-5 seconds as requested
            await asyncio.sleep(random.randint(3, 5))
            
        except Exception as e:
            print(f"Simulation Error: {e}")
            await asyncio.sleep(10)
