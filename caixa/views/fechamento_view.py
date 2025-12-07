from tabulate import tabulate


def exibir_titulo_fechamento():
    print("\n=== FECHAMENTO DE CAIXA ===\n")


def informar_nenhum_cliente():
    print("Nenhum cliente foi atendido.")


def exibir_resumo_clientes(tabela, total_clientes, total_itens, total_caixa):
    print(
        tabulate(
            tabela,
            headers=["Cliente", "Itens Vendidos", "Total ($)"],
            tablefmt="grid"
        )
    )

    print("\n================================")
    print(f"Total de clientes: {total_clientes}")
    print(f"Total de itens vendidos: {total_itens}")
    print(f"Total arrecadado: ${total_caixa:.2f}")
    print("==================================")


def exibir_produtos_sem_estoque(lista_produtos):
    if not lista_produtos:
        print("\nNenhum produto ficou sem estoque.\n")
        return

    print("\n========= Produtos sem estoque ==========")
    for p in lista_produtos:
        print(f"O produto '{p.nome}' ficou sem estoque.")
    print("===========================================\n")
