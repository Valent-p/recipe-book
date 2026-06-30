from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

from ..db.database import Base
#from .users import User

class Recipe(Base):
    __tablename__ = "recipes"
    
    id             : Mapped[int] = mapped_column(primary_key=True, index=True)
    title          : Mapped[str] = mapped_column(String(100), nullable=False)
    description    : Mapped[str] = mapped_column(String(300), nullable=False)
    content        : Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    
    # Foreign Key Constraint: References the 'id' column of the 'users' table
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'))

    # Relationship
    # Many-to-One: Many posts belong to one author
    author: Mapped["User"] = relationship(back_populates="recipes")
