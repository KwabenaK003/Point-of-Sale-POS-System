from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionCreate, TransactionRead
from app.database.session import SessionLocal
from app.models.product import Product
from app.core.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/transactions", tags=["Transactions"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=TransactionRead)
def create_transaction(
    transaction: TransactionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    product = db.query(Product).filter(Product.id == transaction.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if product.stock < transaction.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    total_price = product.price * transaction.quantity
    product.stock -= transaction.quantity

    db_transaction = Transaction(
        user_id=current_user.id,
        total_amount=total_price
    )

    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)

    return db_transaction