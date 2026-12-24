import os
from fastapi import HTTPException
from pymongo import MongoClient
from dotenv import load_dotenv
from pymongo.collection import Collection

# Load environment variables from .env file
load_dotenv()

# Get the MongoDB connection URL from environment variables
db_url = os.getenv("DB_URL")

if not db_url:
    raise ValueError(
        "DB_URL environment variable is not set. Please check your .env file."
    )

try:
    # Create a mongo client and connect to the database
    client = MongoClient(db_url)
    
    # Dynamically gets 'products-fastapi' from the DB_URL, or falls back to the explicit name
    database = client.get_default_database(default="products-fastapi")
    products_collection = database["products"]

    # Check the connection by pinging the server
    client.admin.command("ping")
    
    # Prints only the database name ("products-fastapi")
    print(f"Successfully connected to database: {database.name}")

except Exception as e:
    print(f"Error connecting to MongoDB: {e}")
    raise HTTPException(
        status_code=500, detail="Database connection error"
    )

# 👇 Yeh dependency function add karein
def get_products_collection() -> Collection:
    if products_collection is None:
        raise HTTPException(status_code=500, detail="Database not initialized")
    return products_collection