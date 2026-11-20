from sqlalchemy import Float, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database import Base


class UserIngredient(Base):
    __tablename__ = "user_ingredients"

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "ingredient_id",
            name="uq_user_ingredient",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    ingredient_id: Mapped[int] = mapped_column(
        ForeignKey("ingredients.id"),
        nullable=False
    )

    quantity: Mapped[float | None] = mapped_column(
        Float, 
        nullable=True
    )

    unit: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True
    )

    user: Mapped["User"] = relationship(
        back_populates="user_ingredients"
    )

    ingredient: Mapped["Ingredient"] = relationship(
        back_populates="user_ingredients"
    )