from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from utils.Base import Base


class ShortURL(Base):
    __tablename__ = "short_urls"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    short_code: Mapped[str] = mapped_column(String(20), unique=True)
    original_url: Mapped[str] = mapped_column(String(2048))
    click_count: Mapped[int] = mapped_column(default=0)