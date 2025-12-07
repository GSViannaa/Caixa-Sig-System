from models.item import Item
from models.produto import Produto
from sqlalchemy import func

class ItemRepository:

    def __init__(self, session):
        self.session = session

    def get_by_compra(self, compra_id):
        return (
            self.session.query(Item)
            .filter_by(id_compra=compra_id)
            .all()
        )

    def produto_foi_vendido(self, id_produto):
        return (
            self.session.query(Item)
            .filter_by(id_produto=id_produto)
            .first()
        ) is not None

    def produtos_mais_vendidos(self):
        return (
            self.session.query(
                Produto.id_produto,
                Produto.nome,
                func.sum(Item.quantidade).label("total_vendido")
            )
            .join(Produto, Produto.id_produto == Item.id_produto)
            .group_by(Produto.id_produto)
            .order_by(func.sum(Item.quantidade).desc())
            .all()
        )

    def produtos_menos_vendidos(self):
        return (
            self.session.query(
                Produto.id_produto,
                Produto.nome,
                func.sum(Item.quantidade).label("total_vendido")
            )
            .join(Produto, Produto.id_produto == Item.id_produto)
            .group_by(Produto.id_produto)
            .order_by(func.sum(Item.quantidade).asc())
            .all()
        )
