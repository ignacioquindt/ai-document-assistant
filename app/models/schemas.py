from pydantic import BaseModel
from typing import Optional


class QuestionRequest(BaseModel):
    question: str
    document_id: str


class DocumentResponse(BaseModel):
    document_id: str
    filename: str
    summary: str
    char_count: int
    message: str


class AnswerResponse(BaseModel):
    document_id: str
    question: str
    answer: str


class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None
