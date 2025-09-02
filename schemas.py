from pydantic import BaseModel, EmailStr, Field
from typing import List
from datetime import datetime

class TransactionOut(BaseModel):
    id: int
    amount: float
    transaction_type: str
    created_at: datetime

    class Config:
        from_attributes = True

class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    wallet_balance: float
    transactions: List[TransactionOut] = []

    class Config:
        from_attributes = True

class UserCreate(BaseModel):
    name: str = Field(..., min_length=1)
    email: EmailStr
    phone: str = Field(..., min_length=5)

class WalletUpdate(BaseModel):
    amount: float
