from agents.news_fetcher import fetch_news
from agents.head_agent import head_agent
import json

print("=" * 60)
print("SMARTTRADE AI - DEMO OUTPUT")
print("=" * 60)

stock_name = "AAPL"
print(f"\nAnalyzing: {stock_name}")
print("-" * 60)

news_list = fetch_news(stock_name)

if news_list:
    print(f"\n📰 Found {len(news_list)} news articles:")
    for i, news in enumerate(news_list, 1):
        print(f"  {i}. {news}")
    
    print("\n⏳ Running AI agents...")
    result = head_agent(stock_name, news_list)
    
    print("\n" + "=" * 60)
    print("📊 ANALYSIS RESULTS")
    print("=" * 60)
    
    print(f"\n😊 SENTIMENT AGENT:")
    print(f"   Score: {result['sentiment']['score']}")
    print(f"   Analysis: {result['sentiment']['analysis']}")
    
    print(f"\n📈 MARKET AGENT:")
    print(f"   Score: {result['market']['score']}")
    print(f"   Trend: {result['market']['trend']}")
    
    print(f"\n⚠️ RISK AGENT:")
    print(f"   Score: {result['risk']['score']}")
    print(f"   Level: {result['risk']['level']}")
    
    print(f"\n📅 EVENT AGENT:")
    print(f"   Score: {result['event']['score']}")
    print(f"   Analysis: {result['event']['analysis']}")
    
    print("\n" + "=" * 60)
    print(f"🎯 FINAL DECISION: {result['strategy']['decision']}")
    print(f"   Total Score: {result['strategy']['total_score']}")
    print("=" * 60)
    
    print("\n\n📋 JSON OUTPUT (for API):")
    print("-" * 60)
    api_response = {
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
    }
    print(json.dumps(api_response, indent=2))
else:
    print("\n❌ No news found for this stock")

print("\n" + "=" * 60)
print("To run the web interface:")
print("1. Run: python -m uvicorn api:app --reload")
print("2. Open: index.html in your browser")
print("=" * 60)
