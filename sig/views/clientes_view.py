from tabulate import tabulate


def exibir_titulo(titulo: str):
    print(f"\n=== {titulo} ===")


def informar_info(mensagem: str):
    print(f"[INFO] {mensagem}")


def informar_erro(mensagem: str):
    print(f"[ERRO] {mensagem}")


def informar_sucesso(mensagem: str):
    print(f"[OK] {mensagem}")



def solicitar_id_cliente():
    return input("Digite o ID do cliente: ").strip()


def solicitar_id_compra():
    return input("Digite o ID da compra: ").strip()



def mostrar_tabela_clientes(tabela, titulo=None):
    if titulo:
        exibir_titulo(titulo)

    print(
        tabulate(
            tabela,
            headers=["ID", "Nome"],
            tablefmt="grid"
        )
    )


def mostrar_tabela_compras(tabela, titulo=None):

    if titulo:
        exibir_titulo(titulo)

    print(
        tabulate(
            tabela,
            headers=["ID Compra", "Data/Hora", "Total ($)"],
            tablefmt="grid"
        )
    )


def mostrar_compras_cliente(nome_cliente, tabela):

    exibir_titulo(f"COMPRAS DE {nome_cliente.upper()}")

    print(
        tabulate(
            tabela,
            headers=["ID Compra", "Data/Hora", "Total ($)"],
            tablefmt="grid"
        )
    )


def mostrar_ranking_clientes(tabela, titulo, headers):

    exibir_titulo(titulo)

    print(
        tabulate(
            tabela,
            headers=headers,
            tablefmt="grid"
        )
    )


def mostrar_nota_fiscal(cliente_nome, data_compra, tabela_itens, total):

    print("\n========== NOTA FISCAL ==========")
    print(f"Cliente: {cliente_nome}")
    print(f"Data: {data_compra}\n")

    print(
        tabulate(
            tabela_itens,
            headers=["Produto", "Qtd", "Preço Unitário", "Subtotal"],
            tablefmt="grid"
        )
    )

    print(f"\nTOTAL: ${total:.2f}")
    print("=================================\n")




def exibir_detalhes_cliente(cliente):
    print("\n=== DETALHES DO CLIENTE ===")
    print(f"ID: {cliente.id_cliente}")
    print(f"Nome: {cliente.nome}")
    print("============================\n")
