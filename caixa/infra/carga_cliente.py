import os
import json
from models.base import SessionLocal, data_dir
from models.cliente import Cliente


def carregar_clientes():
    try:
        print("[INFO] Carregando clientes do arquivo JSON...")

        caminho_json = os.path.join(data_dir, "clientes.json")

        if not os.path.exists(caminho_json):
            print("[ERRO] Arquivo 'clientes.json' não encontrado na pasta data.")
            return

        with open(caminho_json, "r", encoding="utf-8") as arquivo:
            lista = json.load(arquivo)

        if not isinstance(lista, list) or len(lista) == 0:
            print("[ERRO] Arquivo JSON inválido ou vazio.")
            return

        session = SessionLocal()
        clientes_inseridos = 0

        for item in lista:
            cliente = Cliente(nome=item["nome"])
            session.add(cliente)
            clientes_inseridos += 1

        session.commit()
        session.close()

        print(f"[OK] {clientes_inseridos} clientes inseridos com sucesso.")

    except Exception as e:
        print(f"[ERRO] Falha ao importar clientes: {e}")
