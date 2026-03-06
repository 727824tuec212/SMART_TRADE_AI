from agents.news_fetcher import fetch_news
from agents.head_agent import head_agent
import json

print("Testing SmartTrade AI Backend Logic...")
print("-" * 50)

stock_name = "AAPL"
print(f"\nFetching news for {stock_name}...")

news_list = fetch_news(stock_name)

if news_list:
    print(f"Found {len(news_list)} articles\n")
    result = head_agent(stock_name, news_list)
    
    print("API Response Preview:")
    print(json.dumps({
        "stock": stock_name,
        "news": news_list,
        "sentiment_score": result['sentiment']['score'],
        "sentiment_analysis": result['sentiment']['analysis'],
        "market_score": result['market']['score'],
        "market_trend": result['market']['trend'],
        "risk_score": result['risk']['score'],
        "risk_level": result['risk']['level'],
        "event_score": result['event']['score'],
        "event_analysis": result['event']['analysis'],
        "strategy_score": result['strategy']['total_score'],
        "final_decision": result['strategy']['decision']
    }, indent=2))
else:
    print("No news found")
