import random as rd
from faker import Faker
from models import User, Transaction

fake = Faker()

def generate_users(n: int):
    users = []
    for _ in range(n):
        user_data = User(
            id=f'USER-{rd.randint(100, 999)}',
            name=fake.name(),
            email=fake.email(),
            address=fake.address().replace('\n', ', '),
            signup_date=fake.date_time_this_decade(),
        )
        users.append(user_data.model_dump())
    return users

def generate_transactions(users, n: int):
    transactions = []
    for _ in range(n):
        user = rd.choice(users)
        transaction_data = Transaction(
            id=f'TR-{rd.randint(100, 999)}',
            user_id=user['id'],
            product=fake.catch_phrase(),
            quantity=rd.randint(1, 10),
            price=round(rd.uniform(10.0, 500.0), 2),
            timestamp=fake.date_time_this_month()
        )
        transactions.append(transaction_data.model_dump())
    return transactions