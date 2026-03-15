# 🚀 Simple Sales ETL Pipeline (No-Pandas Edition)

A lightweight and high-performance Data Engineering mini-project that simulates an e-commerce data flow. This project leverages Python, Faker, and Pydantic for data generation and validation, and Polars for lightning-fast data processing.

## 🌟 Key Features

- Lightning Fast: Powered by Polars for multi-threaded, vectorized data manipulation.

- Schema-First Design: Pydantic v2 ensures every generated record is type-safe and valid.

- Columnar Storage: Utilizes Apache Parquet for intermediate data, ensuring high compression and fast I/O.

- Native Database Loading: Uses the ADBC (Arrow Database Connectivity) driver for direct, high-speed transfers from Polars to SQLite.

- Medallion Architecture: Follows a clear Raw → Processed → Warehouse data flow.

## 🛠️ Tech Stack

- Language: Python 3.12
- Data Generation: Faker
- Data Validation: Pydantic v2
- Data Processing: Polars
- Columnar Storage: Apache Parquet
- Storage: Apache Parquet
- Database: SQLite

## 📂 Project Structure

```bash
.
├── data/
│   ├── raw/
│   ├── processed/
│   └── warehouse.db
├── logs/
├── src/
│   ├── models.py
│   ├── generator.py
│   ├── extract.py
│   ├── transform.py
│   └── load.py
├── main.py
└── requirements.txt
```

## ⚙️ Usage

### Environment Setup & Installation
```bash
git clone https://github.com/Rifanism/synthetic-sales_etl.git
pip install -r requirements.txt
```

### Running the ETL
```bash
python main.py
```
