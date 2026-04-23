from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from sqlalchemy.orm import relationship
from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from .producto_categoria import ProductoCategoria


class Categoria(SQLModel, table=True):
    __tablename__ = "categoria"

    id: Optional[int] = Field(default=None, primary_key=True)
    parent_id: Optional[int] = Field(default=None, foreign_key="categoria.id")
    nombre: str = Field(max_length=100, unique=True)
    descripcion: Optional[str] = Field(default=None)
    imagen_url: Optional[str] = Field(default=None)

    # Relación 1:N — una categoría puede estar en muchos vínculos ProductoCategoria
    productos_link: list["ProductoCategoria"] = Relationship(
        sa_relationship=relationship(
            "ProductoCategoria",
            back_populates="categoria",
        )
    )
