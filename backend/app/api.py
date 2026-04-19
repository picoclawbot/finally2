"""
API routes for FinAlly
"""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from typing import List
import json

from app import models, schemas
from app.database import get_db

router = APIRouter()

# Security
security = HTTPBearer()

# Mock authentication for now (since no login/signup as per spec)
def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    # In a real app, we would validate the token here
    # For now, we'll return a mock user
    return {"id": 1, "username": "demo_user"}

# Portfolio endpoints
@router.get("/portfolio", response_model=schemas.Portfolio)
def get_portfolio(current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    portfolio = db.query(models.Portfolio).filter(models.Portfolio.user_id == current_user["id"]).first()
    if not portfolio:
        # Create a default portfolio if it doesn't exist
        portfolio = models.Portfolio(user_id=current_user["id"], cash_balance=10000.0, total_value=10000.0)
        db.add(portfolio)
        db.commit()
        db.refresh(portfolio)
    return portfolio

@router.get("/positions", response_model=List[schemas.Position])
def get_positions(current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    portfolio = db.query(models.Portfolio).filter(models.Portfolio.user_id == current_user["id"]).first()
    if not portfolio:
        return []
    positions = db.query(models.Position).filter(models.Position.portfolio_id == portfolio.id).all()
    return positions

# Watchlist endpoints
@router.get("/watchlist", response_model=List[schemas.WatchlistItem])
def get_watchlist(current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    watchlist_items = db.query(models.WatchlistItem).filter(models.WatchlistItem.user_id == current_user["id"]).all()
    return watchlist_items

@router.post("/watchlist", response_model=schemas.WatchlistItem)
def add_to_watchlist(watchlist_item: schemas.WatchlistItemCreate, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    db_watchlist_item = models.WatchlistItem(**watchlist_item.dict(), user_id=current_user["id"])
    db.add(db_watchlist_item)
    db.commit()
    db.refresh(db_watchlist_item)
    return db_watchlist_item

@router.delete("/watchlist/{item_id}")
def remove_from_watchlist(item_id: int, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    watchlist_item = db.query(models.WatchlistItem).filter(
        models.WatchlistItem.id == item_id,
        models.WatchlistItem.user_id == current_user["id"]
    ).first()
    if not watchlist_item:
        raise HTTPException(status_code=404, detail="Watchlist item not found")
    db.delete(watchlist_item)
    db.commit()
    return {"message": "Watchlist item removed"}

# Trade endpoints
@router.post("/trade", response_model=schemas.Trade)
def create_trade(trade: schemas.TradeCreate, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    # In a real app, we would validate the trade, update portfolio, etc.
    # For now, we'll just record the trade
    db_trade = models.Trade(**trade.dict(), user_id=current_user["id"])
    db.add(db_trade)
    db.commit()
    db.refresh(db_trade)
    return db_trade

# Market data endpoint (for SSE, we'll have a separate route)
@router.get("/market-data/{ticker}", response_model=schemas.MarketData)
def get_market_data(ticker: str, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    market_data = db.query(models.MarketData).filter(models.MarketData.ticker == ticker).order_by(models.MarketData.timestamp.desc()).first()
    if not market_data:
        # Return default data if none exists
        return schemas.MarketData(ticker=ticker, price=100.0, change=0.0, change_percent=0.0, volume=0)
    return market_data

# AI chat endpoint
@router.post("/chat")
async def chat_with_ai(message: dict, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    # This would integrate with LiteLLM to get AI response
    # For now, we'll return a mock response
    user_message = message.get("message", "")
    return {
        "response": f"I received your message: '{user_message}'. I'm the FinAlly AI assistant. I can help you analyze your portfolio, execute trades, and manage your watchlist.",
        "actions": []  # In a real implementation, this would contain suggested actions
    }
