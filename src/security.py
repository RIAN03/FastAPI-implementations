from fastapi import FastAPI, Depends, HTTPException
from src.config import settings 
from fastapi.security import APIKeyHeader

# app = FastAPI()


api_key_header = APIKeyHeader(
    name="X-API-KEY"
)

def verify_api_key(
        api_key: str = Depends(api_key_header)
):

    if api_key != settings.api_key:

        raise HTTPException(
            status_code=401,
            detail="Invalid API Key"
        )

    return api_key

# @app.post("/secure-chat")
# def secure_chat(
#         message:str,
#         api_key: str = Depends(verify_api_key)
# ):

#     return {"answer": "This is a secure chat response", "model": "secure-model", "cached": False}
