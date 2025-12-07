from sqlalchemy import Column, Integer, Float, ForeignKey
from models.base import Base

class Item(Base):
    __tablename__ = "itens"

    id_item = Column(Integer, primary_key=True, autoincrement=True)
    quantidade = Column(Integer, nullable=False)
    preco = Column(Float, nullable=False) 

    id_compra = Column(Integer, ForeignKey("compras.id_compra"), nullable=False)
    id_produto = Column(Integer, ForeignKey("produtos.id_produto"), nullable=False)

    def __repr__(self):
        return f"<Item(id={self.id_item}, produto={self.id_produto}, qtd={self.quantidade}, preco={self.preco})>"

