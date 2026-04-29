from fastapi import APIRouter, Depends

from ..config import settings
from ..schemas import ProcessData
from ..services import IngestionService
from .dependencies import get_store

router = APIRouter(tags=["Process"])


@router.post("/process")
def process(
    process_data: ProcessData,
    vector_store=Depends(get_store),
    ingestion_service: IngestionService = Depends(IngestionService),
):
    chunks = ingestion_service.process_folder(
        settings.UPLOAD_DIR,
        process_data.chunk_size,
        process_data.chunk_overlap,
    )

    vector_store.add_documents(chunks)

    return {
        "status": "indexed",
        "chunks": len(chunks),
    }
