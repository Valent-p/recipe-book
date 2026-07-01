from typing import List

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc, asc

from ....schema.recipes import (
    RecipeResponse,
    RecipeCreate,
    RecipeSortBy,
    RecipeSortOrder,
    RecipeUpdate
)

from ....models.recipes import Recipe
from ....models.users import User

from ....db.database import get_db
from .users import get_current_user

router = APIRouter()

@router.delete("/{recipe_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_recipe(
    recipe_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    result = await db.execute(
        select(Recipe).where(Recipe.id == recipe_id)
    )

    recipe = result.scalar_one_or_none()

    if recipe is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )

    if recipe.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this item"
        )

    await db.delete(recipe)
    await db.commit()
    return None

@router.post("/", response_model=RecipeResponse)
async def create_recipe(
    recipe: RecipeCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):

    new_recipe = Recipe(
        title=recipe.title,
        description=recipe.description,
        content=recipe.content,
        user_id=current_user.id,
    )

    db.add(new_recipe)
    await db.commit()
    await db.refresh(new_recipe)

    return new_recipe


@router.patch("/{recipe_id}")
async def update_item(
    recipe_id: int,
    recipe_data: RecipeUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    # Fetch existing item
    result = await db.execute(select(Recipe).where(Recipe.id == recipe_id))
    db_recipe = result.scalar_one_or_none()
    
    if db_recipe is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )

    if db_recipe.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this item"
        )
    
    # Update attributes dynamically based on the request payload
    update_data = recipe_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_recipe, key, value)

    # Commit changes
    await db.commit()
    await db.refresh(db_recipe)
    return db_recipe


@router.get("/", response_model=List[RecipeResponse])
async def get_recipes(
    user_id: int | None = Query(
        default=None,
        description="Filter recipes by user id"
    ),

    sort_order: RecipeSortOrder = Query(
        RecipeSortOrder.desc,
        description="Sort direction: asc or desc"
    ),

    sort_by: RecipeSortBy = Query(
        RecipeSortBy.created_at,
        description="Sort by field"
    ),

    count: int = Query(
        default=10,
        ge=1,
        le=100,
        description="Number of recipes to return"
    ),

    db: AsyncSession = Depends(get_db)
):

    sort_column = getattr(Recipe, sort_by.value)

    query = select(Recipe)

    if user_id is not None:
        query = query.where(
            Recipe.user_id == user_id
        )

    query = (
        query
        .order_by(
            desc(sort_column)
            if sort_order == RecipeSortOrder.desc
            else asc(sort_column)
        )
        .limit(count)
    )

    result = await db.execute(query)

    recipes = result.scalars().all()

    if not recipes:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No recipes found",
        )

    return recipes

@router.get("/single/{recipe_id}", response_model=RecipeResponse)
async def get_single_recipe(
    recipe_id: int,
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Recipe)
        .where(Recipe.id == recipe_id)
    )
    
    db_recipe = result.scalar_one_or_none()
    
    if db_recipe is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )

    return db_recipe
