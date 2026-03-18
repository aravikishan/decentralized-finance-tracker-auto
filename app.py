from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import os

# Database setup
DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Models
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    asset = Column(String)
    amount = Column(Float)
    transaction_type = Column(String)
    date = Column(DateTime, default=datetime.utcnow)

class Asset(Base):
    __tablename__ = "assets"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    symbol = Column(String)
    current_price = Column(Float)

class Portfolio(Base):
    __tablename__ = "portfolios"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    assets = relationship("Asset", secondary="portfolio_assets")

class PortfolioAsset(Base):
    __tablename__ = "portfolio_assets"

    portfolio_id = Column(Integer, ForeignKey('portfolios.id'), primary_key=True)
    asset_id = Column(Integer, ForeignKey('assets.id'), primary_key=True)

# Create tables
Base.metadata.create_all(bind=engine)

# Seed data
def seed_data():
    db = SessionLocal()
    if not db.query(User).first():
        user = User(username="testuser", email="test@example.com", password_hash="hashedpassword")
        db.add(user)
        db.commit()
        db.refresh(user)

        asset = Asset(name="Bitcoin", symbol="BTC", current_price=50000.0)
        db.add(asset)
        db.commit()
        db.refresh(asset)

        transaction = Transaction(user_id=user.id, asset=asset.symbol, amount=1.0, transaction_type="buy")
        db.add(transaction)
        db.commit()

        portfolio = Portfolio(user_id=user.id)
        db.add(portfolio)
        db.commit()
        db.refresh(portfolio)

        portfolio_asset = PortfolioAsset(portfolio_id=portfolio.id, asset_id=asset.id)
        db.add(portfolio_asset)
        db.commit()

    db.close()

seed_data()

# FastAPI app
app = FastAPI()

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Routes
@app.get("/", response_class=HTMLResponse)
async def read_dashboard():
    with open("templates/dashboard.html") as f:
        return HTMLResponse(content=f.read())

@app.get("/portfolio", response_class=HTMLResponse)
async def read_portfolio():
    with open("templates/portfolio.html") as f:
        return HTMLResponse(content=f.read())

@app.get("/transactions", response_class=HTMLResponse)
async def read_transactions():
    with open("templates/transactions.html") as f:
        return HTMLResponse(content=f.read())

@app.get("/market", response_class=HTMLResponse)
async def read_market():
    with open("templates/market.html") as f:
        return HTMLResponse(content=f.read())

@app.get("/settings", response_class=HTMLResponse)
async def read_settings():
    with open("templates/settings.html") as f:
        return HTMLResponse(content=f.read())

@app.get("/api/users")
async def get_users():
    db = SessionLocal()
    users = db.query(User).all()
    db.close()
    return users

@app.post("/api/users")
async def create_user(username: str, email: str, password_hash: str):
    db = SessionLocal()
    user = User(username=username, email=email, password_hash=password_hash)
    db.add(user)
    db.commit()
    db.refresh(user)
    db.close()
    return user

@app.get("/api/transactions")
async def get_transactions():
    db = SessionLocal()
    transactions = db.query(Transaction).all()
    db.close()
    return transactions

@app.post("/api/transactions")
async def add_transaction(user_id: int, asset: str, amount: float, transaction_type: str):
    db = SessionLocal()
    transaction = Transaction(user_id=user_id, asset=asset, amount=amount, transaction_type=transaction_type)
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    db.close()
    return transaction

@app.get("/api/market-data")
async def get_market_data():
    db = SessionLocal()
    assets = db.query(Asset).all()
    db.close()
    return assets
