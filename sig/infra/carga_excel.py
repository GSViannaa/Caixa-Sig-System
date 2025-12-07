import os
import pandas as pd

from models.base import SessionLocal, data_dir
from models.fornecedor import Fornecedor
from models.produto_fornecedor import ProdutoFornecedor


def carregar_dados_excel():
    try:
        print("\n[INFO] Verificando dados de fornecedores...")

        caminho_excel = os.path.join(data_dir, "fornecedores.xlsx")

        if not os.path.exists(caminho_excel):
            print("[ERRO] Arquivo 'fornecedores.xlsx' não encontrado na pasta data.")
            return

        planilha = pd.read_excel(
          caminho_excel,
         sheet_name=None,
         engine="openpyxl"
            )

        fornecedores_df = planilha["fornecedores"]
        relacoes_df = planilha["produtos-fornecedores"]

        with SessionLocal() as session:

            qtd_fornecedores = session.query(Fornecedor).count()

            if qtd_fornecedores == 0:
                print("[INFO] Nenhum fornecedor encontrado. Importando do Excel...")
                fornecedores_inseridos = 0

                for _, row in fornecedores_df.iterrows():
                    fornecedor = Fornecedor(
                        id_fornecedor=int(row["id_fornecedor"]),
                        nome=row["nome"]
                    )
                    session.add(fornecedor)
                    fornecedores_inseridos += 1

                print(f"[OK] {fornecedores_inseridos} fornecedores importados.")
            else:
                print("[INFO] Fornecedores já cadastrados. Nenhuma ação necessária.")


            qtd_relacoes = session.query(ProdutoFornecedor).count()

            if qtd_relacoes == 0:
                print("[INFO] Nenhuma relação produto-fornecedor encontrada. Importando do Excel...")
                relacoes_inseridas = 0

                for _, row in relacoes_df.iterrows():
                    assoc = ProdutoFornecedor(
                        id_produto=int(row["id_produto"]),
                        id_fornecedor=int(row["id_fornecedor"])
                    )
                    session.add(assoc)
                    relacoes_inseridas += 1

                print(f"[OK] {relacoes_inseridas} relações produto-fornecedor importadas.")
            else:
                print("[INFO] Relações produto-fornecedor já cadastradas. Nenhuma ação necessária.")

            session.commit()

    except KeyError as e:
        print(f"[ERRO] Aba não encontrada na planilha: {e}")

    except Exception as e:
        print(f"[ERRO] Falha ao importar dados do Excel: {e}")
