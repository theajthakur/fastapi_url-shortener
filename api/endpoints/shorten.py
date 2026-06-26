from fastapi import APIRouter
from pydantic import BaseModel

class URLRequest(BaseModel):
    url: str

router = APIRouter()

@router.post("/")
async def shorten_url(data:URLRequest):
    url:str=data.url
    return {"message": f"Short URL created {url}"}

@router.get("/")
async def test_api_url():
    return {"message":"Works!"}