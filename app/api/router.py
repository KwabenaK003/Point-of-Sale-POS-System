from fastapi import APIRouter
from app.api.routes import user, product, transaction
from app.api.routes import auth

api_router = APIRouter()
api_router.include_router(user.router)
api_router.include_router(product.router)
api_router.include_router(transaction.router)
api_router.include_router(auth.router)