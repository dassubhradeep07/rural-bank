# 🏛️ Rural Bank Application - Complete Setup & Testing Guide

## ✅ Quick Status Check

**Database:** ✅ Seeded with sample data  
**Backend:** Ready to start  
**Frontend:** Ready to start  
**Users:** 4 pre-created roles with permissions  
**Customers:** 5 with complete data (shares, loans, savings, etc.)

---

## 🚀 Start the Application

### Step 1: Start Backend
```bash
cd c:\Users\SUBHRADEEP\rural_bank_app\backend
python app.py
```

Expected output:
```
Database tables ensured.
Bootstrap complete.
Running on http://127.0.0.1:5000
```

### Step 2: Start Frontend (New Terminal)
```bash
cd c:\Users\SUBHRADEEP\rural_bank_app\frontend
python -m streamlit run streamlit_app.py --server.port 8501
```

Expected output:
```
You can now view your Streamlit app in your browser
Local URL: http://127.0.0.1:8501
```

### Step 3: Open Browser
- Frontend: http://127.0.0.1:8501
- Backend API: http://127.0.0.1:5000/api/health

---

## 👥 Login Credentials

| Role | Username | Password | Modules |
|------|----------|----------|---------|
| **Admin** | `admin` | `admin@123` | All (Customer, Savings, Loan, FD, RD, Daily, Reports) |
| **Customer Officer** | `customer_officer` | `cust@123` | Customer, Savings, Daily Saving, Reports |
| **Credit Officer** | `credit_officer` | `credit@123` | Loan, Fixed Deposit, Recurring, Reports |
| **Senior Officer** | `senior_officer` | `senior@123` | All modules |

**Recommended for Testing:** Use `admin` account for full access

---

## 📊 Sample Data Included

### 5 Customers Pre-loaded
```
1. Rajesh Kumar (Phone: 9876543210)
2. Priya Sharma (Phone: 9876543211)
3. Amit Patel (Phone: 9876543212)
4. Neha Singh (Phone: 9876543213)
5. Vikram Yadav (Phone: 9876543214)
```

### Each Customer Has:
- ✅ Shares (30-100 shares)
- ✅ Savings Account (₹8,500 - ₹50,000)
- ✅ Savings Transactions (deposits/withdrawals)
- ✅ Fixed Deposits (₹20,000 - ₹100,000)
- ✅ Active Loans (₹30,000 - ₹200,000)
- ✅ Loan Payments (with samples)
- ✅ Recurring Deposits
- ✅ Daily Savings Plan

### Ledger Entries
- 4 Expense categories
- 5 Income categories
- Pre-calculated totals for reports

---

## 🧪 Testing Each Feature

### 1. CUSTOMER MODULE
**Path:** Login → Customer

**Available Tabs:**
1. **Register New Customer**
   - Fill: Full Name, Address, Phone, KYC ID
   - Upload: KYC Document (PDF/JPG)
   - Click: "Register Customer"

2. **Customer List**
   - Click: "Load Customer List"
   - See: All 5 customers displayed

3. **Share Management**
   - Select: Customer from dropdown
   - Enter: Share count & value
   - Click: "Allocate Shares"
   - View: Share ledger

---

### 2. SAVINGS ACCOUNT MODULE
**Path:** Login → Savings Account

**Available Tabs:**
1. **Open New Account**
   - Select: Customer
   - Click: "Open Savings Account"

2. **Deposit / Withdraw**
   - Select: Savings Account
   - See: Current Balance
   - Select: Transaction Type (deposit/withdraw)
   - Enter: Amount
   - Choose: Date
   - Click: "Post Transaction"

3. **View All Accounts**
   - Click: "Load All Accounts"
   - See: DataFrame with all accounts & balances

---

### 3. FIXED DEPOSIT MODULE
**Path:** Login → Fixed Deposit

**Form:**
- Select: Customer from dropdown
- Enter: Principal (₹)
- Enter: Annual Interest Rate (%)
- Enter: Tenure (Months)
- Choose: Start Date
- Click: "Create Fixed Deposit"
- See: Calculated Maturity Amount

**Example Data:**
```
Principal: ₹50,000
Rate: 7.5%
Tenure: 12 months
Maturity: ₹53,750
```

---

### 4. LOAN MODULE
**Path:** Login → Loan

**Tab 1: Create New Loan**
- Select: Customer
- Enter: Principal (₹)
- Enter: Interest Rate (%)
- Enter: Penalty Rate (%)
- Enter: Tenure (Months)
- Click: "Create Loan"
- See: Calculated Monthly EMI

**Tab 2: Record Loan Payment**
- Select: Loan from dropdown
- See: Loan Principal & Status
- Enter: Amount Paid (₹)
- Checkbox: "This is a late payment" (if applicable)
- Click: "Record Payment"
- See: Penalty & Total Collected

---

### 5. RECURRING DEPOSIT MODULE
**Path:** Login → Recurring Deposit

**Form:**
- Select: Customer
- Enter: Monthly Amount (₹)
- Enter: Tenure (Months)
- Enter: Interest Rate (%)
- Click: "Create Recurring Deposit"

**Example:**
```
Monthly: ₹2,000
Tenure: 12 months
Rate: 6.5%
```

---

### 6. DAILY SAVING MODULE
**Path:** Login → Daily Saving

**Form:**
- Select: Customer
- Enter: Daily Amount (₹)
- Click: "Set Up Daily Saving"

