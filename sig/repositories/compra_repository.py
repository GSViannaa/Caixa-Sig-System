from models.compra import Compra
from models.item import Item
from sqlalchemy import func

class CompraRepository:

    def __init__(self, session):
        self.session = session

    def get_by_id(self, id_compra):
        return self.session.query(Compra).get(id_compra)

    def get_by_cliente(self, id_cliente):
        return (
            self.session.query(Compra)
            .filter_by(id_cliente=id_cliente)
            .order_by(Compra.data_hora.desc())
            .all()
        )

    def get_total_compra(self, compra_id):
        itens = (
            self.session.query(Item)
            .filter_by(id_compra=compra_id)
            .all()
        )
        return sum(item.quantidade * item.preco for item in itens)
