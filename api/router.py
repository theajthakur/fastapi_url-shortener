from fastapi import APIRouter

from api.endpoints import shorten, redirect

api_router = APIRouter()

api_router.include_router(
    shorten.router,
    prefix="/short",
    tags=["URL"]
)

api_router.include_router(
    redirect.router,
)