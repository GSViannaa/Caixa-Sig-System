from sig.views.menu_produtos_consulta import exibir_menu_produtos_consultas
from sig.services.produto_fornecedor_service import ProdutoFornecedorService

from sig.views.common_view import esperar_enter

from sig.services.produtos_consultas_service import ProdutoConsultasService


def menu_consultas_produtos():

    service = ProdutoConsultasService()

    while True:
        opcao = exibir_menu_produtos_consultas()

        if opcao == "1":
            service.produtos_mais_vendidos()
            esperar_enter()

        elif opcao == "2":
            service.produtos_menos_vendidos()
            esperar_enter()

        elif opcao == "3":
            limite = input("Informe o limite mínimo de estoque: ").strip()
            if not limite.isdigit():
                print("[ERRO] Valor inválido.")
                esperar_enter()
                continue

            service.produtos_com_pouco_estoque(int(limite))
            esperar_enter()

        elif opcao == "4":
          fornecedor_service = ProdutoFornecedorService()
          fornecedor_service.fornecedores_de_um_produto()
          esperar_enter()

        elif opcao == "0":
            break

        else:
            print("[ERRO] Opção inválida.")
            esperar_enter()
