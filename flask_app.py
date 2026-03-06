from flask import Flask, render_template, request, jsonify
from agents.head_agent import head_agent
from agents.news_fetcher import fetch_news

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    stock_name = request.form.get('stock_name')
    
    if not stock_name:
        return jsonify({'error': 'Please enter a stock name'})
    
    # Fetch news
    news_list = fetch_news(stock_name)
    
    if not news_list:
        return jsonify({'error': 'No news found for this stock'})
    
    # Run agents
    result = head_agent(stock_name, news_list)
    
    # Return results
    return jsonify({
        'stock': stock_name,
        'news': news_list,
        'sentiment_score': result['sentiment']['score'],
        'sentiment_analysis': result['sentiment']['analysis'],
        'market_score': result['market']['score'],
        'market_trend': result['market']['trend'],
        'risk_score': result['risk']['score'],
        'risk_level': result['risk']['level'],
        'event_score': result['event']['score'],
        'event_analysis': result['event']['analysis'],
        'final_decision': result['strategy']['decision']
    })

if __name__ == '__main__':
    print("Starting SmartTrade AI...")
    print("Open browser at: http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
