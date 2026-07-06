from sqlalchemy import Column, Integer, String
from data import Base

class Shipment(Base):
    __tablename__ = 'shipments'

    id = Column(Integer, primary_key= True, autoincrement= True)
    code = Column(String(50), nullable= False)
    status = Column(String(50), nullable= False)

