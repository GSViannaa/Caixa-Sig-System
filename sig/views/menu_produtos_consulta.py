def exibir_menu_produtos_consultas():
    print("\n=== CONSULTAS DE PRODUTOS ===")
    print("[1] Produtos mais vendidos")
    print("[2] Produtos menos vendidos")
    print("[3] Produtos com pouco estoque")
    print("[4] Ver fornecedores de um produto")
    print("[0] Voltar ao menu anterior")
    return input("Escolha uma opção: ").strip()
