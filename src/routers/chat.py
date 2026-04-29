from fastapi import APIRouter, Depends, HTTPException

from ..schemas.rag import QueryRequest
from ..services import RAGChainService
from .dependencies import get_rag_service

router = APIRouter(tags=["Chat"])


@router.post("/chat")
def ask(query: QueryRequest, service: RAGChainService = Depends(get_rag_service)):
    try:
        result = service.ask(query.question)
        return {"answer": result.get("answer", "")}
    except Exception as e:
        raise HTTPException(status_code=413, detail=str(e))