**Example:**
```
Daily Amount: ₹50
Annual Target: ₹18,250 (50 × 365 days)
```

---

### 7. REPORTS MODULE
**Path:** Login → Reports

**Report 1: Profit & Loss**
- Shows: Total Income, Total Expense, Net Profit/Loss

**Report 2: Balance Sheet**
- Assets: Cash/Savings, Fixed Deposits, Loans Outstanding
- Liabilities: Shares, Daily Savings
- Equity: Calculated difference

**Report 3: Income & Expense**
- Income breakdown by category
- Expense breakdown by category
- Detailed transactions in DataFrames

---

## 🔍 Verification Queries

### Check if data is loaded
```sql
SELECT COUNT(*) as total_customers FROM customer;
-- Expected: 5
```

### View all customers
```sql
SELECT id, name, phone, kyc_id FROM customer;
```

### Check savings balances
```sql
SELECT c.name, sa.balance 
FROM savings_account sa
JOIN customer c ON c.id = sa.customer_id;
```

### View active loans
```sql
SELECT c.name, l.principal, l.status 
FROM loan l
JOIN customer c ON c.id = l.customer_id;
```

### Verify audit trail
```sql
SELECT table_name, action, changed_by, changed_at 
FROM audit_log 
ORDER BY changed_at DESC LIMIT 20;
```

---

## 🛠️ Troubleshooting

### Issue: "No customers found" message

**Solution 1:** Restart backend
```bash
cd backend
python app.py
```

**Solution 2:** Run seed script manually
```bash
python seed_data.py
```

**Solution 3:** Check database connection
```sql
SELECT COUNT(*) FROM customer;
-- Should return: 5
```

---

### Issue: Port 8501 already in use

**Solution:**
```bash
# Kill process on port 8501
Get-NetTCPConnection -LocalPort 8501 | Stop-Process -Force

# Then restart frontend
python -m streamlit run streamlit_app.py --server.port 8501
```

---

### Issue: "No module named 'flask'" or similar

**Solution:** Install dependencies
```bash
cd c:\Users\SUBHRADEEP\rural_bank_app
pip install -r requirements.txt
```

---

### Issue: Module permissions error

**Solution:** Check user permissions in database
```sql
SELECT u.username, p.module_key 
FROM user_permissions p
JOIN users u ON u.id = p.user_id
ORDER BY u.username;
```

---

## 📋 Testing Checklist

### Data Entry ✅
- [ ] Add new customer (Register)
- [ ] Allocate shares
- [ ] Open savings account
- [ ] Deposit/Withdraw from savings
- [ ] Create fixed deposit
- [ ] Create new loan
- [ ] Record loan payment
- [ ] Create recurring deposit
- [ ] Set up daily saving

### Data Viewing ✅
- [ ] View customer list
- [ ] View all savings accounts
- [ ] View share ledger
- [ ] Check loan payments
- [ ] See account balances update

### Reports ✅
- [ ] Generate P&L Report
- [ ] Generate Balance Sheet
- [ ] Generate Income-Expense Report
- [ ] Verify math (interest, penalties, EMI)

### Audit & Logging ✅
- [ ] Check audit_log table has entries
- [ ] Verify created_by, updated_by fields
- [ ] Check timestamps are correct
- [ ] Query audit history via API

---

## 🔗 API Endpoints (For Testing)

```
Backend Base URL: http://127.0.0.1:5000

# Authentication
POST /api/auth/login

# Customers
GET  /api/customers
POST /api/customers
GET  /api/customers/reference

# Savings
POST /api/banking/savings/account
GET  /api/banking/savings/account-reference
POST /api/banking/savings/transaction
GET  /api/banking/savings/accounts

# Loans
POST /api/banking/loan
GET  /api/banking/loan-reference
POST /api/banking/loan/payment

# Reports
GET /api/reports/profit-loss
GET /api/reports/balance-sheet
GET /api/reports/income-expense

# Dashboard
GET /api/dashboard

# Audit
GET /api/audit?table=X&user=Y&limit=Z
```

---

## 📁 File Locations

| File | Purpose |
|------|---------|
| `backend/app.py` | Flask application entry point |
| `client/streamlit_app.py` | Streamlit frontend |
| `seed_data.py` | Standalone data seeding script |
| `sql/sample_data.sql` | SQL seeding script |
| `sql/TESTING_GUIDE.md` | Detailed testing documentation |
| `models/models.py` | ORM models (SQLAlchemy) |
| `config/config.py` | Configuration settings |

---

## 🎯 Next Steps

1. **Start Backend:** `cd backend && python app.py`
2. **Start Frontend:** `cd frontend && python -m streamlit run streamlit_app.py`
3. **Login:** Use `admin` / `admin@123`
4. **Test Each Module:** Click through all sections
5. **Generate Reports:** Verify calculations
6. **Check Audit Trail:** View `audit_log` table
7. **Add New Data:** Create new customers/loans/deposits

---

## 📞 Support

**Database:** MySQL (localhost:3306, database: `rural_bank`)  
**Backend:** Flask (127.0.0.1:5000)  
**Frontend:** Streamlit (127.0.0.1:8501)  

**For Issues:** Check browser console (F12) and backend terminal for error messages

---

**Last Updated:** 2025-03-29  
**Version:** 1.0  
**Status:** ✅ Ready for Testing
