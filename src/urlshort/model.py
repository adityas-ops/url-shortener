from src.utils.db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String


class URL(Base):
    __tablename__ = "urls"
    id:Mapped[int] = mapped_column(primary_key=True,index=True)
    original_url:Mapped[str] = mapped_column(String(255),unique=True,nullable=False)
    short_code:Mapped[str] = mapped_column(String(255),unique=True,nullable=False,index=True)
