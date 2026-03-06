def event_agent(news_list):
    event_words = ["election", "policy", "rate", "announcement", "launch", "earnings", "merger", "acquisition"]
    
    # Convert list to single string
    news_text = " ".join(news_list).lower()
    
    score = 0
    found_events = []
    
    for word in event_words:
        if word in news_text:
            score += 1
            found_events.append(word)
    
    if score >= 3:
        analysis = "Major events detected: " + ", ".join(found_events[:3])
    elif score >= 1:
        analysis = "Some events found: " + ", ".join(found_events)
    else:
        analysis = "No major events detected"
    
    return {"analysis": analysis, "score": score}