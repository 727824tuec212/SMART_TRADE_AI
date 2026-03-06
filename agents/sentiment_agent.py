def sentiment_agent(news_list):

    positive_words = ["rise", "growth", "profit", "gain", "surge", "positive", "increase"]
    negative_words = ["loss", "drop", "fall", "negative", "risk", "decline"]

    score = 0

    # Convert list of news into one string
    news_text = " ".join(news_list).lower()

    for word in positive_words:
        if word in news_text:
            score += 1

    for word in negative_words:
        if word in news_text:
            score -= 1

    if score > 0:
        analysis = "Positive"
    elif score < 0:
        analysis = "Negative"
    else:
        analysis = "Neutral"

    return {
        "score": score,
        "analysis": analysis
    }