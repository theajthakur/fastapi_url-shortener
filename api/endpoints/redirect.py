from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from fastapi.responses import RedirectResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from utils.database import get_db
from utils.models import ShortURL
from .analytics import add_count

router = APIRouter()


@router.get("/{short_code}")
async def process_short_url(
    short_code: str,
    background_tasks:BackgroundTasks,
    db: Session = Depends(get_db)
):
    try:
        stmt = select(ShortURL).where(
            ShortURL.short_code == short_code
        )

        url = db.scalar(stmt)

        if url is None:
            raise HTTPException(
                status_code=404,
                detail="Short URL not found"
            )
        background_tasks.add_task(add_count,short_code,db)
        return RedirectResponse(url=url.original_url)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Internal Server Error: {str(e)}"
        )