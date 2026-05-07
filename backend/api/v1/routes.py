from pathlib import Path
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session
import pandas as pd

from backend.api.v1.schemas import LoginRequest, QueryRequest, QueryResponse, TokenResponse, UserCreate
from backend.auth.deps import get_current_user
from backend.auth.security import create_access_token, hash_password, verify_password
from backend.config.settings import settings
from backend.database.session import get_db
from backend.models.models import QueryHistory, UploadedDataset, UploadedDocument, User
from backend.orchestrator.workflow_manager import WorkflowManager
from backend.rag.chunker import TextChunker
from backend.rag.document_loader import DocumentLoader
from backend.rag.embeddings import embed
from backend.rag.response_generator import RAGResponseGenerator
from backend.rag.retriever import Retriever
from backend.rag.vector_store import FAISSStore
from backend.services.ingestion_service import IngestionService
from backend.sql_engine.executor import SQLExecutor
from backend.sql_engine.parser import NLParser
from backend.sql_engine.query_builder import SQLQueryBuilder
from backend.sql_engine.schema_mapper import SchemaMapper
from backend.sql_engine.validator import SQLValidator

router = APIRouter()

@router.post('/auth/register', response_model=TokenResponse)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == payload.email).first():
        raise HTTPException(status_code=400, detail='Email already exists')
    user = User(name=payload.name, email=payload.email, hashed_password=hash_password(payload.password))
    db.add(user); db.commit()
    return TokenResponse(access_token=create_access_token(payload.email))

@router.post('/auth/login', response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail='Invalid credentials')
    return TokenResponse(access_token=create_access_token(user.email))

@router.post('/upload/structured')
def upload_structured(file: UploadFile = File(...), user=Depends(get_current_user), db: Session = Depends(get_db)):
    file_path = Path(settings.upload_dir) / file.filename
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_bytes(file.file.read())
    df = IngestionService.load_structured(str(file_path))
    table = f"dataset_{user.id}_{len(df)}"
    df.to_sql(table, db.bind, if_exists='replace', index=False)
    ds = UploadedDataset(user_id=user.id, name=file.filename, table_name=table, file_path=str(file_path), schema_json=IngestionService.detect_schema(df))
    db.add(ds); db.commit()
    return {'dataset_id': ds.id, 'table': table, 'schema': ds.schema_json}

@router.post('/upload/document')
def upload_document(file: UploadFile = File(...), user=Depends(get_current_user), db: Session = Depends(get_db)):
    file_path = Path(settings.upload_dir) / file.filename
    file_path.write_bytes(file.file.read())
    text = DocumentLoader().load(str(file_path))
    chunks = TextChunker().split(text)
    vectors = embed(chunks)
    store = FAISSStore(settings.vector_store_dir)
    store.save(vectors, chunks)
    doc = UploadedDocument(user_id=user.id, name=file.filename, file_path=str(file_path), metadata_json={'chunks': len(chunks)})
    db.add(doc); db.commit()
    return {'document_id': doc.id, 'chunks': len(chunks)}

@router.post('/query', response_model=QueryResponse)
def query(payload: QueryRequest, user=Depends(get_current_user), db: Session = Depends(get_db)):
    manager = WorkflowManager()

    def run_sql():
        table = payload.dataset_table
        if not table:
            return []
        parsed = NLParser().parse(payload.question)
        mapped = SchemaMapper().map_entities(parsed, table)
        sql = SQLQueryBuilder().build(mapped)
        SQLValidator().validate(sql)
        return SQLExecutor().execute(db, sql)

    def run_rag():
        retr = Retriever(FAISSStore(settings.vector_store_dir))
        passages = retr.retrieve(payload.question)
        return RAGResponseGenerator().generate(payload.question, passages)

    response = manager.execute(payload.question, run_sql, run_rag)
    db.add(QueryHistory(user_id=user.id, query=payload.question, query_type=response['query_type'], response_json=response))
    db.commit()
    return response
