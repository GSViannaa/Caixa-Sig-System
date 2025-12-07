from models.produto import Produto
from models.item import Item
from sqlalchemy import func

class ProdutoRepository:
    
    def __init__(self, session):
        self.session = session

    def get_by_id(self, id_produto):
        return self.session.query(Produto).get(id_produto)

    def get_all(self):
        return (
            self.session.query(Produto)
            .order_by(Produto.nome)
            .all()
        )

    def search(self, termo):
        return (
            self.session.query(Produto)
            .filter(Produto.nome.ilike(f"%{termo}%"))
            .order_by(Produto.nome)
            .all()
        )

    def cadastrar(self, produto):
        self.session.add(produto)
        self.session.commit()
        self.session.refresh(produto)
        return produto

    def remover(self, produto):
        self.session.delete(produto)
        self.session.commit()


    def ja_foi_vendido(self, id_produto):
        return (
            self.session.query(Item)
            .filter_by(id_produto=id_produto)
            .first()
        ) is not None

    def mais_vendidos(self):
        return (
            self.session.query(
                Produto.id_produto,
                Produto.nome,
                func.sum(Item.quantidade).label("total_vendido")
            )
            .join(Item, Produto.id_produto == Item.id_produto)
            .group_by(Produto.id_produto)
            .order_by(func.sum(Item.quantidade).desc())
            .all()
        )

    def menos_vendidos(self):
        return (
            self.session.query(
                Produto.id_produto,
                Produto.nome,
                func.sum(Item.quantidade).label("total_vendido")
            )
            .join(Item, Produto.id_produto == Item.id_produto)
            .group_by(Produto.id_produto)
            .order_by(func.sum(Item.quantidade).asc())
            .all()
        )

    def produtos_com_estoque_inferior(self, limite):
        return (
            self.session.query(Produto)
            .filter(Produto.quantidade < limite)
            .order_by(Produto.quantidade.asc())
            .all()
        )
