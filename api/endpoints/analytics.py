from fastapi import APIRouter, Depends
from sqlalchemy import select
from utils.database import get_db
from utils.models import ShortURL
from typing import Union
from sqlalchemy.orm import Session
router=APIRouter()

@router.get("/{short_code}")
def urlCount(
        short_code:str,
        db : Session = Depends(get_db)
    ) -> dict[str, Union[str, int]]:
        stmt = select(ShortURL).where(
            ShortURL.short_code == short_code
        )
        data=db.scalar(stmt)
        if data is None:
            # Handle the missing case (e.g., raise an HTTPException)
            from fastapi import HTTPException
            raise HTTPException(status_code=404, detail="Short code not found")
        return {
            "status":"success",
            "clickCount":data.clickCount
        }