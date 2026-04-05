# MarketPulse Distributed API

A high-performance market data scraper built with **FastAPI** and **BeautifulSoup4**. 

## Features
- **Anti-Bot Evasion:** Implements randomized User-Agent rotation.
- **High Concurrency:** Built on FastAPI for asynchronous request handling.
- **Containerized:** Fully Dockerized for easy cloud deployment.

## How to Run
1. Install requirements: `pip install -r requirements.txt`
2. Start API: `uvicorn main:app --reload`
3. Access: `http://localhost:8000/price/AAPL`