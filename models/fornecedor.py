from sqlalchemy import Column, Integer, String
from models.base import Base

class Fornecedor(Base):
    __tablename__ = "fornecedores"

    id_fornecedor = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)

    def __repr__(self):
        return f"<Fornecedor(id={self.id_fornecedor}, nome='{self.nome}')>"

