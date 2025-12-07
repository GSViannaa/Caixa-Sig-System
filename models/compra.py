from sqlalchemy import Column, Integer, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from models.base import Base
from datetime import datetime

class Compra(Base):
    __tablename__ = "compras"

    id_compra = Column(Integer, primary_key=True, autoincrement=True)
    data_hora = Column(DateTime, default=datetime.now)
    id_cliente = Column(Integer, ForeignKey("clientes.id_cliente"), nullable=False)

    def __repr__(self):
        return f"<Compra(id={self.id_compra}, cliente={self.id_cliente}, data='{self.data_hora}')>"

