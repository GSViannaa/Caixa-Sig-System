from models.base import SessionLocal
from models.produto import Produto
from models.cliente import Cliente

from caixa.infra.scraping_service import baixar_produtos
from caixa.infra.carga_csv import carregar_produtos
from caixa.infra.carga_cliente import carregar_clientes


class InicializacaoController:

    def verificar_e_inicializar(self):
        
        with SessionLocal() as session:
            produtos_existem = session.query(Produto).first()

        
        if not produtos_existem:
            print("[INFO] Nenhum produto encontrado no banco.")
            print("[INFO] Iniciando scraping e carga inicial...")

            baixar_produtos()      
            carregar_produtos()    

            print("[OK] Produtos importados com sucesso.")
        else:
            print("[INFO] Produtos já cadastrados. Nenhuma ação necessária.")

        with SessionLocal() as session:
            cliente_existe = session.query(Cliente).first()

        if not cliente_existe:
            print("[INFO] Nenhum cliente encontrado. Carregando JSON...")
            carregar_clientes()
        else:
            print("[INFO] Clientes já cadastrados.")
