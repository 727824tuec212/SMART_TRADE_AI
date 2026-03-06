import sys
sys.path.insert(0, '.')

try:
    print("Testing imports...")
    from agents.head_agent import head_agent
    from agents.news_fetcher import fetch_news
    print("✓ Imports successful")
    
    print("\nTesting news fetch...")
    news = fetch_news("AAPL")
    print(f"✓ News fetched: {len(news)} articles")
    
    if news:
        print("\nTesting head agent...")
        result = head_agent("AAPL", news)
        print("✓ Head agent successful")
        print(f"\nResult keys: {result.keys()}")
        print(f"Sentiment: {result.get('sentiment')}")
        print(f"Market: {result.get('market')}")
        print(f"Risk: {result.get('risk')}")
        print(f"Event: {result.get('event')}")
        print(f"Strategy: {result.get('strategy')}")
    else:
        print("✗ No news found")
        
except Exception as e:
    print(f"\n✗ ERROR: {e}")
    import traceback
    traceback.print_exc()
