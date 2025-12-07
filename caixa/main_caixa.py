from caixa.controllers.inicializacao_controller import InicializacaoController
from caixa.views.menu_caixa import exibir_menu_caixa
from caixa.controllers.caixa_controller import CaixaController
from caixa.services.fechamento_service import FechamentoService

from datetime import datetime

if __name__ == "__main__":
    InicializacaoController().verificar_e_inicializar()

    inicio_sessao = datetime.now()

    caixa = CaixaController(inicio_sessao)

    while True:
        opcao = exibir_menu_caixa()

        if opcao == "1":
            caixa.iniciar_nova_compra()
        elif opcao == "0":
            FechamentoService(inicio_sessao).fechar_caixa()
            print("Sistema do caixa encerrado.")
            break
        else:
            print("[ERRO] Opção inválida.")
