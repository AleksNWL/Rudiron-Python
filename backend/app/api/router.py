from fastapi import APIRouter

from app.api import health
from app.api.routes import auth, users, workflows

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(workflows.router)
