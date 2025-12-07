from db.database import SessionLocal
from models.item import Item


class ItemRepository:

    def __init__(self, session_factory=SessionLocal):
        self.session_factory = session_factory

    def adicionar_item(self, item):
        session = self.session_factory()
        session.add(item)
        session.commit()
        session.close()
        return item

    def buscar_por_compra(self, id_compra):
        session = self.session_factory()
        itens = session.query(Item).filter_by(id_compra=id_compra).all()
        session.close()
        return itens
