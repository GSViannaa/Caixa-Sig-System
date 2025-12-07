from sqlalchemy import Column, Integer, String, Float
from models.base import Base

class Produto(Base):
    __tablename__ = "produtos"

    id_produto = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    quantidade = Column(Integer, nullable=False)
    preco = Column(Float, nullable=False)

    def __repr__(self):
        return f"<Produto(id={self.id_produto}, nome='{self.nome}', qtd={self.quantidade}, preco={self.preco})>"

