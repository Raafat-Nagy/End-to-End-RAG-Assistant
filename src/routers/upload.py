from fastapi import APIRouter, Depends, File, Form, UploadFile

from ..services import UploadService
from .dependencies import get_upload_service

router = APIRouter(tags=["Upload"])


@router.post("/upload")
async def upload_file(
    reset_dir: bool = Form(False),
    file: UploadFile = File(...),
    service: UploadService = Depends(get_upload_service),
):
    filename = service.save_file(file, reset_dir)

    return {
        "message": "File uploaded successfully",
        "filename": filename,
    }
