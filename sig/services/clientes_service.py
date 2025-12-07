from datetime import datetime

from sqlalchemy import func
from sqlalchemy.orm import aliased

from db.database import SessionLocal
from models.cliente import Cliente
from models.compra import Compra
from models.item import Item
from models.produto import Produto

from sig.views.clientes_view import *
from sig.repositories.cliente_repository import *


class ClienteService:


    def __init__(self, session_factory=SessionLocal):
        self.session_factory = session_factory

    def listar_todos_os_clientes(self):
        session = self.session_factory()
        try:
            clientes = session.query(Cliente).order_by(Cliente.id_cliente).all()

            if not clientes:
                informar_info("Nenhum cliente cadastrado.")
                return

            tabela = [[c.id_cliente, c.nome] for c in clientes]
            mostrar_tabela_clientes(tabela, titulo="LISTA DE CLIENTES")

        except Exception as e:
            informar_erro(f"Falha ao listar clientes: {e}")
        finally:
            session.close()

    def listar_clientes_com_compras(self):
        session = self.session_factory()
        try:
            exibir_titulo("CLIENTES COM COMPRAS")

            clientes = (
                session.query(Cliente)
                .join(Compra, Cliente.id_cliente == Compra.id_cliente)
                .distinct()
                .order_by(Cliente.nome)
                .all()
            )

            if not clientes:
                informar_info("Nenhum cliente com compras registradas.")
                return

            tabela = [[c.id_cliente, c.nome] for c in clientes]
            mostrar_tabela_clientes(tabela, titulo=None)

        except Exception as e:
            informar_erro(f"Falha ao listar clientes com compras: {e}")
        finally:
            session.close()

    def listar_clientes_sem_compras(self):
        session = self.session_factory()
        try:
            exibir_titulo("CLIENTES SEM COMPRAS")

            compra_alias = aliased(Compra)

            clientes = (
                session.query(Cliente)
                .outerjoin(compra_alias, Cliente.id_cliente == compra_alias.id_cliente)
                .filter(compra_alias.id_compra == None)
                .order_by(Cliente.nome)
                .all()
            )

            if not clientes:
                informar_info("Todos os clientes já realizaram pelo menos uma compra.")
                return

            tabela = [[c.id_cliente, c.nome] for c in clientes]
            mostrar_tabela_clientes(tabela, titulo=None)

        except Exception as e:
            informar_erro(f"Falha ao listar clientes sem compras: {e}")
        finally:
            session.close()

    
    def consultar_compras_por_cliente(self):
        session = self.session_factory()
        try:
            exibir_titulo("CONSULTAR COMPRAS POR CLIENTE")
            id_cliente_input = solicitar_id_cliente()

            if not id_cliente_input.isdigit():
                informar_erro("ID inválido.")
                return

            id_cliente = int(id_cliente_input)

            cliente = session.query(Cliente).get(id_cliente)
            if not cliente:
                informar_erro("Cliente não encontrado.")
                return

            compras = (
                session.query(Compra)
                .filter_by(id_cliente=cliente.id_cliente)
                .order_by(Compra.data_hora.desc())
                .all()
            )

            if not compras:
                informar_info("Este cliente ainda não realizou compras.")
                return

            tabela = []
            for compra in compras:
                itens = session.query(Item).filter_by(id_compra=compra.id_compra).all()
                total = sum(item.quantidade * item.preco for item in itens)

                tabela.append([
                    compra.id_compra,
                    compra.data_hora.strftime('%d/%m/%Y %H:%M:%S'),
                    f"${total:.2f}"
                ])

            mostrar_compras_cliente(cliente.nome, tabela)

        except Exception as e:
            informar_erro(f"Erro ao consultar compras: {e}")
        finally:
            session.close()

    def exibir_nota_de_uma_compra(self):
        session = self.session_factory()
        try:
            exibir_titulo("NOTA FISCAL DE UMA COMPRA")
            id_compra_input = solicitar_id_compra()

            if not id_compra_input.isdigit():
                informar_erro("ID da compra inválido.")
                return

            id_compra = int(id_compra_input)

            compra = session.query(Compra).get(id_compra)
            if not compra:
                informar_erro("Compra não encontrada.")
                return

            cliente = session.query(Cliente).get(compra.id_cliente)
            itens = session.query(Item).filter_by(id_compra=compra.id_compra).all()

            if not itens:
                informar_info("Esta compra não possui itens registrados.")
                return

            total = 0
            tabela_itens = []

            for item in itens:
                produto = session.query(Produto).get(item.id_produto)
                subtotal = item.quantidade * item.preco
                total += subtotal

                tabela_itens.append([
                    produto.nome,
                    item.quantidade,
                    f"${item.preco:.2f}",
                    f"${subtotal:.2f}"
                ])

            data_str = compra.data_hora.strftime('%d/%m/%Y %H:%M:%S')
            mostrar_nota_fiscal(cliente.nome, data_str, tabela_itens, total)

        except Exception as e:
            informar_erro(f"Falha ao exibir nota fiscal: {e}")
        finally:
            session.close()


    def clientes_que_mais_compram(self):
        session = self.session_factory()
        try:
            resultados = (
                session.query(
                    Cliente.id_cliente,
                    Cliente.nome,
                    func.count(Compra.id_compra).label("total_compras")
                )
                .join(Compra, Cliente.id_cliente == Compra.id_cliente)
                .group_by(Cliente.id_cliente)
                .order_by(func.count(Compra.id_compra).desc())
                .all()
            )

            if not resultados:
                informar_info("Nenhum cliente com compras registradas.")
                return

            tabela = [
                [id_cliente, nome, total_compras]
                for id_cliente, nome, total_compras in resultados
            ]

            mostrar_ranking_clientes(
                tabela,
                titulo="CLIENTES QUE MAIS COMPRAM",
                headers=["ID", "Cliente", "Nº de Compras"],
            )

        except Exception as e:
            informar_erro(f"Falha ao consultar clientes que mais compram: {e}")
        finally:
            session.close()

    def clientes_que_mais_gastam(self):
        session = self.session_factory()
        try:
            resultados = (
                session.query(
                    Cliente.id_cliente,
                    Cliente.nome,
                    func.sum(Item.quantidade * Item.preco).label("total_gasto")
                )
                .join(Compra, Cliente.id_cliente == Compra.id_cliente)
                .join(Item, Compra.id_compra == Item.id_compra)
                .group_by(Cliente.id_cliente)
                .order_by(func.sum(Item.quantidade * Item.preco).desc())
                .all()
            )

            if not resultados:
                informar_info("Nenhum cliente com compras registradas.")
                return

            tabela = [
                [id_cliente, nome, f"${total:.2f}"]
                for id_cliente, nome, total in resultados
            ]

            mostrar_ranking_clientes(
                tabela,
                titulo="CLIENTES QUE MAIS GASTAM",
                headers=["ID", "Cliente", "Total Gasto"],
            )

        except Exception as e:
            informar_erro(f"Falha ao consultar clientes que mais gastam: {e}")
        finally:
            session.close()
