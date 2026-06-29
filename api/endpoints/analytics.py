from fastapi import APIRouter, Depends
from sqlalchemy import select, update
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
            "clickCount":data.click_count
        }

def add_count(
        short_code:str,
        db : Session
    ) -> int:
    stmt = (
        update(ShortURL)
        .where(ShortURL.short_code == short_code)
        .values(click_count=ShortURL.click_count + 1) # Atomic increment in DB
    )
    
    # 2. Execute the statement
    result = db.execute(stmt)
    
    # 3. Commit to save changes
    db.commit()
    
    return result.rowcount > 0