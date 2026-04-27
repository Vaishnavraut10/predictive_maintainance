import os
from dotenv import load_dotenv
from pymongo import MongoClient

# Load environment variables
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME", "predictive_db")

# Connection handling
try:
    if not MONGO_URI:
        raise ValueError("MONGO_URI is not set in the environment variables.")

    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    # Check if the server is available
    client.server_info() 
    print(f"MongoDB connection check successful: {DB_NAME}")
except Exception as e:
    print(f"MongoDB Connection Error: {e}")
    # Initialize a dummy client to avoid crashes, but routes should handle null checks
    client = MongoClient(connect=False) 

db = client[DB_NAME]

# Collections
machines_collection = db["machines"]
predictions_collection = db["predictions"]
alerts_collection = db["alerts"]
logs_collection = db["logs"]