from tabulate import tabulate


def exibir_titulo(titulo: str):
    print(f"\n=== {titulo} ===")


def informar_info(mensagem: str):
    print(f"[INFO] {mensagem}")


def informar_erro(mensagem: str):
    print(f"[ERRO] {mensagem}")


def informar_sucesso(mensagem: str):
    print(f"[OK] {mensagem}")


def esperar_enter():
    input("\nAperte ENTER para continuar...")


def mostrar_tabela_produtos(tabela, titulo=None):
    if titulo:
        exibir_titulo(titulo)
    print(
        tabulate(
            tabela,
            headers=["ID", "Produto", "Estoque", "Preço ($)"],
            tablefmt="grid"
        )
    )


def mostrar_tabela_fornecedores(tabela, titulo=None):
    if titulo:
        exibir_titulo(titulo)
    print(
        tabulate(
            tabela,
            headers=["ID Fornecedor", "Fornecedor"],
            tablefmt="grid"
        )
    )


def mostrar_produtos_com_fornecedores(tabela, titulo=None):
    if titulo:
        exibir_titulo(titulo)
    print(
        tabulate(
            tabela,
            headers=["Produto", "Fornecedor"],
            tablefmt="grid"
        )
    )



def solicitar_id_produto():
    return input("Digite o ID do produto: ").strip()


def solicitar_termo_busca():
    return input("Digite o ID ou parte do nome do produto: ").strip()


def solicitar_dados_novo_produto():
    nome = input("Nome do produto: ").strip()
    quantidade = input("Quantidade em estoque: ").strip()
    preco = input("Preço unitário: ").strip()
    return nome, quantidade, preco


def solicitar_confirmacao(mensagem):
    return input(f"{mensagem} (s/n): ").strip().lower()


def solicitar_atualizacoes_produto():
    novo_nome = input("Novo nome (vazio = manter): ").strip()
    nova_qtd = input("Nova quantidade (vazio = manter): ").strip()
    novo_preco = input("Novo preço (vazio = manter): ").strip()
    return novo_nome, nova_qtd, novo_preco


def solicitar_ids_fornecedores():
    return input("\nDigite os IDs dos fornecedores (separados por vírgula): ").strip()



def exibir_detalhes_produto(produto):
    print("\n=== DETALHES DO PRODUTO ===")
    print(f"ID: {produto.id_produto}")
    print(f"Nome: {produto.nome}")
    print(f"Quantidade em estoque: {produto.quantidade}")
    print(f"Preço: ${produto.preco:.2f}")
    print("============================\n")
