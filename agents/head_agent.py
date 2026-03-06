from agents.sentiment_agent import sentiment_agent
from agents.market_agent import market_agent
from agents.risk_agent import risk_agent
from agents.event_agent import event_agent
from agents.strategy_agent import strategy_agent


def head_agent(stock_name, news_list):

    sentiment = sentiment_agent(news_list)

    market = market_agent(stock_name)

    risk = risk_agent(stock_name)  # Fixed: pass stock_name not news_list

    event = event_agent(news_list)

    strategy = strategy_agent(sentiment, market, risk, event)  # Fixed: pass dicts not scores

    return {
        "sentiment": sentiment,
        "market": market,
        "risk": risk,
        "event": event,
        "strategy": strategy
    }