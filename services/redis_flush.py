from sqlalchemy import update
from sqlalchemy.orm import Session
from services import redis
from utils.models import ShortURL

def flush_analytics(db: Session):
    keys = redis.keys("analytics:*")

    for key in keys:
        count = int(redis.get(key) or 0)

        if count == 0:
            continue

        short_code = key.split(":")[1]

        db.execute(
            update(ShortURL)
            .where(ShortURL.short_code == short_code)
            .values(
                click_count=ShortURL.click_count + count
            )
        )

        redis.delete(key)

    db.commit()