from fastapi import FastAPI
from .database import engine, Base
from .routers import users

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Wallet API",
    description="Simple wallet service with users, balances, and transactions.",
    version="1.0.0",
)

app.include_router(users.router, prefix="")
