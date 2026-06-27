from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from utils.database import get_db
from utils.models import ShortURL

router = APIRouter()


@router.get("/{short_code}")
async def process_short_url(
    short_code: str,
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

        return RedirectResponse(url=url.original_url)

    except HTTPException:
        # Re-raise FastAPI exceptions unchanged
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Internal Server Error: {str(e)}"
        )