from fastapi import FastAPI
from database import BaseA, BaseB, engine_a, engine_b
from routers import auth_routes, product_routes

app = FastAPI(title="Multi-Company Secure API")

BaseA.metadata.create_all(bind=engine_a)
BaseB.metadata.create_all(bind=engine_b)

app.include_router(auth_routes.router)
app.include_router(product_routes.router)