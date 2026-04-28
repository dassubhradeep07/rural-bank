"""
One-time data migration for ledger interest classification.

What it does:
- Moves wrongly classified interest rows from ledger_income to ledger_expense
- Normalizes expense head names for FD/RD/Savings/Daily Savings interest
- Disables incorrect income heads so they do not appear in UI dropdowns
"""

import os
import sys

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database.db import SessionLocal
from backend.services.ledger_service import ensure_default_ledger_heads, reconcile_interest_classification


def main() -> None:
    with SessionLocal() as session:
        ensure_default_ledger_heads(session)
        changes = reconcile_interest_classification(session)

    print("Interest classification migration completed.")
    print(changes)


if __name__ == "__main__":
    main()
