import os

def exibir_menu_principal():
    print("\n=== SISTEMA TP5 - SUPERMERCADO ===")
    print("[1] Acessar Sistema do Caixa")
    print("[2] Acessar Sistema SIG")
    print("[0] Sair")
    return input("Escolha uma opção: ").strip()

def main():
    while True:
        opcao = exibir_menu_principal()

        if opcao == "1":
            os.system("python -m caixa.main_caixa")
        elif opcao == "2":
            os.system("python -m sig.main_sig")
        elif opcao == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("[ERRO] Opção inválida.")

if __name__ == "__main__":
    main()

