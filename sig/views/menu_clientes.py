def exibir_menu_clientes():
    print("\n====== MÓDULO CLIENTES ======")
    print("[1] Ver todos os clientes")
    print("[2] Clientes com compras")
    print("[3] Clientes sem compras")
    print("[4] Ver compras de um cliente")
    print("[5] Ver uma compra específica (nota fiscal)")
    print("[6] Clientes que mais compram")
    print("[7] Clientes que mais gastam")
    print("[0] Voltar ao menu principal")
    return input("Escolha uma opção: ").strip()

