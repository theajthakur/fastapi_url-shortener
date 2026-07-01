from fastapi import APIRouter

from api.endpoints import shorten, redirect, analytics

api_router = APIRouter()

@api_router.get("/")
def greet():
    return {"status": "healthy"}

api_router.include_router(
    shorten.router,
    prefix="/short",
    tags=["URL"]
)

api_router.include_router(
    redirect.router,
)

api_router.include_router(
    analytics.router,
    prefix="/analytics"
)