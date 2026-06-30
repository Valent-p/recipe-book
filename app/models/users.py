from typing import List
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from datetime import datetime

from ..db.database import Base

class User(Base):
    __tablename__ = "users"
    
    id            : Mapped[int]  = mapped_column(primary_key=True, index=True)
    username       : Mapped[str] = mapped_column(String(32), unique=True, nullable=False)
    email          : Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    fullname       : Mapped[str] = mapped_column(String(255), nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(72), nullable=False)
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    
    # Relationship
    # One-to-Many: One user can have many recipes
    # Establishes the relationship and links to the child table
    recipes: Mapped[List["Recipe"]] = relationship(back_populates="author")

