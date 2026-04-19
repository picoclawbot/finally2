# FinAlly - AI Trading Workstation

An AI-powered trading workstation with real-time market data, portfolio management, and intelligent assistant capabilities.

## Features

- **Real-time Market Data**: Streaming market data via Server-Sent Events (SSE)
- **Portfolio Management**: Track your investments and performance
- **Watchlist**: Monitor your favorite stocks
- **AI Assistant**: Get trading insights and recommendations
- **Trade Execution**: Simulate buying and selling stocks
- **Modern UI**: Built with Next.js and Tailwind CSS

## Architecture

- **Backend**: FastAPI with SQLite database
- **Frontend**: Next.js TypeScript app (static export capable)
- **Real-time Updates**: Server-Sent Events for market data
- **Containerization**: Docker and Docker Compose for easy deployment

## Project Structure

```
finally2/
├── backend/                 # FastAPI backend
│   ├── app/                 # Application code
│   │   ├── api/             # API routes
│   │   ├── models/          # Database models
│   │   ├── schemas/         # Pydantic schemas
│   │   └── main.py          # FastAPI application
│   ├── db/                  # SQLite database
│   └── static/              # Static files
├── frontend/                # Next.js frontend
│   ├── src/
│   │   ├── app/             # App router
│   │   ├── components/      # React components
│   │   ├── lib/             # Utility functions
│   │   └── styles/          # CSS styles
│   └── public/              # Static assets
├── Dockerfile               # Backend Dockerfile
├── docker-compose.yml       # Docker Compose configuration
└── README.md                # This file
```

## Getting Started

### Prerequisites

- Docker and Docker Compose
- OR
- Python 3.12+ and Node.js 24+

### Using Docker (Recommended)

```bash
# Clone the repository
git clone <repository-url>
cd finally2

# Start the services
docker-compose up --build

# Access the application:
# Backend API: http://localhost:8000
# Frontend: http://localhost:3000
# API Documentation: http://localhost:8000/docs
```

### Manual Setup

#### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -e .
uvicorn app.main:app --reload
```

#### Frontend

```bash
cd frontend
npm install
npm run dev
```

## API Endpoints

- `GET /` - Health check
- `GET /api/portfolio` - Get portfolio information
- `GET /api/positions` - Get current positions
- `GET /api/watchlist` - Get watchlist
- `POST /api/watchlist` - Add to watchlist
- `DELETE /api/watchlist/{id}` - Remove from watchlist
- `POST /api/trade` - Execute a trade
- `GET /api/market-data/{ticker}` - Get market data for ticker
- `POST /api/chat` - Chat with AI assistant
- `GET /api/stream/market-data` - Stream real-time market data (SSE)

## Environment Variables

- `DATABASE_URL`: Database connection string (default: `sqlite:///./db/finally.db`)
- `NEXT_PUBLIC_API_URL`: Frontend API URL (for Docker setup)

## Development

### Backend

The backend uses FastAPI with automatic API documentation available at `/docs` and `/redoc`.

### Frontend

The frontend is a Next.js app with TypeScript and Tailwind CSS. Run `npm run dev` for development mode.

## Deployment

For production deployment:

1. Build Docker images: `docker-compose build`
2. Start services: `docker-compose up -d`
3. The frontend will be available at port 3000 and backend at port 8000

## License

MIT
