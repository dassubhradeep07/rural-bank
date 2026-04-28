#!/usr/bin/env python3
"""
Rural Bank - Standalone Data Seeding Script
Run this to populate the database with sample data
"""

import os
import sys
from datetime import date, datetime

# Add project root to path
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from config.config import settings
from database.db import SessionLocal, init_db
from models.models import (
    Customer, Share, SavingsAccount, SavingsTransaction, FixedDeposit,
    Loan, LoanPayment, RecurringDeposit, DailySaving,
    LedgerExpense, LedgerIncome, User, UserPermission
)


def create_users(session):
    """Create default users with permissions"""
    print("Creating users...")
    
    users_data = {
        "admin": {
            "password": "admin@123",
            "permissions": ["customer", "savings", "loan", "fixed_deposit", "recurring", "daily_saving", "reports"],
        },
        "customer_officer": {
            "password": "cust@123",
            "permissions": ["customer", "savings", "daily_saving", "reports"],
        },
        "credit_officer": {
            "password": "credit@123",
            "permissions": ["loan", "fixed_deposit", "recurring", "reports"],
        },
        "senior_officer": {
            "password": "senior@123",
            "permissions": ["customer", "savings", "loan", "fixed_deposit", "recurring", "daily_saving", "reports"],
        },
    }
    
    for username, data in users_data.items():
        user = session.query(User).filter_by(username=username).first()
        if not user:
            user = User(username=username, password=data["password"])
            session.add(user)
            session.flush()
        
        # Clear existing permissions
        session.query(UserPermission).filter_by(user_id=user.id).delete(synchronize_session=False)
        
        # Add new permissions
        for perm in data["permissions"]:
            session.add(UserPermission(user_id=user.id, module_key=perm))
    
    session.commit()
    print("  ✅ 4 users created with permissions")


