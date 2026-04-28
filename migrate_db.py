"""
migrate_db.py
Run once to add new columns and create audit_log table.
Safe to re-run (uses ADD COLUMN IF NOT EXISTS).
"""
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

import pymysql
from config.config import settings

# Parse connection details from DATABASE_URL
# mysql+pymysql://user:pass@host:port/dbname
import re
m = re.match(r"mysql\+pymysql://([^:]+):([^@]*)@([^:/]+):?(\d*)/(.+)", settings.db_url)
if not m:
    raise ValueError(f"Cannot parse db_url: {settings.db_url}")

db_user, db_pass, db_host, db_port, db_name = m.groups()
db_port = int(db_port) if db_port else 3306

conn = pymysql.connect(host=db_host, user=db_user, password=db_pass, database=db_name, port=db_port)
cursor = conn.cursor()

alters = [
    # customer
    "ALTER TABLE customer ADD COLUMN IF NOT EXISTS updated_at DATETIME NULL",
    "ALTER TABLE customer ADD COLUMN IF NOT EXISTS created_by VARCHAR(100) NULL",
    "ALTER TABLE customer ADD COLUMN IF NOT EXISTS updated_by VARCHAR(100) NULL",
    # shares
    "ALTER TABLE shares ADD COLUMN IF NOT EXISTS created_at DATETIME NOT NULL DEFAULT NOW()",
    "ALTER TABLE shares ADD COLUMN IF NOT EXISTS updated_at DATETIME NULL",
    "ALTER TABLE shares ADD COLUMN IF NOT EXISTS created_by VARCHAR(100) NULL",
    "ALTER TABLE shares ADD COLUMN IF NOT EXISTS updated_by VARCHAR(100) NULL",
    # savings_account
    "ALTER TABLE savings_account ADD COLUMN IF NOT EXISTS created_at DATETIME NOT NULL DEFAULT NOW()",
    "ALTER TABLE savings_account ADD COLUMN IF NOT EXISTS updated_at DATETIME NULL",
    "ALTER TABLE savings_account ADD COLUMN IF NOT EXISTS created_by VARCHAR(100) NULL",
    "ALTER TABLE savings_account ADD COLUMN IF NOT EXISTS updated_by VARCHAR(100) NULL",
    # savings_transactions
    "ALTER TABLE savings_transactions ADD COLUMN IF NOT EXISTS created_at DATETIME NOT NULL DEFAULT NOW()",
    "ALTER TABLE savings_transactions ADD COLUMN IF NOT EXISTS created_by VARCHAR(100) NULL",
    # fixed_deposit
    "ALTER TABLE fixed_deposit ADD COLUMN IF NOT EXISTS created_at DATETIME NOT NULL DEFAULT NOW()",
    "ALTER TABLE fixed_deposit ADD COLUMN IF NOT EXISTS updated_at DATETIME NULL",
    "ALTER TABLE fixed_deposit ADD COLUMN IF NOT EXISTS created_by VARCHAR(100) NULL",
    "ALTER TABLE fixed_deposit ADD COLUMN IF NOT EXISTS updated_by VARCHAR(100) NULL",
    # loan
    "ALTER TABLE loan ADD COLUMN IF NOT EXISTS created_at DATETIME NOT NULL DEFAULT NOW()",
    "ALTER TABLE loan ADD COLUMN IF NOT EXISTS updated_at DATETIME NULL",
    "ALTER TABLE loan ADD COLUMN IF NOT EXISTS created_by VARCHAR(100) NULL",
    "ALTER TABLE loan ADD COLUMN IF NOT EXISTS updated_by VARCHAR(100) NULL",
    # loan_payments
    "ALTER TABLE loan_payments ADD COLUMN IF NOT EXISTS created_at DATETIME NOT NULL DEFAULT NOW()",
    "ALTER TABLE loan_payments ADD COLUMN IF NOT EXISTS created_by VARCHAR(100) NULL",
    # recurring_deposit
    "ALTER TABLE recurring_deposit ADD COLUMN IF NOT EXISTS created_at DATETIME NOT NULL DEFAULT NOW()",
    "ALTER TABLE recurring_deposit ADD COLUMN IF NOT EXISTS updated_at DATETIME NULL",
    "ALTER TABLE recurring_deposit ADD COLUMN IF NOT EXISTS created_by VARCHAR(100) NULL",
    "ALTER TABLE recurring_deposit ADD COLUMN IF NOT EXISTS updated_by VARCHAR(100) NULL",
    # daily_savings
    "ALTER TABLE daily_savings ADD COLUMN IF NOT EXISTS created_at DATETIME NOT NULL DEFAULT NOW()",
    "ALTER TABLE daily_savings ADD COLUMN IF NOT EXISTS updated_at DATETIME NULL",
    "ALTER TABLE daily_savings ADD COLUMN IF NOT EXISTS created_by VARCHAR(100) NULL",
    "ALTER TABLE daily_savings ADD COLUMN IF NOT EXISTS updated_by VARCHAR(100) NULL",
    # ledger_expense
    "ALTER TABLE ledger_expense ADD COLUMN IF NOT EXISTS created_at DATETIME NOT NULL DEFAULT NOW()",
    "ALTER TABLE ledger_expense ADD COLUMN IF NOT EXISTS updated_at DATETIME NULL",
    "ALTER TABLE ledger_expense ADD COLUMN IF NOT EXISTS created_by VARCHAR(100) NULL",
    "ALTER TABLE ledger_expense ADD COLUMN IF NOT EXISTS updated_by VARCHAR(100) NULL",
    # ledger_income
    "ALTER TABLE ledger_income ADD COLUMN IF NOT EXISTS created_at DATETIME NOT NULL DEFAULT NOW()",
    "ALTER TABLE ledger_income ADD COLUMN IF NOT EXISTS updated_at DATETIME NULL",
    "ALTER TABLE ledger_income ADD COLUMN IF NOT EXISTS created_by VARCHAR(100) NULL",
    "ALTER TABLE ledger_income ADD COLUMN IF NOT EXISTS updated_by VARCHAR(100) NULL",
]

for sql in alters:
    try:
        cursor.execute(sql)
        print(f"  OK : {sql[:70]}")
    except Exception as ex:
        print(f"SKIP: {ex}")

conn.commit()

# Create audit_log via SQLAlchemy (handles IF NOT EXISTS automatically)
from database.db import init_db
init_db()
print("audit_log table ensured via ORM create_all.")

cursor.close()
conn.close()
print("\nMigration complete.")
