from flask import Flask, request, jsonify
import os
from agents.head_agent import head_agent
from agents.news_fetcher import fetch_news

app = Flask(__name__)

# HTML template as string
HTML_TEMPLATE = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SmartTrade AI</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container {
            max-width: 800px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            padding: 40px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        }
        h1 { text-align: center; color: #333; font-size: 2.5em; margin-bottom: 10px; }
        .subtitle { text-align: center; color: #666; margin-bottom: 30px; }
        .input-section { display: flex; gap: 10px; margin-bottom: 30px; }
        #stockInput {
            flex: 1; padding: 15px; font-size: 16px;
            border: 2px solid #ddd; border-radius: 8px; outline: none;
        }
        #stockInput:focus { border-color: #667eea; }
        #analyzeBtn {
            padding: 15px 40px; font-size: 16px; background: #667eea;
            color: white; border: none; border-radius: 8px;
            cursor: pointer; font-weight: bold;
        }
        #analyzeBtn:hover { background: #5568d3; }
        .loading { display: none; text-align: center; padding: 20px; color: #667eea; font-size: 18px; }
        .results { display: none; }
        .section { margin-bottom: 25px; }
        h2 { color: #333; margin-bottom: 15px; font-size: 1.3em; }
        .news-list { list-style: none; padding: 0; }
        .news-list li {
            padding: 10px; margin-bottom: 8px; background: #f8f9fa;
            border-left: 4px solid #667eea; border-radius: 4px;
        }
        .agent-card {
            background: #f8f9fa; padding: 15px; margin-bottom: 10px;
            border-radius: 8px; border-left: 4px solid #667eea;
        }
        .agent-card h3 { color: #667eea; margin-bottom: 8px; }
        .agent-card p { color: #555; line-height: 1.6; }
        .decision {
            text-align: center; padding: 30px; font-size: 2em;
            font-weight: bold; border-radius: 10px; color: white;
        }
        .decision-BUY { background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); }
        .decision-SELL { background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%); }
        .decision-HOLD { background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); }
        .chart-section {
            padding: 20px;
            background: #f8f9fa;
            border-radius: 10px;
            margin-top: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🤖 SmartTrade AI</h1>
        <p class="subtitle">AI-Powered Stock Analysis</p>
        
        <div class="input-section">
            <input type="text" id="stockInput" placeholder="Enter stock name (e.g., AAPL, Tesla)">
            <button id="analyzeBtn" onclick="analyzeStock()">Analyze</button>
        </div>
        
        <div id="loading" class="loading">Analyzing...</div>
        
        <div id="results" class="results">
            <div class="section">
                <h2>📰 News Headlines</h2>
                <ul id="newsList" class="news-list"></ul>
            </div>
            
            <div class="section">
                <h2>📊 Analysis Results</h2>
                <div id="agentResults"></div>
            </div>
            
            <div class="section">
                <h2>🎯 Final Decision</h2>
                <div id="finalDecision" class="decision"></div>
            </div>
            
            <div class="section">
                <h2>📊 Score Analysis Graph</h2>
                <div class="chart-section">
                    <canvas id="scoreChart"></canvas>
                </div>
            </div>
        </div>
    </div>
    
    <script>
        let chartInstance = null;
        function analyzeStock() {
            const stockInput = document.getElementById('stockInput');
            const stockName = stockInput.value.trim();
            
            if (!stockName) {
                alert('Please enter a stock name');
                return;
            }
            
            document.getElementById('loading').style.display = 'block';
            document.getElementById('results').style.display = 'none';
            
            const formData = new FormData();
            formData.append('stock_name', stockName);
            
            fetch('/analyze', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                if (data.error) {
                    alert(data.error);
                    document.getElementById('loading').style.display = 'none';
                    return;
                }
                
                displayResults(data);
                document.getElementById('loading').style.display = 'none';
            })
            .catch(error => {
                alert('Error: ' + error);
                document.getElementById('loading').style.display = 'none';
            });
        }

        function displayResults(data) {
            const newsList = document.getElementById('newsList');
            newsList.innerHTML = '';
            data.news.forEach(news => {
                const li = document.createElement('li');
                li.textContent = news;
                newsList.appendChild(li);
            });
            
            const agentResults = document.getElementById('agentResults');
            agentResults.innerHTML = `
                <div class="agent-card">
                    <h3>😊 Sentiment Analysis</h3>
                    <p><strong>Score:</strong> ${data.sentiment_score}</p>
                    <p><strong>Analysis:</strong> ${data.sentiment_analysis}</p>
                </div>
                <div class="agent-card">
                    <h3>📈 Market Trend</h3>
                    <p><strong>Score:</strong> ${data.market_score}</p>
                    <p><strong>Trend:</strong> ${data.market_trend}</p>
                </div>
                <div class="agent-card">
                    <h3>⚠️ Risk Assessment</h3>
                    <p><strong>Score:</strong> ${data.risk_score}</p>
                    <p><strong>Level:</strong> ${data.risk_level}</p>
                </div>
                <div class="agent-card">
                    <h3>📅 Event Impact</h3>
                    <p><strong>Score:</strong> ${data.event_score}</p>
                    <p><strong>Analysis:</strong> ${data.event_analysis}</p>
                </div>
            `;
            
            const finalDecision = document.getElementById('finalDecision');
            finalDecision.textContent = data.final_decision;
            finalDecision.className = `decision decision-${data.final_decision}`;
            
            createChart(data);
            
            document.getElementById('results').style.display = 'block';
        }
        
        function createChart(data) {
            const ctx = document.getElementById('scoreChart').getContext('2d');
            
            if (chartInstance) {
                chartInstance.destroy();
            }
            
            chartInstance = new Chart(ctx, {
                type: 'bar',
                data: {
                    labels: ['Sentiment', 'Market', 'Risk', 'Event'],
                    datasets: [{
                        label: 'Agent Scores',
                        data: [
                            data.sentiment_score,
                            data.market_score,
                            data.risk_score,
                            data.event_score
                        ],
                        backgroundColor: [
                            'rgba(54, 162, 235, 0.8)',
                            'rgba(75, 192, 192, 0.8)',
                            'rgba(255, 159, 64, 0.8)',
                            'rgba(153, 102, 255, 0.8)'
                        ],
                        borderColor: [
                            'rgba(54, 162, 235, 1)',
                            'rgba(75, 192, 192, 1)',
                            'rgba(255, 159, 64, 1)',
                            'rgba(153, 102, 255, 1)'
                        ],
                        borderWidth: 2
                    }]
                },
                options: {
                    responsive: true,
                    scales: {
                        y: {
                            beginAtZero: true,
                            grid: {
                                color: 'rgba(0, 0, 0, 0.1)'
                            }
                        }
                    },
                    plugins: {
                        legend: {
                            display: false
                        },
                        title: {
                            display: true,
                            text: 'Agent Score Analysis',
                            font: {
                                size: 16,
                                weight: 'bold'
                            }
                        }
                    }
                }
            });
        }

        document.getElementById('stockInput').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                analyzeStock();
            }
        });
    </script>
</body>
</html>'''

@app.route('/')
def index():
    return HTML_TEMPLATE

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
    print("\n" + "="*50)
    print("SmartTrade AI - Flask Web Application")
    print("="*50)
    print("\n✅ Server starting...")
    print("📱 Open your browser and go to:")
    print("\n   👉 http://127.0.0.1:5000\n")
    print("="*50 + "\n")
    app.run(debug=True, port=5000)
