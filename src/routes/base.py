from fastapi import APIRouter, FastAPI,Depends
from ..helpers import get_settings,Settings
import os
api_router = APIRouter(
    prefix="/api/v1",
    tags=["api_v1","v1"],
)

@api_router.get("/")
async def welcome(app_settings:Settings=Depends(get_settings)):
    app_setting=get_settings()
    app_name=app_setting.APP_NAME
    version=app_setting.APP_VERSION
    return {"message": f"Welcome to {app_name},{version}!"}
