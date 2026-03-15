from pydantic import BaseModel, Field, EmailStr
from uuid import uuid4
from datetime import datetime

class User(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    name: str
    email: EmailStr
    address: str
    signup_date: datetime

class Transaction(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    user_id: str
    product: str
    quantity: int = Field(gt=0)
    price: float = Field(gt=0.0)
    timestamp: datetime = Field(default_factory=datetime.now)