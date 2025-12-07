from datetime import datetime

from models.compra import Compra
from models.item import Item

from db.database import SessionLocal

from caixa.repositories.cliente_repository import ClienteRepository
from caixa.repositories.produto_repository import ProdutoRepository
from caixa.repositories.item_repository import ItemRepository
from caixa.repositories.compra_repository import CompraRepository

from caixa.views.vendas_view import *

class VendaService:

    def __init__(self, inicio_sessao, session_factory=SessionLocal):
        self.inicio_sessao = inicio_sessao
        self.session_factory = session_factory

        self.cliente_repo = ClienteRepository(session_factory)
        self.produto_repo = ProdutoRepository(session_factory)
        self.compra_repo = CompraRepository(session_factory)
        self.item_repo = ItemRepository(session_factory)

    def registrar_compra(self):
        print("\n=== Iniciando Compra ===")

        cliente = self._buscar_ou_criar_cliente()
        compra = self._criar_compra(cliente)
        self._adicionar_itens(compra)
        self._imprimir_nota_fiscal(compra)


    def _buscar_ou_criar_cliente(self):
        while True:
            id_cliente = solicitar_id_cliente()
            cliente = self.cliente_repo.buscar_por_id(id_cliente)

            if cliente:
                return cliente

            informar_cliente_nao_encontrado()
            nome = solicitar_nome_cliente()

            cliente = self.cliente_repo.criar(nome)
            informar_cliente_cadastrado(cliente)

            return cliente


    def _criar_compra(self, cliente):
        compra = Compra(
            id_cliente=cliente.id_cliente,
            data_hora=datetime.now(),
        )

        compra = self.compra_repo.criar(compra)
        informar_inicio_compra(cliente, compra)
        return compra

    def _adicionar_itens(self, compra):
        print("\n=== Adicionando Itens à Compra ===")

        while True:
            id_produto = solicitar_id_produto()

            if id_produto == 0:
                informar_finalizando_compra()
                break

            produto = self.produto_repo.buscar_por_id(id_produto)

            if not produto:
                informar_produto_nao_encontrado()
                continue

            exibir_dados_produto(produto)
            qtd = solicitar_quantidade()

            if qtd <= 0:
                informar_quantidade_invalida()
                continue

            if qtd > produto.quantidade:
                informar_estoque_insuficiente()
                continue

            item = Item(
                id_compra=compra.id_compra,
                id_produto=produto.id_produto,
                quantidade=qtd,
                preco=produto.preco,
            )

            self.item_repo.adicionar_item(item)

            produto.quantidade -= qtd
            self.produto_repo.atualizar(produto)

            informar_item_adicionado(produto, qtd)

    def _imprimir_nota_fiscal(self, compra):
        cliente = self.cliente_repo.buscar_por_id(compra.id_cliente)
        itens = self.item_repo.buscar_por_compra(compra.id_compra)

        linhas = []
        total = 0

        for item in itens:
            produto = self.produto_repo.buscar_por_id(item.id_produto)
            subtotal = item.quantidade * item.preco
            total += subtotal

            linhas.append([
                produto.nome,
                item.quantidade,
                f"${item.preco:.2f}",
                f"${subtotal:.2f}"
            ])

        exibir_nota_fiscal(cliente, compra, linhas, total)
