from tabulate import tabulate


def solicitar_id_cliente():
    while True:
        id_input = input("Informe o ID do cliente: ").strip()
        try:
            return int(id_input)
        except ValueError:
            print("[ERRO] Entrada inválida. Digite apenas números.")


def solicitar_nome_cliente():
    nome = ""
    while not nome:
        nome = input("Digite o nome do cliente: ").strip()
        if not nome:
            print("[ERRO] Nome não pode ser vazio.")
    return nome


def informar_cliente_nao_encontrado():
    print("[INFO] Cliente não encontrado. Criando novo cadastro.")


def informar_cliente_cadastrado(cliente):
    print(f"[OK] Cliente '{cliente.nome}' cadastrado com ID {cliente.id_cliente}")


def informar_inicio_compra(cliente, compra):
    print(f"[OK] Compra iniciada para {cliente.nome} (ID: {cliente.id_cliente})")
    print(f"[INFO] ID da compra: {compra.id_compra}")


def solicitar_id_produto():
    while True:
        id_input = input("Informe o ID do produto (ou 0 para finalizar): ").strip()
        try:
            return int(id_input)
        except ValueError:
            print("[ERRO] Entrada inválida. Digite apenas números.")


def informar_produto_nao_encontrado():
    print("[ERRO] ID inválido. Produto não encontrado.")


def exibir_dados_produto(produto):
    print(
        f"Produto selecionado: {produto.nome} | "
        f"Estoque: {produto.quantidade} | "
        f"Preço: ${produto.preco:.2f}"
    )


def solicitar_quantidade():
    while True:
        qtd_input = input("Informe a quantidade desejada: ").strip()
        try:
            return int(qtd_input)
        except ValueError:
            print("[ERRO] Entrada inválida. Digite apenas números.")


def informar_quantidade_invalida():
    print("[ERRO] Quantidade inválida.")


def informar_estoque_insuficiente():
    print("[ERRO] Estoque insuficiente.")


def informar_item_adicionado(produto, qtd):
    print(f"[OK] {qtd}x {produto.nome} adicionado à compra.")


def informar_finalizando_compra():
    print("[INFO] Finalizando a compra.")


def exibir_nota_fiscal(cliente, compra, linhas_tabela, total):
    print("\n================== NOTA FISCAL ==================")
    print(f"Cliente: {cliente.nome}")
    print(f"Data: {compra.data_hora.strftime('%d/%m/%Y %H:%M:%S')}")
    print("-------------------------------------------------")

    print(
        tabulate(
            linhas_tabela,
            headers=["Produto", "Quantidade", "Preço Unitário", "Subtotal"],
            tablefmt="grid",
        )
    )

    print(f"\nTOTAL DA COMPRA: ${total:.2f}")
    print("=================================================\n")