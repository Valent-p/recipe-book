from fastapi import APIRouter

from .endpoints.users import router as users_router
from .endpoints.recipes import router as recipes_router

router = APIRouter()

router.include_router(users_router, prefix="/api/v1/users", tags=["User Management"])
router.include_router(recipes_router, prefix="/api/v1/recipes", tags=["Recipe Management"])
