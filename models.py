from sqlalchemy import Column, Integer, String
from database import BaseA, BaseB

class ProductA(BaseA):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    price = Column(Integer)

class ProductB(BaseB):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    price = Column(Integer)