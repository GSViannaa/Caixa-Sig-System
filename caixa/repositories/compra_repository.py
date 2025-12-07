from db.database import SessionLocal
from models.compra import Compra


class CompraRepository:

    def __init__(self, session_factory=SessionLocal):
        self.session_factory = session_factory

    def criar(self, compra):
        session = self.session_factory()
        session.add(compra)
        session.commit()
        session.refresh(compra)
        session.close()
        return compra

    def buscar_por_cliente(self, id_cliente):
        session = self.session_factory()
        compras = session.query(Compra).filter_by(id_cliente=id_cliente).all()
        session.close()
        return compras
