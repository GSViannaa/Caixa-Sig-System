
from models import * 
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models.base import Base 


DATABASE_URL = "sqlite:///data/mercado.db"

engine = create_engine(
    DATABASE_URL,
    echo=False,
    connect_args={"check_same_thread": False}  
)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def init_db():

    Base.metadata.create_all(bind=engine)

