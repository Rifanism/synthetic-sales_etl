from pydantic import BaseModel, Field
from uuid import UUID, uuid4

class User(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str
    email: str
    address: str

class Transaction(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    user_id: UUID
    product: str
    quantity: int
    price: float