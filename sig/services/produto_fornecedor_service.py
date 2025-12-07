from sig.repositories.produto_fornecedor_repository import ProdutoFornecedorRepository
from sig.views.produtos_view import (
    informar_info,
    informar_erro,
    exibir_titulo,
    mostrar_tabela_fornecedores,
)
from models.produto import Produto
from db.database import SessionLocal


class ProdutoFornecedorService:

    def __init__(self, session_factory=SessionLocal):
        self.session_factory = session_factory
        self.repository = ProdutoFornecedorRepository(session_factory)

    def fornecedores_de_um_produto(self):
        session = self.session_factory()
        try:
            exibir_titulo("FORNECEDORES DE UM PRODUTO")
            id_input = input("Digite o ID do produto: ").strip()

            if not id_input.isdigit():
                informar_erro("ID inválido.")
                return

            id_produto = int(id_input)
            produto = session.query(Produto).get(id_produto)

            if not produto:
                informar_erro("Produto não encontrado.")
                return

            fornecedores = self.repository.buscar_fornecedores_do_produto(id_produto)

            if not fornecedores:
                informar_info("Este produto não possui fornecedores associados.")
                return

            tabela = [[f.id_fornecedor, f.nome] for f in fornecedores]
            mostrar_tabela_fornecedores(tabela, titulo=f"Fornecedores de {produto.nome}")

        except Exception as e:
            informar_erro(f"Falha ao consultar fornecedores: {e}")
        finally:
            session.close()
