from sig.views.menu_clientes import exibir_menu_clientes
from sig.views.common_view import esperar_enter

from sig.services.clientes_service import ClienteService


def menu_clientes():

    service = ClienteService()

    while True:
        opcao = exibir_menu_clientes()

        if opcao == "1":
            service.listar_todos_os_clientes()
            esperar_enter()

        elif opcao == "2":
            service.listar_clientes_com_compras()
            esperar_enter()

        elif opcao == "3":
            service.listar_clientes_sem_compras()
            esperar_enter()

        elif opcao == "4":
            service.consultar_compras_por_cliente()
            esperar_enter()

        elif opcao == "5":
            service.exibir_nota_de_uma_compra()
            esperar_enter()

        elif opcao == "6":
            service.clientes_que_mais_compram()
            esperar_enter()

        elif opcao == "7":
            service.clientes_que_mais_gastam()
            esperar_enter()

        elif opcao == "0":
            break

        else:
            print("[ERRO] Opção inválida.")
            esperar_enter()
