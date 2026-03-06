def risk_agent(stock):
    risk_words = ["war", "inflation", "crash", "recession", "crisis", "bankruptcy"]
    
    stock_text = stock.lower()
    risk_score = 2  # Default low risk
    
    for word in risk_words:
        if word in stock_text:
            risk_score += 2
    
    if risk_score >= 6:
        level = "High Risk"
        score = 8
    elif risk_score >= 4:
        level = "Medium Risk"
        score = 5
    else:
        level = "Low Risk"
        score = 3
    
    return {"level": level, "score": score}