from sig.views.menu_produtos import exibir_menu_produtos
from sig.views.common_view import esperar_enter

from sig.services.produtos_service import ProdutoService
from sig.controllers.produtos_consultas_controller import menu_consultas_produtos


def menu_produtos():

    service = ProdutoService()

    while True:
        opcao = exibir_menu_produtos()

        if opcao == "1":
            service.listar_todos()
            esperar_enter()

        elif opcao == "2":
            service.cadastrar()
            esperar_enter()

        elif opcao == "3":
            service.atualizar()
            esperar_enter()

        elif opcao == "4":
            service.remover()
            esperar_enter()

        elif opcao == "5":
            service.procurar()
            esperar_enter()

        elif opcao == "6":
            menu_consultas_produtos()

        elif opcao == "0":
            break

        else:
            print("[ERRO] Opção inválida.")
            esperar_enter()
