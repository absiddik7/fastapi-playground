from fastapi import FastAPI
from app.core.config import settings
from app.core.logger import setup_logging
from app.api.v1.api import api_router
from app.database import Base,engine
from app.exceptions import register_exception_handlers
import app.models.user

setup_logging()
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)

register_exception_handlers(app)

app.include_router(api_router)

