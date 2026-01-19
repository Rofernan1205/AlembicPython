from .base import  Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

class Categorias(Base):
    __tablename__ = 'categorias'
    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(20), nullable=False)
    productos = relationship("Productos", back_populates="categoria")


