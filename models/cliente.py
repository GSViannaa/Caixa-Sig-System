from sqlalchemy import Column, Integer, String
from models.base import Base

class Cliente(Base):
    __tablename__ = "clientes"

    id_cliente = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)

    def __repr__(self):
        return f"<Cliente(id={self.id_cliente}, nome='{self.nome}')>"

