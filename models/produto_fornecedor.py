from sqlalchemy import Column, Integer, ForeignKey
from models.base import Base

class ProdutoFornecedor(Base):
    __tablename__ = "fornecedor_produtos"

    id_fornecedor = Column(Integer, ForeignKey("fornecedores.id_fornecedor"), primary_key=True)
    id_produto = Column(Integer, ForeignKey("produtos.id_produto"), primary_key=True)

    def __repr__(self):
        return f"<ProdutoFornecedor(produto={self.id_produto}, fornecedor={self.id_fornecedor})>"

