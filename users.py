from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from .. import models, schemas

router = APIRouter(tags=["Users & Wallet"])

# Helper — get user or 404
def _get_user_or_404(db: Session, user_id: int) -> models.User:
    user = db.get(models.User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# Create user (helper for testing)
@router.post("/users", response_model=schemas.UserOut, summary="Create a new user")
def create_user(payload: schemas.UserCreate, db: Session = Depends(get_db)):
    # Unique email/phone enforcement
    if db.query(models.User).filter(models.User.email == payload.email).first():
        raise HTTPException(status_code=400, detail="Email already exists")
    if db.query(models.User).filter(models.User.phone == payload.phone).first():
        raise HTTPException(status_code=400, detail="Phone already exists")

    user = models.User(
        name=payload.name, email=payload.email, phone=payload.phone, wallet_balance=0.0
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

# 1) List Users API
@router.get("/users", response_model=List[schemas.UserOut], summary="List all users with balances & transactions")
def list_users(db: Session = Depends(get_db)):
    users = db.query(models.User).all()
    return users

# 2) Update Wallet API
@router.put("/users/{user_id}/wallet", summary="Credit/Debit a user's wallet")
def update_wallet(user_id: int, payload: schemas.WalletUpdate, db: Session = Depends(get_db)):
    user = _get_user_or_404(db, user_id)
    new_balance = user.wallet_balance + payload.amount
    if new_balance < 0:
        raise HTTPException(status_code=400, detail="Insufficient balance")

    user.wallet_balance = new_balance
    tx_type = "credit" if payload.amount >= 0 else "debit"
    tx = models.Transaction(user_id=user.id, amount=payload.amount, transaction_type=tx_type)
    db.add(tx)
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"message": "Wallet updated", "wallet_balance": user.wallet_balance}

# 3) Fetch Transactions API
@router.get("/users/{user_id}/transactions", response_model=List[schemas.TransactionOut], summary="Get a user's transactions")
def fetch_transactions(user_id: int, db: Session = Depends(get_db)):
    _get_user_or_404(db, user_id)
    txs = db.query(models.Transaction).filter(models.Transaction.user_id == user_id).order_by(models.Transaction.created_at.desc()).all()
    return txs
