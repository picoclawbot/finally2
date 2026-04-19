"""
FinAlly - AI Trading Workstation Backend
Main FastAPI Application with SSE streaming
"""

import os
import asyncio
import json
import random
from datetime import datetime, timedelta
from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import our modules
from app import models, schemas, database, api
from app.database import engine, get_db, Base

# Create tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="FinAlly API",
    description="AI-Powered Trading Workstation Backend",
    version="0.1.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(api.router, prefix="/api")

# Mount static files (for serving frontend)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Market data simulation
class MarketDataSimulator:
    def __init__(self):
        self.prices = {}
        self.default_tickers = ["AAPL", "GOOGL", "MSFT", "TSLA", "AMZN", "META", "NVDA", "NFLX", "AMD", "INTC"]
        
        # Initialize prices
        for ticker in self.default_tickers:
            self.prices[ticker] = {
                "price": random.uniform(50, 500),
                "change": 0.0,
                "change_percent": 0.0,
                "volume": random.randint(1000000, 10000000)
            }
    
    def update_price(self, ticker: str):
        """Simulate price movement"""
        if ticker not in self.prices:
            self.prices[ticker] = {
                "price": random.uniform(50, 500),
                "change": 0.0,
                "change_percent": 0.0,
                "volume": random.randint(1000000, 10000000)
            }
        
        current = self.prices[ticker]
        # Random walk with slight upward bias
        change_percent = random.uniform(-0.02, 0.02)  # -2% to +2%
        new_price = current["price"] * (1 + change_percent)
        
        # Calculate change
        change = new_price - current["price"]
        change_percent = (change / current["price"]) * 100
        
        # Update
        self.prices[ticker] = {
            "price": round(new_price, 2),
            "change": round(change, 2),
            "change_percent": round(change_percent, 2),
            "volume": random.randint(1000000, 10000000)
        }
        
        return self.prices[ticker]
    
    def get_market_data(self, ticker: str):
        """Get current market data for a ticker"""
        if ticker not in self.prices:
            self.update_price(ticker)
        return self.prices[ticker]

# Initialize simulator
market_simulator = MarketDataSimulator()

# SSE endpoint for market data streaming
@app.get("/api/stream/market-data")
async def market_data_stream(request: Request):
    """Stream market data updates via Server-Sent Events"""
    
    async def event_generator():
        # Send initial connection message
        yield f"data: {json.dumps({'type': 'connection', 'message': 'Connected to market data stream'})}\n\n"
        
        # Default watchlist
        tickers = ["AAPL", "GOOGL", "MSFT", "TSLA", "AMZN", "META", "NVDA", "NFLX", "AMD", "INTC"]
        
        while True:
            # Check if client disconnected
            if await request.is_disconnected():
                break
            
            # Update prices for all tickers
            market_data = {}
            for ticker in tickers:
                data = market_simulator.update_price(ticker)
                market_data[ticker] = data
                
                # Save to database (in a real app, we'd do this properly)
                # For now, we'll just simulate
            
            # Send market data update
            yield f"data: {json.dumps({'type': 'market_data', 'data': market_data, 'timestamp': datetime.now().isoformat()})}\n\n"
            
            # Wait before next update (500ms to 2 seconds for realistic trading)
            await asyncio.sleep(random.uniform(0.5, 2.0))
    
    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "*",
        }
    )

@app.get("/")
async def root():
    return {"message": "FinAlly AI Trading Workstation API", "version": "0.1.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)