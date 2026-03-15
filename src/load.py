import polars as pl
import os
import logging
from datetime import datetime
from sqlalchemy import create_engine

os.makedirs('data', exist_ok=True)
os.makedirs('logs', exist_ok=True)
logging.basicConfig(
    filename=f'logs/load_{datetime.now().strftime("%Y%m%d")}.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

DB_PATH = "data/warehouse.db"
ENGINE_URL = f"sqlite:///{DB_PATH}"

def load():
    try:
        logging.info("Loading data...")
        
        df_fact_sales = pl.read_parquet('data/processed/fact_sales.parquet')
        df_user_summary = pl.read_parquet('data/processed/user_summary.parquet')
        df_city_summary = pl.read_parquet('data/processed/city_summary.parquet')
        
        df_fact_sales.write_database(
            table_name="fact_sales",
            connection=ENGINE_URL,
            engine='adbc',
            if_table_exists="replace"
        )
        
        df_user_summary.write_database(
            table_name="user_summary",
            connection=ENGINE_URL,
            engine='adbc',
            if_table_exists="replace"
        )
        
        df_city_summary.write_database(
            table_name="city_summary",
            connection=ENGINE_URL,
            engine='adbc',
            if_table_exists="replace"
        )
        
        logging.info("Data loaded successfully")
    except Exception as e:
        logging.error(f"Error in load: {e}")