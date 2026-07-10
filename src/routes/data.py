from fastapi import APIRouter, FastAPI,Depends,UploadFile,status
from fastapi.responses import JSONResponse
from ..helpers import get_settings,Settings
from ..controllers import DataController
from ..controllers import ProjectController
import os
import aiofiles
from ..models import ResponseSignal
import logging

logger = logging.getLogger('uvicorn.error')

data_settings=get_settings()

data_router=APIRouter(
    prefix="/api/v1/data",
    tags=['api_v1',"data"],
)

@data_router.post("/upload/{project_id}")
async def upload_data(project_id:str,file:UploadFile,app_settings:Settings=Depends(get_settings)):
    data_controller=DataController()
    is_valid,result_signal=data_controller.validate_uploaded_file(file=file)
    if not is_valid:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "signal":result_signal,
            },
        )

    # project_dir_path=ProjectController().get_project_path(project_id=project_id)
    file_path,file_id=data_controller.generate_unique_filepath(org_filename=file.filename,project_id=project_id)
    try:
        async with aiofiles.open(file_path,mode="wb") as f:
            while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE):
                await f.write(chunk)
    except Exception as e:
        logger.error(f'Error while uploadng file : {e}')
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "signal": ResponseSignal.File_Uploaded_Failed.value,
            },
        )
    return JSONResponse(
        content={
            "signal": ResponseSignal.File_Uploaded_Success.value,
            "file_id": file_id,
        },
    )