import polars as pl
import os
import logging
from datetime import datetime

os.makedirs('data/processed', exist_ok=True)
os.makedirs('logs', exist_ok=True)
logging.basicConfig(
    filename=f'logs/transform_{datetime.now().strftime("%Y%m%d")}.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def transform():
    try:
        logging.info("Transforming data...")
        
        '''Read user and transaction data from raw parquet files'''
        df_user = pl.read_parquet("data/raw/users.parquet")
        df_transaction = pl.read_parquet("data/raw/transactions.parquet")
        
        df_user = df_user.rename({"id": "user_id"})
        df_transaction = df_transaction.rename({"id": "transaction_id"})
        
        '''Transform user and transaction data'''
        df_user = df_user.with_columns([
            pl.col('signup_date').str.to_datetime(),
            (pl.col('address').str.split(', ')).list.get(1).alias('city')
        ])
        df_transaction = df_transaction.with_columns([
            pl.col('timestamp').str.to_datetime(),
            (pl.col('quantity') * pl.col('price')).alias('total_amount')
        ])
        
        '''Fact & summary tables'''
        df_fact_sales = df_transaction.join(
            df_user.select(["user_id", "name", "email", "city"]),
            on="user_id",
            how="left"
        )
        
        df_user_summary = df_fact_sales.group_by("name").agg([
            pl.col("total_amount").sum().alias("total_spent"),
            pl.count("transaction_id").alias("transaction_count")
        ]).sort("total_spent", descending=True)
        
        df_city_summary = df_fact_sales.group_by('city').agg([
            pl.count('user_id').alias('total_user'),
            pl.count('transaction_id').alias('total_transaction'),
            pl.col('total_amount').sum().alias('total_spent')
        ]).sort('total_user', descending=True)
        
        df_fact_sales.write_parquet('data/processed/fact_sales.parquet')
        df_user_summary.write_parquet('data/processed/user_summary.parquet')
        df_city_summary.write_parquet('data/processed/city_summary.parquet')
        
        logging.info("Transform completed successfully")
        
    except Exception as e:
        logging.error(f"Error in transform: {e}")

if __name__ == "__main__":
    transform()