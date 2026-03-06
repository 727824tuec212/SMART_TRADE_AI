from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from agents.head_agent import head_agent
from agents.news_fetcher import fetch_news

app = FastAPI(title="SmartTrade AI")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class StockRequest(BaseModel):
    stock_name: str

@app.get("/")
def root():
    return {"message": "SmartTrade AI API is running", "status": "ok"}

@app.post("/analyze")
def analyze_stock(request: StockRequest):
    try:
        stock_name = request.stock_name
        
        # Fetch news
        news_list = fetch_news(stock_name)
        
        if not news_list:
            return {"error": "No news found for this stock"}
        
        # Run agents
        result = head_agent(stock_name, news_list)
        
        # Return response
        return {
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
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
