def strategy_agent(sentiment, market, risk, event):
    total_score = sentiment["score"] + market["score"] + event["score"] - risk["score"]
    
    if total_score >= 5:
        decision = "BUY"
        recommendation = "Strong positive signals. Consider buying."
    elif total_score >= 2:
        decision = "HOLD"
        recommendation = "Mixed signals. Hold current position."
    elif total_score >= -2:
        decision = "HOLD"
        recommendation = "Neutral signals. Wait for clearer trend."
    else:
        decision = "SELL"
        recommendation = "Negative signals detected. Consider selling."
    
    return {
        "agent": "Strategy Agent",
        "decision": decision,
        "recommendation": recommendation,
        "total_score": total_score
    }
