from models.cliente import Cliente
from models.compra import Compra
from sqlalchemy.orm import aliased

class ClienteRepository:

    def __init__(self, session):
        self.session = session

    def get_all(self):
        return self.session.query(Cliente).order_by(Cliente.id_cliente).all()

    def get_by_id(self, id_cliente):
        return self.session.query(Cliente).get(id_cliente)

    def get_com_compras(self):
        return (
            self.session.query(Cliente)
            .join(Compra)
            .distinct()
            .order_by(Cliente.nome)
            .all()
        )

    def get_sem_compras(self):
        compra_alias = aliased(Compra)
        return (
            self.session.query(Cliente)
            .outerjoin(compra_alias, Cliente.id_cliente == compra_alias.id_cliente)
            .filter(compra_alias.id_compra == None)
            .order_by(Cliente.nome)
            .all()
        )
