from fastapi import APIRouter, FastAPI
import os
api_router = APIRouter(
    prefix="/api/v1",
    tags=["v1",],
)

@api_router.get("/")
def welcome():
    app_name=os.getenv("APP_NAME")
    version=os.getenv("APP_VERSION")
    return {"message": f"Welcome to {app_name},{version}!"}
