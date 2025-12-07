from db.database import SessionLocal

from models.produto import Produto
from models.fornecedor import Fornecedor

from sig.repositories.produto_repository import ProdutoRepository
from sig.repositories.fornecedor_repository import FornecedorRepository
from sig.repositories.produto_fornecedor_repository import ProdutoFornecedorRepository

from sig.views.produtos_view import (
    exibir_titulo,
    informar_info,
    informar_erro,
    mostrar_tabela_produtos,
    mostrar_tabela_fornecedores,
    solicitar_id_produto,
    solicitar_termo_busca,
    solicitar_dados_novo_produto,
    solicitar_ids_fornecedores,
    solicitar_atualizacoes_produto,
    exibir_detalhes_produto,
    solicitar_confirmacao,
)


class ProdutoService:

    def __init__(self, session_factory=SessionLocal):
        self.session_factory = session_factory

    def listar_todos(self):
        session = self.session_factory()
        repo = ProdutoRepository(session)

        try:
            exibir_titulo("LISTAGEM DE PRODUTOS")
            produtos = repo.get_all()

            if not produtos:
                informar_info("Nenhum produto cadastrado.")
                return

            tabela = [
                [p.id_produto, p.nome, p.quantidade, f"${p.preco:.2f}"]
                for p in produtos
            ]
            mostrar_tabela_produtos(tabela)

        except Exception as e:
            informar_erro(f"Falha ao listar produtos: {e}")
        finally:
            session.close()


    def procurar(self):
        session = self.session_factory()
        repo = ProdutoRepository(session)

        try:
            termo = solicitar_termo_busca()

            if termo.isdigit():
                produto = repo.get_by_id(int(termo))
                if not produto:
                    informar_info("Produto não encontrado.")
                    return

                tabela = [[produto.id_produto, produto.nome, produto.quantidade, f"${produto.preco:.2f}"]]
                mostrar_tabela_produtos(tabela)
                return

            produtos = repo.search(termo)

            if not produtos:
                informar_info("Nenhum produto encontrado.")
                return

            tabela = [
                [p.id_produto, p.nome, p.quantidade, f"${p.preco:.2f}"]
                for p in produtos
            ]
            mostrar_tabela_produtos(tabela)

        except Exception as e:
            informar_erro(f"Erro ao buscar produto: {e}")
        finally:
            session.close()

    def cadastrar(self):
        session = self.session_factory()

        repo_prod = ProdutoRepository(session)
        repo_forn = FornecedorRepository(session)
        repo_pf = ProdutoFornecedorRepository(session)

        try:
            exibir_titulo("CADASTRAR NOVO PRODUTO")

            nome, qtd, preco = solicitar_dados_novo_produto()

            if not qtd.isdigit():
                informar_erro("Quantidade inválida.")
                return

            try:
                preco = float(preco)
            except:
                informar_erro("Preço inválido.")
                return

            novo_produto = Produto(nome=nome, quantidade=int(qtd), preco=preco)
            repo_prod.cadastrar(novo_produto)

            informar_info(f"Produto '{novo_produto.nome}' cadastrado com sucesso.")

            fornecedores = repo_forn.get_all()
            if not fornecedores:
                informar_info("Nenhum fornecedor cadastrado.")
                return

            tabela_forn = [[f.id_fornecedor, f.nome] for f in fornecedores]
            mostrar_tabela_fornecedores(tabela_forn)

            ids_str = solicitar_ids_fornecedores()
            ids = [id.strip() for id in ids_str.split(",") if id.strip().isdigit()]

            fornecedores_validos = repo_forn.buscar_ids_validos(ids)

            for fornecedor in fornecedores_validos:
                repo_pf.criar_associacao(novo_produto.id_produto, fornecedor.id_fornecedor)

            session.commit()

            informar_info(f"{len(fornecedores_validos)} fornecedor(es) associados.")

        except Exception as e:
            informar_erro(f"Erro ao cadastrar produto: {e}")
        finally:
            session.close()


    def atualizar(self):
        session = self.session_factory()

        repo_prod = ProdutoRepository(session)

        try:
            exibir_titulo("ATUALIZAR PRODUTO")

            id_input = solicitar_id_produto()
            if not id_input.isdigit():
                informar_erro("ID inválido.")
                return

            produto = repo_prod.get_by_id(int(id_input))
            if not produto:
                informar_erro("Produto não encontrado.")
                return

            exibir_detalhes_produto(produto)

            novo_nome, nova_qtd, novo_preco = solicitar_atualizacoes_produto()

            if novo_nome:
                produto.nome = novo_nome
            if nova_qtd.isdigit():
                produto.quantidade = int(nova_qtd)
            if novo_preco.replace(".", "", 1).isdigit():
                produto.preco = float(novo_preco)

            session.commit()
            informar_info("Produto atualizado com sucesso.")

        except Exception as e:
            informar_erro(f"Erro ao atualizar produto: {e}")
        finally:
            session.close()


    def remover(self):
        session = self.session_factory()

        repo_prod = ProdutoRepository(session)
        repo_pf = ProdutoFornecedorRepository(session)

        try:
            exibir_titulo("REMOVER PRODUTO")

            id_input = solicitar_id_produto()
            if not id_input.isdigit():
                informar_erro("ID inválido.")
                return

            produto = repo_prod.get_by_id(int(id_input))
            if not produto:
                informar_erro("Produto não encontrado.")
                return

            if repo_prod.ja_foi_vendido(produto.id_produto):
                informar_erro("Produto já foi vendido e não pode ser removido.")
                return

            confirm = solicitar_confirmacao(f"Remover '{produto.nome}'?")
            if confirm != "s":
                informar_info("Operação cancelada.")
                return

            repo_pf.remover_associacoes_por_produto(produto.id_produto)
            repo_prod.remover(produto)

            informar_info("Produto removido com sucesso.")

        except Exception as e:
            informar_erro(f"Erro ao remover produto: {e}")
        finally:
            session.close()
