from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from fastapi.responses import RedirectResponse
from sqlalchemy import select
from sqlalchemy.orm import Session
from services import redis
from utils.database import get_db
from utils.models import ShortURL
from .analytics import add_count
from typing import cast

router = APIRouter()

@router.get("/{short_code}")
async def process_short_url(
    short_code: str,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    try:
        target = cast(str | None, redis.get(f"short:{short_code}"))

        if target is None:
            stmt = select(ShortURL).where(
                ShortURL.short_code == short_code
            )

            url = db.scalar(stmt)

            if url is None:
                raise HTTPException(
                    status_code=404,
                    detail="Short URL not found"
                )

            target = url.original_url
            redis.set(f"short:{short_code}", target)
            print("Fetched!")

        background_tasks.add_task(add_count, short_code)

        return RedirectResponse(url=target)

    except HTTPException:
        raise