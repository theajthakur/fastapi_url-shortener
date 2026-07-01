from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy import select
from utils.database import get_db
from utils.models import ShortURL
from typing import Union
from sqlalchemy.orm import Session
from services import redis

router=APIRouter()

@router.get("/{short_code}")
def urlCount(
    short_code: str,
    db: Session = Depends(get_db)
) -> dict[str, Union[str, int]]:
    stmt = select(ShortURL).where(
        ShortURL.short_code == short_code
    )

    data = db.scalar(stmt)

    if data is None:
        raise HTTPException(
            status_code=404,
            detail="Short code not found"
        )

    redis_count = int(redis.get(f"analytics:{short_code}") or 0)

    return {
        "status": "success",
        "clickCount": data.click_count + redis_count
    }
def add_count(short_code: str):
    redis.incr(f"analytics:{short_code}")