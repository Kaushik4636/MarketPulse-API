from fastapi import FastAPI, HTTPException
from .scraper import get_market_data

app = FastAPI(title="MarketPulse API", description="Real-time Market Data Scraper")

@app.get("/")
def home():
    return {"status": "Online", "message": "Use /price/{ticker} to get data"}

@app.get("/price/{ticker}")
def read_price(ticker: str):
    data = get_market_data(ticker)
    if "error" in data:
        raise HTTPException(status_code=404, detail=data["error"])
    return data