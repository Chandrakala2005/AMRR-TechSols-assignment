"""Seed a couple of users for quick testing.
Run: python -m app.seed
"""
from .database import SessionLocal, engine, Base
from .models import User

def run():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        # Only add if table empty
        if db.query(User).count() == 0:
            db.add_all([
                User(name="Alice", email="alice@example.com", phone="9876543210", wallet_balance=1000.0),
                User(name="Bob", email="bob@example.com", phone="9876501234", wallet_balance=250.0),
            ])
            db.commit()
            print("Seeded: Alice, Bob")
        else:
            print("Users already present; skipping.")
    finally:
        db.close()

if __name__ == "__main__":
    run()
