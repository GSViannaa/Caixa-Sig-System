import os
import pandas as pd

from models.base import SessionLocal, data_dir
from models.produto import Produto


def carregar_produtos():
    try:
        print("[INFO] Carregando produtos do arquivo CSV...")

        caminho_csv = os.path.join(data_dir, "produtos.csv")

        df = pd.read_csv(caminho_csv)

        session = SessionLocal()
        produtos_inseridos = 0

        for _, row in df.iterrows():
            produto = Produto(
                nome=row["nome"],
                quantidade=int(row["quantidade"]),
                preco=float(row["preco"])
            )
            session.add(produto)
            produtos_inseridos += 1

        session.commit()
        session.close()
        print(f"[OK] {produtos_inseridos} produtos inseridos com sucesso.")

    except FileNotFoundError:
        print("[ERRO] Arquivo 'produtos.csv' não encontrado dentro da pasta data.")

    except Exception as e:
        print(f"[ERRO] Falha ao importar produtos: {e}")
