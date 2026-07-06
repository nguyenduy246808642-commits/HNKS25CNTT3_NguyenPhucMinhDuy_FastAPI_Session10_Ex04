from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DB_URL = "mysql+pymysql://root:juyjuyjuy@localhost:3306/shipment_db"

engine = create_engine(DB_URL) # liên kêt dtb with python
LocalSession = sessionmaker(
    autoflush=False,
    bind=engine,
    expire_on_commit=False
)

class Base(DeclarativeBase):
    pass

def get_db(): # tạo session để connect với dâtbase
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()
