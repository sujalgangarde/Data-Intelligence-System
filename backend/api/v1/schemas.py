from datetime import datetime
from typing import Any, Optional
from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class QueryRequest(BaseModel):
    question: str
    dataset_table: Optional[str] = None


class QueryResponse(BaseModel):
    query_type: str
    sql_result: Any = None
    document_context: Any = None
    summary: str
    visualization: Any = None
    generated_at: datetime
