import requests
from bs4 import BeautifulSoup

def get_market_data(ticker):
    # Professional Headers to bypass "Loading" loops/blocks
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept-Language': 'en-US,en;q=0.9',
    }
    
    # Using a different internal Yahoo URL that is faster for scrapers
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            # Extracting price from the JSON structure (Much faster than HTML)
            price = data['chart']['result'][0]['meta']['regularMarketPrice']
            currency = data['chart']['result'][0]['meta']['currency']
            
            return {
                "symbol": ticker.upper(),
                "price": price,
                "currency": currency,
                "status": "Success"
            }
        else:
            return {"error": f"Failed with status code: {response.status_code}"}
            
    except Exception as e:
        return {"error": f"Connection Error: {str(e)}"}