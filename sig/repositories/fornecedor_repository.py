from models.fornecedor import Fornecedor

class FornecedorRepository:

    def __init__(self, session):
        self.session = session


    def get_by_id(self, id_fornecedor):
        return self.session.query(Fornecedor).get(id_fornecedor)

    def get_all(self):
        return (
            self.session.query(Fornecedor)
            .order_by(Fornecedor.nome)
            .all()
        )

    def buscar_ids_validos(self, lista_ids):
        """
        Recebe uma lista de IDs como string e retorna SOMENTE os fornecedores válidos.
        """
        fornecedores = []
        for id_f in lista_ids:
            fornecedor = self.get_by_id(int(id_f))
            if fornecedor:
                fornecedores.append(fornecedor)
        return fornecedores

    def cadastrar(self, fornecedor):
        """Se futuramente você permitir cadastrar fornecedores."""
        self.session.add(fornecedor)
        self.session.commit()
        self.session.refresh(fornecedor)
        return fornecedor
