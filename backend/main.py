from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.v1.routes import router as api_router
from backend.config.settings import settings
from backend.database.session import Base, engine
from backend.models import models  # noqa

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name, openapi_url=f"{settings.api_prefix}/openapi.json")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
app.include_router(api_router, prefix=settings.api_prefix)


@app.get('/health')
def health():
    return {'status': 'ok'}
