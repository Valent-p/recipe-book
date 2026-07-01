from pydantic import BaseModel
from datetime import datetime
from enum import Enum

class RecipeSortOrder(str, Enum):
    asc = "asc"
    desc = "desc"

class RecipeSortBy(str, Enum):
    created_at = "created_at"
    title = "title"

class RecipeCreate(BaseModel):
    title: str
    description: str
    content: str

class RecipeUpdate(BaseModel):
    title: str
    description: str
    content: str

class RecipeResponse(RecipeCreate):
    id: int
    user_id: int
    created_at: datetime

    class ConfigDict:
        from_attributes = True #  Allows Pydantic to read SQLAlchemy objects
