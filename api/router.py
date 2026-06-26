from fastapi import APIRouter

from api.endpoints import shorten

api_router = APIRouter()

api_router.include_router(
    shorten.router,
    prefix="/short",
    tags=["URL"]
)