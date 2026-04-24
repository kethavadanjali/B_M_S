from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
import models

# Router definition with proper prefix and tags for Swagger UI
router = APIRouter(prefix="/transactions", tags=["Transactions"])
print("Transactions route loaded")

# Pydantic model for transaction requests (deposit/withdraw)
class TransactionRequest(BaseModel):
    user_id: int
    amount: float

@router.post("/deposit")
def deposit(request: TransactionRequest, db: Session = Depends(get_db)):
    """
    Deposit money into a user's account.
    """
    print(f"DEBUG: deposit called for user_id={request.user_id}, amount={request.amount}")
    
    user = db.query(models.User).filter(models.User.id == request.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if request.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")

    user.balance += request.amount
    
    new_transaction = models.Transaction(
        user_id=user.id,
        amount=request.amount,
        type="deposit"
    )
    db.add(new_transaction)
    db.commit()
    db.refresh(user)
    
    return {
        "message": f"Successfully deposited ${request.amount:.2f}",
        "updated_balance": user.balance
    }

@router.post("/withdraw")
def withdraw(request: TransactionRequest, db: Session = Depends(get_db)):
    """
    Withdraw money from a user's account.
    """
    print(f"DEBUG: withdraw called for user_id={request.user_id}, amount={request.amount}")
    
    user = db.query(models.User).filter(models.User.id == request.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if request.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")

    if user.balance < request.amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")

    user.balance -= request.amount
    
    new_transaction = models.Transaction(
        user_id=user.id,
        amount=request.amount,
        type="withdraw"
    )
    db.add(new_transaction)
    db.commit()
    db.refresh(user)
    
    return {
        "message": f"Successfully withdrew ${request.amount:.2f}",
        "updated_balance": user.balance
    }

@router.get("/balance")
def get_balance(user_id: int = Query(...), db: Session = Depends(get_db)):
    """
    Get the current balance for a specific user.
    """
    # Debug log to confirm the API is being called
    print(f"DEBUG: get_balance endpoint called with user_id={user_id}")
    
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return {
        "user_id": user.id,
        "balance": user.balance
    }