def seed_all_data(session):
    """Seed complete sample data"""
    
    print("\n📊 RURAL BANK - DATA SEEDING\n")
    print("=" * 50)
    
    # Check if data exists
    if session.query(Customer).count() > 0:
        print("⚠️  Data already exists in database!")
        return
    
    # Initialize database schema
    print("Creating database tables...")
    init_db()
    print("  ✅ Database schema ready\n")
    
    # Create users first
    create_users(session)
    
    # ========================
    # 1. CREATE CUSTOMERS
    # ========================
    print("Creating customers...")
    customers = [
        Customer(
            name="Rajesh Kumar",
            address="123 Main Street, Village A, District B",
            phone="9876543210",
            kyc_id="AADHAR-001",
            kyc_document_path="/uploads/kyc_rajesh.pdf",
            created_by="system",
            created_at=datetime.utcnow()
        ),
        Customer(
            name="Priya Sharma",
            address="456 Oak Lane, Village C, District D",
            phone="9876543211",
            kyc_id="AADHAR-002",
            kyc_document_path="/uploads/kyc_priya.pdf",
            created_by="system",
            created_at=datetime.utcnow()
        ),
        Customer(
            name="Amit Patel",
            address="789 Elm Street, Village E, District F",
            phone="9876543212",
            kyc_id="AADHAR-003",
            kyc_document_path="/uploads/kyc_amit.pdf",
            created_by="system",
            created_at=datetime.utcnow()
        ),
        Customer(
            name="Neha Singh",
            address="321 Pine Road, Village G, District H",
            phone="9876543213",
            kyc_id="AADHAR-004",
            kyc_document_path="/uploads/kyc_neha.pdf",
            created_by="system",
            created_at=datetime.utcnow()
        ),
        Customer(
            name="Vikram Yadav",
            address="654 Maple Avenue, Village I, District J",
            phone="9876543214",
            kyc_id="AADHAR-005",
            kyc_document_path="/uploads/kyc_vikram.pdf",
            created_by="system",
            created_at=datetime.utcnow()
        ),
    ]
    for c in customers:
        session.add(c)
    session.flush()
    print(f"  ✅ {len(customers)} customers created")
    
    customer_list = session.query(Customer).all()
    
    # ========================
    # 2. CREATE SHARES
    # ========================
    print("Creating shares...")
    shares = [
        Share(customer_id=customer_list[0].id, share_count=50, share_value=100.00,
              total_amount=5000.00, date=date(2025, 1, 15), created_by="system",
              created_at=datetime.utcnow()),
        Share(customer_id=customer_list[1].id, share_count=30, share_value=100.00,
              total_amount=3000.00, date=date(2025, 1, 20), created_by="system",
              created_at=datetime.utcnow()),
        Share(customer_id=customer_list[2].id, share_count=75, share_value=100.00,
              total_amount=7500.00, date=date(2025, 2, 1), created_by="system",
              created_at=datetime.utcnow()),
    ]
    for s in shares:
        session.add(s)
    print(f"  ✅ {len(shares)} share accounts created")
    
    # ========================
    # 3. CREATE SAVINGS ACCOUNTS
    # ========================
    print("Creating savings accounts...")
    savings_accounts = [
        SavingsAccount(customer_id=customer_list[0].id, balance=25000.50,
                      last_interest_date=date(2025, 3, 1), created_by="system",
                      created_at=datetime.utcnow()),
        SavingsAccount(customer_id=customer_list[1].id, balance=15000.00,
                      last_interest_date=date(2025, 3, 1), created_by="system",
                      created_at=datetime.utcnow()),
        SavingsAccount(customer_id=customer_list[2].id, balance=42300.75,
                      last_interest_date=date(2025, 3, 1), created_by="system",
                      created_at=datetime.utcnow()),
        SavingsAccount(customer_id=customer_list[3].id, balance=8500.00,
                      last_interest_date=date(2025, 2, 15), created_by="system",
                      created_at=datetime.utcnow()),
        SavingsAccount(customer_id=customer_list[4].id, balance=50000.00,
                      last_interest_date=None, created_by="system",
                      created_at=datetime.utcnow()),
    ]
    for sa in savings_accounts:
        session.add(sa)
    session.flush()
    print(f"  ✅ {len(savings_accounts)} savings accounts created")
    
    # ========================
    # 4. CREATE SAVINGS TRANSACTIONS
    # ========================
    print("Creating savings transactions...")
    transactions = [
        SavingsTransaction(account_id=savings_accounts[0].id, amount=5000.00,
                          type="deposit", date=date(2025, 1, 20), created_by="system",
                          created_at=datetime.utcnow()),
        SavingsTransaction(account_id=savings_accounts[0].id, amount=2000.00,
                          type="withdraw", date=date(2025, 2, 10), created_by="system",
                          created_at=datetime.utcnow()),
        SavingsTransaction(account_id=savings_accounts[0].id, amount=3000.50,
                          type="deposit", date=date(2025, 2, 28), created_by="system",
                          created_at=datetime.utcnow()),
        SavingsTransaction(account_id=savings_accounts[1].id, amount=3000.00,
                          type="deposit", date=date(2025, 1, 25), created_by="system",
                          created_at=datetime.utcnow()),
        SavingsTransaction(account_id=savings_accounts[1].id, amount=1000.00,
                          type="withdraw", date=date(2025, 2, 15), created_by="system",
                          created_at=datetime.utcnow()),
        SavingsTransaction(account_id=savings_accounts[2].id, amount=10000.00,
                          type="deposit", date=date(2025, 1, 30), created_by="system",
                          created_at=datetime.utcnow()),
        SavingsTransaction(account_id=savings_accounts[2].id, amount=5000.00,
                          type="withdraw", date=date(2025, 2, 5), created_by="system",
                          created_at=datetime.utcnow()),
        SavingsTransaction(account_id=savings_accounts[2].id, amount=8300.75,
                          type="deposit", date=date(2025, 2, 28), created_by="system",
                          created_at=datetime.utcnow()),
    ]
    for t in transactions:
        session.add(t)
    print(f"  ✅ {len(transactions)} transactions created")
    
    # ========================
    # 5. CREATE FIXED DEPOSITS
    # ========================
    print("Creating fixed deposits...")
    fds = [
        FixedDeposit(customer_id=customer_list[0].id, principal=50000.00, interest_rate=7.5,
                    tenure_months=12, start_date=date(2025, 1, 15),
                    maturity_date=date(2026, 1, 15), maturity_amount=53750.00,
                    created_by="system", created_at=datetime.utcnow()),
        FixedDeposit(customer_id=customer_list[1].id, principal=30000.00, interest_rate=8.0,
                    tenure_months=24, start_date=date(2025, 2, 1),
                    maturity_date=date(2027, 2, 1), maturity_amount=34800.00,
                    created_by="system", created_at=datetime.utcnow()),
        FixedDeposit(customer_id=customer_list[2].id, principal=100000.00, interest_rate=7.0,
                    tenure_months=36, start_date=date(2025, 1, 20),
                    maturity_date=date(2028, 1, 20), maturity_amount=121000.00,
                    created_by="system", created_at=datetime.utcnow()),
    ]
    for fd in fds:
        session.add(fd)
    print(f"  ✅ {len(fds)} fixed deposits created")
    
    # ========================
    # 6. CREATE LOANS
    # ========================
    print("Creating loans...")
    loans = [
        Loan(customer_id=customer_list[0].id, principal=100000.00, interest_rate=12.0,
            penalty_rate=2.0, tenure_months=24, start_date=date(2025, 1, 15),
            status="active", created_by="system", created_at=datetime.utcnow()),
        Loan(customer_id=customer_list[1].id, principal=50000.00, interest_rate=11.5,
            penalty_rate=1.5, tenure_months=12, start_date=date(2025, 2, 1),
            status="active", created_by="system", created_at=datetime.utcnow()),
        Loan(customer_id=customer_list[2].id, principal=150000.00, interest_rate=13.0,
            penalty_rate=2.5, tenure_months=36, start_date=date(2025, 1, 20),
            status="active", created_by="system", created_at=datetime.utcnow()),
    ]
    for loan in loans:
        session.add(loan)
    session.flush()
    print(f"  ✅ {len(loans)} loans created")
    
    # ========================
    # 7. CREATE LOAN PAYMENTS
    # ========================
    print("Creating loan payments...")
    payments = [
        LoanPayment(loan_id=loans[0].id, amount_paid=5000.00, date=date(2025, 2, 15),
                   is_late=False, created_by="system", created_at=datetime.utcnow()),
        LoanPayment(loan_id=loans[0].id, amount_paid=5000.00, date=date(2025, 3, 15),
                   is_late=False, created_by="system", created_at=datetime.utcnow()),
        LoanPayment(loan_id=loans[1].id, amount_paid=4500.00, date=date(2025, 3, 1),
                   is_late=False, created_by="system", created_at=datetime.utcnow()),
    ]
    for p in payments:
        session.add(p)
    print(f"  ✅ {len(payments)} loan payments created")
    
    # ========================
    # 8. CREATE RECURRING DEPOSITS
    # ========================
    print("Creating recurring deposits...")
    rds = [
        RecurringDeposit(customer_id=customer_list[0].id, monthly_amount=2000.00,
                        tenure=12, interest_rate=6.5, created_by="system",
                        created_at=datetime.utcnow()),
        RecurringDeposit(customer_id=customer_list[1].id, monthly_amount=1500.00,
                        tenure=24, interest_rate=6.0, created_by="system",
                        created_at=datetime.utcnow()),
        RecurringDeposit(customer_id=customer_list[2].id, monthly_amount=3000.00,
                        tenure=36, interest_rate=7.0, created_by="system",
                        created_at=datetime.utcnow()),
    ]
    for rd in rds:
        session.add(rd)
    print(f"  ✅ {len(rds)} recurring deposits created")
    
    # ========================
    # 9. CREATE DAILY SAVINGS
    # ========================
    print("Creating daily savings...")
    daily_savings = [
        DailySaving(customer_id=customer_list[0].id, daily_amount=50.00,
                   created_by="system", created_at=datetime.utcnow()),
        DailySaving(customer_id=customer_list[1].id, daily_amount=30.00,
                   created_by="system", created_at=datetime.utcnow()),
        DailySaving(customer_id=customer_list[2].id, daily_amount=100.00,
                   created_by="system", created_at=datetime.utcnow()),
        DailySaving(customer_id=customer_list[3].id, daily_amount=25.00,
                   created_by="system", created_at=datetime.utcnow()),
        DailySaving(customer_id=customer_list[4].id, daily_amount=75.00,
                   created_by="system", created_at=datetime.utcnow()),
    ]
    for ds in daily_savings:
        session.add(ds)
    print(f"  ✅ {len(daily_savings)} daily savings created")
    
    # ========================
    # 10. CREATE LEDGER ENTRIES
    # ========================
    print("Creating ledger entries...")
    expenses = [
        LedgerExpense(expense_head="Salary - Staff", amount=50000.00,
                     date=date(2025, 4, 5), created_by="system",
                     created_at=datetime.utcnow()),
        LedgerExpense(expense_head="Rent - Office", amount=5000.00,
                     date=date(2025, 7, 5), created_by="system",
                     created_at=datetime.utcnow()),
        LedgerExpense(expense_head="Utilities - Electricity", amount=2000.00,
                     date=date(2025, 10, 10), created_by="system",
                     created_at=datetime.utcnow()),
        LedgerExpense(expense_head="Office Supplies", amount=1500.00,
                     date=date(2026, 1, 12), created_by="system",
                     created_at=datetime.utcnow()),
        LedgerExpense(expense_head="Interest Paid on Fixed Deposits", amount=12000.00,
                     date=date(2025, 6, 30), created_by="system",
                 created_at=datetime.utcnow()),
        LedgerExpense(expense_head="Interest Paid on Recurring Deposits", amount=3500.00,
                     date=date(2025, 12, 31), created_by="system",
                 created_at=datetime.utcnow()),
    ]
    for e in expenses:
        session.add(e)
    
    incomes = [
        LedgerIncome(income_head="Interest from Loans", amount=45000.00,
                    date=date(2025, 6, 28), created_by="system",
                    created_at=datetime.utcnow()),
        LedgerIncome(income_head="Share Capital Premium", amount=500.00,
                    date=date(2025, 8, 1), created_by="system",
                    created_at=datetime.utcnow()),
        LedgerIncome(income_head="Service Charges", amount=1500.00,
                    date=date(2026, 2, 6), created_by="system",
                    created_at=datetime.utcnow()),
        LedgerIncome(income_head="Late Payment Fees", amount=2000.00,
                    date=date(2025, 11, 15), created_by="system",
                    created_at=datetime.utcnow()),
    ]
    for i in incomes:
        session.add(i)
    print(f"  ✅ {len(expenses)} expenses + {len(incomes)} incomes created")
    
    # Commit all changes
    session.commit()
    
    # Print summary
    print("\n" + "=" * 50)
    print("📈 DATA SEEDING SUMMARY:")
    print("=" * 50)
    print(f"  Users: {session.query(User).count()}")
    print(f"  Customers: {session.query(Customer).count()}")
    print(f"  Shares: {session.query(Share).count()}")
    print(f"  Savings Accounts: {session.query(SavingsAccount).count()}")
    print(f"  Transactions: {session.query(SavingsTransaction).count()}")
    print(f"  Fixed Deposits: {session.query(FixedDeposit).count()}")
    print(f"  Loans: {session.query(Loan).count()}")
    print(f"  Loan Payments: {session.query(LoanPayment).count()}")
    print(f"  Recurring Deposits: {session.query(RecurringDeposit).count()}")
    print(f"  Daily Savings: {session.query(DailySaving).count()}")
    print(f"  Ledger Expenses: {session.query(LedgerExpense).count()}")
    print(f"  Ledger Incomes: {session.query(LedgerIncome).count()}")
    print("=" * 50)
    print("\n✅ ALL DATA SEEDED SUCCESSFULLY!\n")
    print("Test Credentials:")
    print("  - admin / admin@123")
    print("  - customer_officer / cust@123")
    print("  - credit_officer / credit@123")
    print("  - senior_officer / senior@123")


if __name__ == "__main__":
    try:
        session = SessionLocal()
        seed_all_data(session)
        session.close()
        print("\n🎉 Ready for testing!\n")
    except Exception as e:
        print(f"\n❌ Error: {e}\n")
        import traceback
        traceback.print_exc()
        sys.exit(1)
