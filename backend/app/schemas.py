"""
Pydantic schemas for FinAlly API
"""

from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# User schemas
class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

# Portfolio schemas
class PortfolioBase(BaseModel):
    cash_balance: float
    total_value: float

class PortfolioCreate(PortfolioBase):
    user_id: int

class Portfolio(PortfolioBase):
    id: int
    user_id: int
    updated_at: datetime
    
    class Config:
        from_attributes = True

# Position schemas
class PositionBase(BaseModel):
    ticker: str
    quantity: float
    average_cost: float
    current_price: float
    unrealized_pnl: float

class PositionCreate(PositionBase):
    portfolio_id: int

class Position(PositionBase):
    id: int
    portfolio_id: int
    updated_at: datetime
    
    class Config:
        from_attributes = True

# Watchlist schemas
class WatchlistItemBase(BaseModel):
    ticker: str

class WatchlistItemCreate(WatchlistItemBase):
    pass

class WatchlistItem(WatchlistItemBase):
    id: int
    user_id: int
    added_at: datetime
    
    class Config:
        from_attributes = True

# Trade schemas
class TradeBase(BaseModel):
    ticker: str
    action: str  # "buy" or "sell"
    quantity: float
    price: float

class TradeCreate(TradeBase):
    pass

class Trade(TradeBase):
    id: int
    user_id: int
    timestamp: datetime
    
    class Config:
        from_attributes = True

# Market data schemas
class MarketDataBase(BaseModel):
    ticker: str
    price: float
    change: float
    change_percent: float
    volume: int

class MarketDataCreate(MarketDataBase):
    pass

class MarketData(MarketDataBase):
    id: int
    timestamp: datetime
    
    class Config:
        from_attributes = True

# AI Chat schemas
class ChatMessage(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str
    actions: List[dict] = []
