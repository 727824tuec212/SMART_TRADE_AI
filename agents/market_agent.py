def market_agent(stock):
    # Analyze based on stock name patterns
    news_text = stock.lower()
    
    bullish_words = ["growth", "profit", "rise", "gain", "surge"]
    bearish_words = ["loss", "drop", "fall", "decline"]
    
    score = 5  # Default neutral-positive
    
    for word in bullish_words:
        if word in news_text:
            score += 2
    
    for word in bearish_words:
        if word in news_text:
            score -= 2
    
    if score >= 7:
        trend = "Strong Bullish"
    elif score >= 5:
        trend = "Bullish"
    elif score >= 3:
        trend = "Neutral"
    else:
        trend = "Bearish"
    
    return {"trend": trend, "score": score}