from fastapi import FastAPI
from app.core.config import settings
from app.api.v1.api import api_router
from app.database import Base,engine
import app.models.user

Base.metadata.create_all(bind=engine)


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)

app.include_router(api_router)
