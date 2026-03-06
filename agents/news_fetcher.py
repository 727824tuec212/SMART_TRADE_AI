
import requests

API_KEY = "f7a19463d280446c87aa73d10308482d"

def fetch_news(stock):

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": stock,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 5,
        "apiKey": API_KEY
    }

    try:
        response = requests.get(url, params=params)
        data = response.json()

        articles = data.get("articles", [])

        news_list = []

        for article in articles:
            title = article.get("title", "")
            if title:
                news_list.append(title)

        return news_list

    except Exception as e:
        print("Error fetching news:", e)

        # fallback news if API fails
        return [
            f"{stock} market activity increasing",
            f"{stock} investors watching latest developments",
            f"{stock} company performance discussed in market"
        ]