from caixa.repositories.cliente_repository import ClienteRepository
from caixa.repositories.produto_repository import ProdutoRepository
from caixa.repositories.compra_repository import CompraRepository
from caixa.repositories.item_repository import ItemRepository

from db.database import SessionLocal

from caixa.views.fechamento_view import *


class FechamentoService:

    def __init__(self, inicio_sessao):
        self.inicio_sessao = inicio_sessao
        self.cliente_repo = ClienteRepository()
        self.compra_repo = CompraRepository()
        self.item_repo = ItemRepository()
        self.produto_repo = ProdutoRepository()

    def fechar_caixa(self):
        exibir_titulo_fechamento()

        clientes = self._buscar_clientes_que_compraram()

        if not clientes:
            informar_nenhum_cliente()
            return

        tabela, total_itens, total_caixa = self._calcular_totais_por_cliente(clientes)


        exibir_resumo_clientes(
            tabela=tabela,
            total_clientes=len(clientes),
            total_itens=total_itens,
            total_caixa=total_caixa,
        )

        produtos_sem = self._buscar_produtos_sem_estoque()
        exibir_produtos_sem_estoque(produtos_sem)


    def _buscar_clientes_que_compraram(self):

        todos = self.cliente_repo.buscar_todos()

        clientes_compras = []
        for cliente in todos:
            compras = [  compra for compra in self.compra_repo.buscar_por_cliente(cliente.id_cliente) if compra.data_hora >= self.inicio_sessao]
            if compras:
                clientes_compras.append(cliente)

        return clientes_compras


    def _calcular_totais_por_cliente(self, clientes):
        tabela = []
        total_caixa = 0
        total_itens = 0

        for cliente in clientes:
            compras = [  compra for compra in self.compra_repo.buscar_por_cliente(cliente.id_cliente) if compra.data_hora >= self.inicio_sessao]  

            subtotal_cliente = 0
            itens_cliente = 0

            for compra in compras:
                itens = self.item_repo.buscar_por_compra(compra.id_compra)

                for item in itens:
                    subtotal_cliente += item.quantidade * item.preco
                    itens_cliente += item.quantidade

            tabela.append([cliente.nome, itens_cliente, f"${subtotal_cliente:.2f}"])

            total_caixa += subtotal_cliente
            total_itens += itens_cliente

        return tabela, total_itens, total_caixa


    def _buscar_produtos_sem_estoque(self):

        todos_produtos = self.produto_repo.buscar_todos()

        return [p for p in todos_produtos if p.quantidade <= 0]
