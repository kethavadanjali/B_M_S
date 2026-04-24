from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional
from datetime import datetime

# User Schemas
class UserBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="The full name of the user")
    email: EmailStr = Field(..., description="The unique email address of the user")

class UserCreate(UserBase):
    password: str = Field(..., min_length=8, description="Password must be at least 8 characters long")

class UserResponse(UserBase):
    id: int
    balance: float

    class Config:
        from_attributes = True

# Login Schema
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str
    user_id: int

class TokenData(BaseModel):
    email: Optional[str] = None

# Transaction Schemas
class TransactionBase(BaseModel):
    amount: float = Field(..., gt=0, description="The transaction amount must be greater than zero")

class TransactionCreate(TransactionBase):
    user_id: int

class TransactionResponse(TransactionBase):
    id: int
    user_id: int
    type: str
    timestamp: datetime

    class Config:
        from_attributes = True

# Balance Response
class BalanceResponse(BaseModel):
    user_id: int
    balance: float
