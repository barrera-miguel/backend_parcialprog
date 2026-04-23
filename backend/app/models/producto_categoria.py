from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from sqlalchemy.orm import relationship
from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from .producto import Producto
    from .categoria import Categoria


# Tabla intermedia que resuelve la relación N:N entre Producto y Categoria
class ProductoCategoria(SQLModel, table=True):
    __tablename__ = "producto_categoria"

    producto_id: int = Field(foreign_key="producto.id", primary_key=True)
    categoria_id: int = Field(foreign_key="categoria.id", primary_key=True)

    producto: Optional["Producto"] = Relationship(
        sa_relationship=relationship(
            "Producto",
            back_populates="categorias_link",
        )
    )
    categoria: Optional["Categoria"] = Relationship(
        sa_relationship=relationship(
            "Categoria",
            back_populates="productos_link",
        )
    )
