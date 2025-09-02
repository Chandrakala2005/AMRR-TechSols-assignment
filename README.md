# FastAPI Wallet Assignment

A minimal, production-style FastAPI service that manages users and their wallet balances.

## APIs
- **GET /users** — List all users with name, email, phone, and wallet balance.
- **PUT /users/{user_id}/wallet** — Update a user's wallet by passing JSON `{ "amount": <number> }`. Positive = credit, negative = debit (no overdraft).
- **GET /users/{user_id}/transactions** — List all wallet transactions for a user.
- **POST /users** — (helper) Create a new user for testing.

## Quickstart (Windows/macOS/Linux)
```bash
# 1) Create & activate a virtual environment (recommended)
python -m venv venv
# Windows (CMD)
venv\Scripts\activate.bat
# Windows (PowerShell)
.\venv\Scripts\Activate.ps1
# macOS/Linux
source venv/bin/activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) (Optional) seed a few users
python -m app.seed

# 4) Run the server
uvicorn app.main:app --reload

# Open Swagger UI:
# http://127.0.0.1:8000/docs
```

### Notes
- The database is a local SQLite file `wallet.db` created in the project root.
- If PowerShell blocks activation, run: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` once in that PowerShell window, then activate again.
