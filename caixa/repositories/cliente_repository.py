from db.database import SessionLocal
from models.cliente import Cliente


class ClienteRepository:

    def __init__(self, session_factory=SessionLocal):
        """
        session_factory permite substituir SessionLocal por mock em testes.
        """
        self.session_factory = session_factory

    def buscar_por_id(self, id_cliente):
        session = self.session_factory()
        cliente = session.get(Cliente, id_cliente)
        session.close()
        return cliente

    def criar(self, nome):
        session = self.session_factory()
        cliente = Cliente(nome=nome)
        session.add(cliente)
        session.commit()
        session.refresh(cliente)
        session.close()
        return cliente
    
    def buscar_todos(self):
        session = self.session_factory()
        clientes = session.query(Cliente).all()
        session.close()
        return clientes
