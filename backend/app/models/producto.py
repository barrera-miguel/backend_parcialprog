from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from sqlalchemy.orm import relationship
from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from .producto_categoria import ProductoCategoria
    from .producto_ingrediente import ProductoIngrediente


class Producto(SQLModel, table=True):
    __tablename__ = "producto"

    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str = Field(max_length=150)
    descripcion: Optional[str] = Field(default=None)
    precio_base: float = Field(ge=0)
    stock_cantidad: int = Field(default=0, ge=0)
    disponible: bool = Field(default=True)

    # Relación 1:N hacia la tabla intermedia ProductoCategoria (N:N con Categoria)
    categorias_link: list["ProductoCategoria"] = Relationship(
        sa_relationship=relationship(
            "ProductoCategoria",
            back_populates="producto",
            cascade="all, delete-orphan",
        )
    )

    # Relación 1:N hacia la tabla intermedia ProductoIngrediente (N:N con Ingrediente)
    ingredientes_link: list["ProductoIngrediente"] = Relationship(
        sa_relationship=relationship(
            "ProductoIngrediente",
            back_populates="producto",
            cascade="all, delete-orphan",
        )
    )
