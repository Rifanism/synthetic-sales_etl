import random as rd
from faker import Faker
from models import User, Transaction

fake = Faker()

def generate_users() -> User:
    user_data = User(
        id=f'USER-{rd.randint(100, 999)}',
        name=fake.name(),
        email=fake.email(),
        address=fake.address()
    )
    return user_data

def generate_transactions(user_id: str) -> Transaction:
    price = round(rd.uniform(10.0, 500.0), 2)
    transaction_data = Transaction(
        id=f'TR-{rd.randint(100, 999)}',
        user_id=user_id,
        product=fake.catch_phrase(),
        quantity=rd.randint(1, 10),
        price=price
    )
    return transaction_data