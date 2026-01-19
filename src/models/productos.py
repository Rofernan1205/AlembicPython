from sqlalchemy.orm import relationship
from sqlalchemy import Integer, Column, String, ForeignKey
from .base import  Base
class Productos(Base):
    __tablename__ = "productos"
    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(20), nullable=False)
    categoria_id = Column(Integer, ForeignKey("categorias.id"))
    categoria = relationship("Categorias", back_populates="productos")
