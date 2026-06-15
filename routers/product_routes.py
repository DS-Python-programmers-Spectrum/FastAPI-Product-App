from fastapi import APIRouter, Depends
from schemas import ProductCreate
from dependencies import get_current_user
from database import SessionLocalA, SessionLocalB
from models import ProductA, ProductB

router = APIRouter(prefix="/products")

def get_db(company: str):
    return SessionLocalA() if company == "A" else SessionLocalB()

def get_model(company: str):
    return ProductA if company == "A" else ProductB

@router.post("/add")
def add_product(product: ProductCreate, user=Depends(get_current_user)):
    db = get_db(user["company"])
    model = get_model(user["company"])

    new_product = model(name=product.name, price=product.price)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return {"message": "Product added", "company": user["company"]}


@router.get("/view")
def get_products(user=Depends(get_current_user)):
    db = get_db(user["company"])
    model = get_model(user["company"])

    return db.query(model).all()