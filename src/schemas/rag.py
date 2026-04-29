from pydantic import BaseModel


class QueryRequest(BaseModel):
    question: str


class ProcessData(BaseModel):
    chunk_size: int = 200
    chunk_overlap: int = 50
