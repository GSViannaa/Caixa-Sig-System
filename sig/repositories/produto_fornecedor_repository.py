from db.database import SessionLocal
from models.produto_fornecedor import ProdutoFornecedor
from models.fornecedor import Fornecedor


class ProdutoFornecedorRepository:

    def __init__(self, session_factory=SessionLocal):
        self.session_factory = session_factory

    def buscar_fornecedores_do_produto(self, id_produto: int):
        session = self.session_factory()
        try:
            relacoes = (
                session.query(ProdutoFornecedor)
                .filter_by(id_produto=id_produto)
                .all()
            )

            fornecedores = []
            for rel in relacoes:
                fornecedor = session.query(Fornecedor).get(rel.id_fornecedor)
                if fornecedor:
                    fornecedores.append(fornecedor)

            return fornecedores

        finally:
            session.close()
