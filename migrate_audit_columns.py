import pymysql


def column_exists(cur, db_name: str, table: str, column: str) -> bool:
    cur.execute(
        """
        SELECT 1
        FROM information_schema.columns
        WHERE table_schema = %s
          AND table_name = %s
          AND column_name = %s
        LIMIT 1
        """,
        (db_name, table, column),
    )
    return cur.fetchone() is not None


conn = pymysql.connect(host="localhost", user="root", password="root", database="rural_bank")
cursor = conn.cursor()
db_name = "rural_bank"

column_specs = {
    "customer": [
        ("updated_at", "DATETIME NULL"),
        ("created_by", "VARCHAR(100) NULL"),
        ("updated_by", "VARCHAR(100) NULL"),
    ],
    "shares": [
        ("created_at", "DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP"),
        ("updated_at", "DATETIME NULL"),
        ("created_by", "VARCHAR(100) NULL"),
        ("updated_by", "VARCHAR(100) NULL"),
    ],
    "savings_account": [
        ("created_at", "DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP"),
        ("updated_at", "DATETIME NULL"),
        ("created_by", "VARCHAR(100) NULL"),
        ("updated_by", "VARCHAR(100) NULL"),
    ],
    "savings_transactions": [
        ("created_at", "DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP"),
        ("created_by", "VARCHAR(100) NULL"),
    ],
    "fixed_deposit": [
        ("created_at", "DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP"),
        ("updated_at", "DATETIME NULL"),
        ("created_by", "VARCHAR(100) NULL"),
        ("updated_by", "VARCHAR(100) NULL"),
    ],
    "loan": [
        ("created_at", "DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP"),
        ("updated_at", "DATETIME NULL"),
        ("created_by", "VARCHAR(100) NULL"),
        ("updated_by", "VARCHAR(100) NULL"),
    ],
    "loan_payments": [
        ("created_at", "DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP"),
        ("created_by", "VARCHAR(100) NULL"),
    ],
    "recurring_deposit": [
        ("created_at", "DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP"),
        ("updated_at", "DATETIME NULL"),
        ("created_by", "VARCHAR(100) NULL"),
        ("updated_by", "VARCHAR(100) NULL"),
    ],
    "daily_savings": [
        ("created_at", "DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP"),
        ("updated_at", "DATETIME NULL"),
        ("created_by", "VARCHAR(100) NULL"),
        ("updated_by", "VARCHAR(100) NULL"),
    ],
    "ledger_expense": [
        ("created_at", "DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP"),
        ("updated_at", "DATETIME NULL"),
        ("created_by", "VARCHAR(100) NULL"),
        ("updated_by", "VARCHAR(100) NULL"),
    ],
    "ledger_income": [
        ("created_at", "DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP"),
        ("updated_at", "DATETIME NULL"),
        ("created_by", "VARCHAR(100) NULL"),
        ("updated_by", "VARCHAR(100) NULL"),
    ],
}

for table_name, columns in column_specs.items():
    for col_name, col_def in columns:
        if not column_exists(cursor, db_name, table_name, col_name):
            sql = f"ALTER TABLE {table_name} ADD COLUMN {col_name} {col_def}"
            cursor.execute(sql)
            print(f"Added {table_name}.{col_name}")

conn.commit()
cursor.close()
conn.close()
print("Migration successful")
