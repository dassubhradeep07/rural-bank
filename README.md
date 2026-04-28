# Rural Bank Intranet Application

Production-style single-machine banking system for LAN/intranet usage.

## Architecture

- Browser clients in LAN -> Streamlit UI (port 8501)
- Streamlit -> Flask REST API (port 5000)
- Flask -> MySQL (localhost)

## Tech Stack

- Frontend: Streamlit
- Backend: Flask
- ORM: SQLAlchemy
- DB Connector: pymysql
- Database: MySQL (local)

## Project Structure

```text
rural_bank_app/
  backend/
    app.py
    routes/
    services/
  frontend/
    streamlit_app.py
    pages/
  models/
  database/
    db.py
  config/
    config.py
  uploads/
  requirements.txt
  run_backend.bat
  run_frontend.bat
```

## Windows Setup

1. Install Python 3.10+
2. Install MySQL Server
3. Create database:

```sql
CREATE DATABASE rural_bank;
```

4. Open terminal in `rural_bank_app` and install dependencies:

```powershell
pip install -r requirements.txt
```

5. (Optional) Create `.env` from `.env.example` and adjust values.

## Default DB Connection

```text
mysql+pymysql://root:root@localhost:3306/rural_bank
```

## Run Order

1. Start MySQL service
2. Start backend:

```powershell
run_backend.bat
```

3. Start frontend:

```powershell
run_frontend.bat
```

4. Open from any LAN machine:

```text
http://<LOCAL_IP>:8501
```

## API Highlights

- Auth: `/api/auth/login`
- Customer onboarding with KYC upload: `/api/customers`
- Shares, Savings, FD, Loan, RD, Daily Saving: `/api/banking/*`
- Ledger: `/api/ledger/*`
- Reports: `/api/reports/*`

## Financial Year Convention

- Financial year is handled as April to March (FY).
- Quarterly reports follow:
  - Q1: Apr-Jun
  - Q2: Jul-Sep
  - Q3: Oct-Dec
  - Q4: Jan-Mar
- Yearly summaries in ledger use current FY window instead of calendar year.
- Professional balance sheet/report periods are continuous, so closing values carry forward into later periods when there is no new transaction.

## Documentation

- OpenAPI (Swagger) spec: `docs/openapi.yaml`
- Feature documentation: `docs/features-documentation.md`
- User manual: `docs/user-manual.md`

To view the OpenAPI file in Swagger UI:
1. Open https://editor.swagger.io/
2. Click File -> Import File
3. Select `docs/openapi.yaml`

## Security Notes (Intranet Level)

- Login required in Streamlit before access to modules
- KYC upload restricted to: pdf, jpg, jpeg, png
- Keep machine isolated from internet exposure

## Sample Credentials

- Username: `customer_officer`
- Password: `cust@123`
- Permissions: Customer, Savings Account, Daily Saving, Reports

- Username: `credit_officer`
- Password: `credit@123`
- Permissions: Loan, Recurring Deposit, Fixed Deposit, Reports

## Preloaded Sample Data

- One sample customer
- One sample income entry
- One sample expense entry

## Notes

- Backend starts with `threaded=True` to handle concurrent requests.
- Streamlit session state is used to keep user login session per browser connection.
