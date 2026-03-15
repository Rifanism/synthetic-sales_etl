from src.extract import pipeline
from src.transform import transform
from src.load import load

def main():
    print("--- 🚀 Starting ETL Pipeline ---")
    
    # Step 1: Extract
    pipeline()
    
    # Step 2: Transform
    transform()
    
    # Step 3: Load
    load()
    
    print("--- ✨ ETL Pipeline Finished Successfully ---")

if __name__ == "__main__":
    main()