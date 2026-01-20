from pydantic import BaseModel
from datetime import datetime

class TransactionCreate(BaseModel):
    product_id: int
    quantity: int

class TransactionRead(BaseModel):
    id: int
    user_id: int
    total_amount: float
    timestamp: datetime

    class Config:
        # orm_mode = True
        from_attribute = True
