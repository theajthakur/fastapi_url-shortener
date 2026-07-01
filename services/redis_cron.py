from apscheduler.schedulers.background import BackgroundScheduler
from utils.database import SessionLocal
from .Logger import Logger
from .redis_flush import flush_analytics

scheduler = BackgroundScheduler()


def flush_job():
    db = SessionLocal()
    try:
        flush_analytics(db)
        Logger.info("Analytics flushed to DB.")
    except Exception:
        Logger.exception("Failed to flush analytics.")
    finally:
        db.close()


def start_scheduler():
    if not scheduler.running:
        scheduler.add_job(
            flush_job,
            "interval",
            minutes=5,
            id="redis_flush",
            replace_existing=True,
        )
        scheduler.start()
        Logger.info("Redis analytics scheduler started.")