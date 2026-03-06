from agents.news_fetcher import fetch_news
from agents.head_agent import head_agent
import matplotlib.pyplot as plt

def main():

    print("\n===== SMART TRADE AI =====\n")

    stock_name = input("Enter stock name: ").upper()

    print(f"\nFetching news for {stock_name}...\n")

    news_list = fetch_news(stock_name)

    if not news_list:
        print("No news found. Try another stock.")
        return

    print(f"Found {len(news_list)} news articles\n")

    result = head_agent(stock_name, news_list)

    print("\n📰 NEWS HEADLINES:")
    for i, news in enumerate(news_list, 1):
        print(f"{i}. {news}")

    print("\n📊 AGENT ANALYSIS:\n")

    print(f"Sentiment: {result['sentiment']['analysis']} | Score: {result['sentiment']['score']}")
    print(f"Market Trend: {result['market']['trend']} | Score: {result['market']['score']}")
    print(f"Risk Level: {result['risk']['level']} | Score: {result['risk']['score']}")
    print(f"Event Impact: {result['event']['analysis']} | Score: {result['event']['score']}")

    print("\n-----------------------------------")
    print(f"🎯 FINAL DECISION: {result['strategy']['decision']}")
    print("-----------------------------------\n")

    agents = ["Sentiment", "Market", "Risk", "Event", "Strategy"]

    scores = [
        result['sentiment']['score'],
        result['market']['score'],
        -result['risk']['score'],
        result['event']['score'],
        result['strategy']['total_score']
    ]

    plt.figure(figsize=(8,5))
    plt.bar(agents, scores)
    plt.title("SmartTrade AI Agent Scores")
    plt.xlabel("Agents")
    plt.ylabel("Score")
    plt.grid(True)

    plt.show()

if __name__ == "__main__":
    main()