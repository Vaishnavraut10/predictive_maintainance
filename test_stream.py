import requests
import time
import random

url = "http://127.0.0.1:8000/predict"

LPC = 500
HPC = 700
Fuel = 100
Bleed = 200

for i in range(30):

    # gradual degradation (smooth)
    LPC += 2 + random.uniform(-0.5, 0.5)
    HPC += 3 + random.uniform(-0.5, 0.5)
    Fuel += 1 + random.uniform(-0.2, 0.2)
    Bleed += 2 + random.uniform(-0.5, 0.5)

    data = {
        "LPC_Outlet_Temp": LPC,
        "HPC_Outlet_Temp": HPC,
        "LPT_Outlet_Temp": HPC - 20,
        "HPC_Outlet_Pressure": 35 + i * 0.5,
        "Bypass_Pressure": 15 + i * 0.3,
        "Fan_Speed": 1100 + i * 5,
        "Core_Speed": 6000 + i * 20,
        "Fuel_Flow": Fuel,
        "Bypass_Ratio": 5 + i * 0.05,
        "Bleed_Enthalpy": Bleed,
        "Turbine_Pressure_Ratio": 1.5 + i * 0.02,
        "Exhaust_Temp": 500 + i * 3,
        "Vibration_Level": 0.5 + i * 0.05,
        "Efficiency_Index": max(0.5, 1 - i * 0.02)
    }

    res = requests.post(url, json=data)
    result = res.json()

    print(f"Step {i+1} | RUL: {result['RUL']:.2f} | Status: {result['status']}")

    time.sleep(0.5)