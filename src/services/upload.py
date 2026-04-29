import shutil
from pathlib import Path

from fastapi import HTTPException, UploadFile

from ..config import settings


class UploadService:
    """
    Handles file upload operations for the RAG system.

    Responsibilities:
    - Validate uploaded files
    - Store PDFs in the upload directory
    - Optionally reset the upload folder for new projects
    """

    def __init__(self):
        self.upload_dir = Path(settings.UPLOAD_DIR)
        self.upload_dir.mkdir(parents=True, exist_ok=True)

    def save_file(self, file: UploadFile, reset_dir: bool = False) -> str:
        """
        Save uploaded PDF file to disk.

        Args:
            file (UploadFile): Incoming file from API request
            reset_dir (bool): If True, clears previous uploads before saving new file

        Returns:
            str: Saved filename

        Raises:
            HTTPException:
                - 400 if file is not PDF
                - 500 if file saving fails

        NextStep:
            Saved file is passed to the ingestion pipeline:
            UploadService → IngestionService → Chunking → Embedding → Vector DB
        """

        if not file.filename.endswith(".pdf"):
            raise HTTPException(status_code=400, detail="Only PDF files allowed")

        if reset_dir:
            shutil.rmtree(self.upload_dir)
            self.upload_dir.mkdir(parents=True, exist_ok=True)

        file_path = self.upload_dir / file.filename

        try:
            with file_path.open("wb") as buffer:
                shutil.copyfileobj(file.file, buffer)

            return file.filename

        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
