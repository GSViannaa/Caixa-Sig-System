from db.database import SessionLocal
from sig.repositories.item_repository import ItemRepository
from sig.repositories.produto_repository import ProdutoRepository

from sig.views.produtos_view import *


class ProdutoConsultasService:

    def __init__(self, session_factory=SessionLocal):
        self.session_factory = session_factory

 
    def produtos_mais_vendidos(self):
        session = self.session_factory()
        repo_item = ItemRepository(session)

        try:
            exibir_titulo("PRODUTOS MAIS VENDIDOS")

            resultados = repo_item.produtos_mais_vendidos()
            if not resultados:
                informar_info("Nenhum produto vendido ainda.")
                return

            tabela = [[id_prod, nome, qtd] for id_prod, nome, qtd in resultados]
            mostrar_tabela_produtos(tabela)

        except Exception as e:
            informar_erro(f"Erro: {e}")
        finally:
            session.close()


    def produtos_menos_vendidos(self):
        session = self.session_factory()
        repo_item = ItemRepository(session)

        try:
            exibir_titulo("PRODUTOS MENOS VENDIDOS")

            resultados = repo_item.produtos_menos_vendidos()
            if not resultados:
                informar_info("Nenhum produto vendido ainda.")
                return

            tabela = [[id_prod, nome, qtd] for id_prod, nome, qtd in resultados]
            mostrar_tabela_produtos(tabela)

        except Exception as e:
            informar_erro(f"Erro: {e}")
        finally:
            session.close()


    def produtos_com_pouco_estoque(self, limite):
        session = self.session_factory()
        repo_prod = ProdutoRepository(session)

        try:
            exibir_titulo("PRODUTOS COM ESTOQUE BAIXO")

            produtos = repo_prod.produtos_com_estoque_inferior(limite)
            if not produtos:
                informar_info("Nenhum produto abaixo do limite.")
                return

            tabela = [
                [p.id_produto, p.nome, p.quantidade, f"${p.preco:.2f}"]
                for p in produtos
            ]
            mostrar_tabela_produtos(tabela)

        except Exception as e:
            informar_erro(f"Erro: {e}")
        finally:
            session.close()
