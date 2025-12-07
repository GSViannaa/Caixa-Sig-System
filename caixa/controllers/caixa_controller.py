from caixa.services.vendas_service import VendaService

class CaixaController:

    def __init__(self, inicio_sessao):
        self.inicio_sessao = inicio_sessao
        self.venda_service = VendaService(inicio_sessao=inicio_sessao)

    def iniciar_nova_compra(self):
        print("\n[INFO] Iniciando nova compra...")
        self.venda_service.registrar_compra()