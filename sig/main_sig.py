from sig.views.menu_sig import exibir_menu_sig
from sig.infra.carga_excel import carregar_dados_excel
from sig.controllers.clientes_controller import menu_clientes
from sig.controllers.produtos_controller import menu_produtos

def main():

    carregar_dados_excel()

    while True:
        opcao = exibir_menu_sig()

        if opcao == "1":
            print("[INFO] Acessando módulo Clientes...")
            menu_clientes()
            
        elif opcao == "2":
            print("[INFO] Acessando módulo Produtos...")
            menu_produtos()
           
        elif opcao == "0":
            print("Encerrando o SIG...")
            break
        else:
            print("[ERRO] Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()

