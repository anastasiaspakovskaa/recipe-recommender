from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from ..database import get_db
from ..models.user import User
from ..models.ingredient import Ingredient
from ..models.user_ingredient import UserIngredient
from ..schemas.user import (
    UserCreate,
    UserResponse,
)
from ..schemas.user_ingredient import (
    UserIngredientCreate,
    UserIngredientResponse,
)


router = APIRouter(
    prefix="/users",
    tags=["users"],
)


@router.post(
    "/{user_id}/ingredients",
    response_model=UserIngredientResponse,
    status_code=status.HTTP_201_CREATED,
)
def add_ingredient_to_user(
    user_id: int,
    data: UserIngredientCreate,
    db: Session = Depends(get_db),
):
    user = db.get(User, user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    ingredient = db.get(Ingredient, data.ingredient_id)

    if ingredient is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ingredient not found",
        )

    existing_association = db.scalar(
    select(UserIngredient).where(
        UserIngredient.user_id == user_id,
        UserIngredient.ingredient_id == data.ingredient_id,
        )
    )

    if existing_association:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Ingredient already exists for this user",
        )

    user_ingredient = UserIngredient(
        user_id=user_id,
        ingredient_id=data.ingredient_id,
        quantity=data.quantity,
        unit=data.unit,
    )

    db.add(user_ingredient)
    try:
        db.commit()
        db.refresh(user_ingredient)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Ingredient already exists for this user",
        )

    return user_ingredient


@router.get(
    "/{user_id}/ingredients",
    response_model=list[UserIngredientResponse],
)
def get_user_ingredients(
    user_id: int,
    db: Session = Depends(get_db),
):
    user = db.get(User, user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return db.scalars(
        select(UserIngredient)
        .where(UserIngredient.user_id == user_id)
        .order_by(UserIngredient.id)
    ).all()


@router.delete(
    "/{ingredient_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_user_ingredient(
    user_id: int,
    ingredient_id: int,
    db: Session = Depends(get_db),
):
    user = db.get(User, user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    user_ingredient = db.scalar(
        select(UserIngredient).where(
            UserIngredient.user_id == user_id,
            UserIngredient.ingredient_id == ingredient_id,
        )
    )

    if user_ingredient is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ingredient not found in user's inventory",
        )

    db.delete(user_ingredient)
    db.commit()

    return None