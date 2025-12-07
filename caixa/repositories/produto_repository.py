from db.database import SessionLocal
from models.produto import Produto


class ProdutoRepository:

    def __init__(self, session_factory=SessionLocal):
        self.session_factory = session_factory

    def buscar_por_id(self, id_produto):
        session = self.session_factory()
        produto = session.get(Produto, id_produto)
        session.close()
        return produto

    def atualizar(self, produto):
        session = self.session_factory()
        session.merge(produto)
        session.commit()
        session.close()
    
    def buscar_todos(self):
       session = self.session_factory()
       produtos = session.query(Produto).all()
       session.close()
       return produtos
