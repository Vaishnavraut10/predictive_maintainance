import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def safe_print(data):
    print(json.dumps(data, indent=2).encode('ascii', 'ignore').decode())

def test_api():
    print("Checking API connection...")
    try:
        resp = requests.get(f"{BASE_URL}/")
        safe_print(resp.json())
    except Exception as e:
        print("Error connecting to API:", e)
        return

    # Add a machine
    print("\nAdding a machine...")
    machine_data = {
        "machine_id": "ENG-CL-42",
        "name": "Turbofan Engine #42",
        "location": "Hangar 7",
        "sensors": ["temp", "pressure", "vibration"]
    }
    resp = requests.post(f"{BASE_URL}/machines", json=machine_data)
    safe_print(resp.json())

    # Get machines
    print("\nListing machines...")
    resp = requests.get(f"{BASE_URL}/machines")
    safe_print(resp.json())

    # Predict with enough data to trigger alert
    print("\nMaking a prediction...")
    # Send 5 predictions to decrease RUL
    for i in range(5):
        sensor_data = {
            "machine_id": "ENG-CL-42",
            "HPC_Outlet_Temp": 1500 + (i * 10),
            "Vibration_Level": 5.0 + i,
            "Fan_Speed": 2300,
            "Core_Speed": 9000
        }
        resp = requests.post(f"{BASE_URL}/predict", json=sensor_data)
        safe_print(resp.json())

    # Check alerts
    print("\nChecking alerts...")
    resp = requests.get(f"{BASE_URL}/alerts")
    safe_print(resp.json())

    # Check logs
    print("\nChecking logs...")
    resp = requests.get(f"{BASE_URL}/logs")
    safe_print(resp.json())

if __name__ == "__main__":
    test_api()

