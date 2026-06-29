from fastapi import APIRouter, Depends
from pydantic import BaseModel
from utils.models import ShortURL
from utils.url_id import Generate_id
from utils.database import get_db
from sqlalchemy.orm import Session
from utils.utility import url_validator
from utils.config import getEnv

class URLRequest(BaseModel):
    url: str

router = APIRouter()

@router.post("/")
async def shorten_url(data:URLRequest, db:Session=Depends(get_db)):
    short_code=Generate_id()
    if not url_validator(data.url):
        return {"message":"Invalid url"}
    url=ShortURL(
        short_code=short_code,
        original_url=data.url
    )
    db.add(url)
    db.commit()
    db.refresh(url)
    return {
        "message": "Short URL created",
        "short_code": f"{getEnv("SHORT_DOMAIN","https://bit.ly/")}/{short_code}",
        "original_url": data.url,
    }
@router.get("/")
async def test_api_url():
    return {"message":"Works!"}