from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class StockRequest(BaseModel):
    stock_name: str

# Import agents
try:
    from agents.news_fetcher import fetch_news
    from agents.sentiment_agent import sentiment_agent
    from agents.market_agent import market_agent
    from agents.risk_agent import risk_agent
    from agents.event_agent import event_agent
    from agents.strategy_agent import strategy_agent
except ImportError as e:
    print(f"Import Error: {e}")
    raise

@app.get("/")
def root():
    return {"message": "SmartTrade AI API", "status": "running"}

@app.post("/analyze")
def analyze_stock(request: StockRequest):
    try:
        stock_name = request.stock_name
        
        # Fetch news
        news_list = fetch_news(stock_name)
        
        if not news_list:
            return {"error": "No news found for this stock"}
        
        # Run individual agents
        sentiment = sentiment_agent(news_list)
        market = market_agent(stock_name)
        risk = risk_agent(stock_name)
        event = event_agent(news_list)
        strategy = strategy_agent(sentiment, market, risk, event)
        
        # Return response
        return {
            "stock": stock_name,
            "news": news_list,
            "sentiment_score": sentiment['score'],
            "sentiment_analysis": sentiment['analysis'],
            "market_score": market['score'],
            "market_trend": market['trend'],
            "risk_score": risk['score'],
            "risk_level": risk['level'],
            "event_score": event['score'],
            "event_analysis": event['analysis'],
            "strategy_score": strategy['total_score'],
            "final_decision": strategy['decision']
        }
        
    except Exception as e:
        return {"error": f"Error: {str(e)}"}

if __name__ == "__main__":
    import uvicorn
    print("Starting SmartTrade AI Backend...")
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
