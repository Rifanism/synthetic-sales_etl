import logging
import os
import polars as pl
from datetime import datetime
from src.generator import generate_transactions, generate_users

os.makedirs('data/raw', exist_ok=True)
os.makedirs('logs', exist_ok=True)

logging.basicConfig(
    filename=f'logs/extract_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log',
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def pipeline():
    try:
        logging.info('Starting extraction pipeline')
        
        users = generate_users(100)
        transactions = generate_transactions(users, 500)
        
        df_users = pl.DataFrame(users)
        df_transactions = pl.DataFrame(transactions)
        
        df_users.write_parquet('data/raw/users.parquet')
        df_transactions.write_parquet('data/raw/transactions.parquet')
        
        logging.info('Extraction completed successfully')
        
    except Exception as e:
        logging.error(f'Error in pipeline: {str(e)}')

if __name__ == '__main__':
    pipeline()
