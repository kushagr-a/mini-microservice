import os
from fastapi import Header, HTTPException
from dotenv import load_dotenv

# load environment variables from .env file
load_dotenv()

API_KEY = os.getenv("API_KEY")

# check if API_KEY is set in the environment variables
if not API_KEY:
    raise ValueError(
        "API_KEY environment variable is not set. Please check your .env file."
    )


# basically this is used to verify the API key provides in the request header.
def verify_api_key(
    x_api_key: str = Header(..., description="API Key for authentication")
):
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401, 
            detail="Invalid API Key"
)
    return x_api_key
    