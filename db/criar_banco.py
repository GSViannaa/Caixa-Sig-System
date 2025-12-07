from models.base import Base, engine
import models 


def criar_banco():
    print("[INFO] Criando tabelas do banco de dados...")
    Base.metadata.create_all(bind=engine)
    print("[OK] Banco de dados criado com sucesso.")


if __name__ == "__main__":
    criar_banco()