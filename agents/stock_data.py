import yfinance as yf
from datetime import datetime, timedelta

def fetch_stock_data(symbol):
    """Fetch live stock market data"""
    try:
        stock = yf.Ticker(symbol)
        
        # Get current info
        info = stock.info
        
        # Get historical data for chart (last 30 days)
        end_date = datetime.now()
        start_date = end_date - timedelta(days=30)
        hist = stock.history(start=start_date, end=end_date)
        
        # Prepare chart data
        dates = [date.strftime('%Y-%m-%d') for date in hist.index]
        prices = hist['Close'].tolist()
        
        return {
            'symbol': symbol,
            'current_price': round(info.get('currentPrice', 0), 2),
            'previous_close': round(info.get('previousClose', 0), 2),
            'open': round(info.get('open', 0), 2),
            'day_high': round(info.get('dayHigh', 0), 2),
            'day_low': round(info.get('dayLow', 0), 2),
            'volume': info.get('volume', 0),
            'market_cap': info.get('marketCap', 0),
            'pe_ratio': round(info.get('trailingPE', 0), 2) if info.get('trailingPE') else 'N/A',
            'chart_dates': dates,
            'chart_prices': prices,
            'change': round(info.get('currentPrice', 0) - info.get('previousClose', 0), 2),
            'change_percent': round(((info.get('currentPrice', 0) - info.get('previousClose', 0)) / info.get('previousClose', 1)) * 100, 2)
        }
    except Exception as e:
        print(f"Error fetching stock data: {e}")
        return None
