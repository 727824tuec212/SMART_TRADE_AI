from flask import Flask, request, jsonify
from agents.head_agent import head_agent
from agents.news_fetcher import fetch_news
from agents.stock_data import fetch_stock_data

app = Flask(__name__)

HTML_TEMPLATE = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SmartTrade AI - Professional</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.js"></script>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container {
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            padding: 50px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        }
        h1 { 
            text-align: center; 
            color: #1a1a2e; 
            font-size: 3em; 
            margin-bottom: 10px;
            font-weight: 800;
        }
        .subtitle { 
            text-align: center; 
            color: #667eea; 
            margin-bottom: 40px;
            font-size: 1.2em;
            font-weight: 600;
        }
        .input-section { 
            display: flex; 
            gap: 15px; 
            margin-bottom: 40px;
            max-width: 600px;
            margin-left: auto;
            margin-right: auto;
        }
        #stockInput {
            flex: 1; 
            padding: 18px 24px; 
            font-size: 18px;
            border: 3px solid #e0e0e0; 
            border-radius: 12px; 
            outline: none;
            transition: all 0.3s;
        }
        #stockInput:focus { 
            border-color: #667eea;
            box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.1);
        }
        #analyzeBtn {
            padding: 18px 50px; 
            font-size: 18px; 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white; 
            border: none; 
            border-radius: 12px;
            cursor: pointer; 
            font-weight: 700;
            transition: all 0.3s;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        }
        #analyzeBtn:hover { 
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
        }
        .loading { 
            display: none; 
            text-align: center; 
            padding: 30px; 
            color: #667eea; 
            font-size: 20px;
            font-weight: 600;
        }
        .results { display: none; }
        .section { margin-bottom: 40px; }
        h2 { 
            color: #1a1a2e; 
            margin-bottom: 20px; 
            font-size: 1.8em;
            font-weight: 700;
        }
        
        .stock-info {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        .info-card {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            transition: transform 0.3s;
        }
        .info-card:hover {
            transform: translateY(-5px);
        }
        .info-card h3 {
            color: #667eea;
            font-size: 0.9em;
            margin-bottom: 10px;
            text-transform: uppercase;
            letter-spacing: 1px;
            font-weight: 600;
        }
        .info-card p {
            color: #1a1a2e;
            font-size: 2em;
            font-weight: 800;
        }
        .positive { color: #10b981 !important; }
        .negative { color: #ef4444 !important; }
        
        .news-list { list-style: none; padding: 0; }
        .news-list li {
            padding: 15px 20px; 
            margin-bottom: 12px; 
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            border-left: 5px solid #667eea; 
            border-radius: 10px;
            transition: all 0.3s;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }
        .news-list li:hover {
            transform: translateX(5px);
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }
        .agent-card {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            padding: 25px; 
            margin-bottom: 15px;
            border-radius: 15px; 
            border-left: 5px solid #667eea;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            transition: all 0.3s;
        }
        .agent-card:hover {
            transform: translateY(-3px);
            box-shadow: 0 6px 20px rgba(0,0,0,0.15);
        }
        .agent-card h3 { 
            color: #667eea; 
            margin-bottom: 12px;
            font-size: 1.3em;
            font-weight: 700;
        }
        .agent-card p { 
            color: #1a1a2e; 
            line-height: 1.8;
            font-size: 1.05em;
        }
        .decision {
            text-align: center; 
            padding: 50px; 
            font-size: 3em;
            font-weight: 900; 
            border-radius: 20px; 
            color: white;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            letter-spacing: 3px;
        }
        .decision-BUY { 
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        }
        .decision-SELL { 
            background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
        }
        .decision-HOLD { 
            background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
        }
        .chart-section {
            padding: 30px;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            border-radius: 20px;
            margin-top: 30px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        }
        canvas {
            max-height: 400px !important;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>📈 SmartTrade AI</h1>
        <p class="subtitle">Professional Live Stock Market Analysis</p>
        
        <div class="input-section">
            <input type="text" id="stockInput" placeholder="Enter stock symbol (AAPL, TSLA, MSFT...)">
            <button id="analyzeBtn" onclick="analyzeStock()">Analyze</button>
        </div>
        
        <div id="loading" class="loading">🔄 Analyzing live market data...</div>
        
        <div id="results" class="results">
            <div class="section">
                <h2>💹 Live Market Data</h2>
                <div id="stockInfo" class="stock-info"></div>
            </div>
            
            <div class="section chart-section">
                <h2>📊 30-Day Price Chart</h2>
                <canvas id="priceChart"></canvas>
            </div>
            
            <div class="section">
                <h2>📰 Latest News (English)</h2>
                <ul id="newsList" class="news-list"></ul>
            </div>
            
            <div class="section">
                <h2>🤖 AI Analysis</h2>
                <div id="agentResults"></div>
            </div>
            
            <div class="section">
                <h2>🎯 Trading Recommendation</h2>
                <div id="finalDecision" class="decision"></div>
            </div>
            
            <div class="section chart-section">
                <h2>📊 Agent Score Analysis</h2>
                <canvas id="scoreChart"></canvas>
            </div>
        </div>
    </div>
    
    <script>
        let priceChartInstance = null;
        let scoreChartInstance = null;
        
        function analyzeStock() {
            const stockInput = document.getElementById('stockInput');
            const stockName = stockInput.value.trim().toUpperCase();
            
            if (!stockName) {
                alert('Please enter a stock symbol');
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
            if (data.stock_data) {
                const stockInfo = document.getElementById('stockInfo');
                const changeClass = data.stock_data.change >= 0 ? 'positive' : 'negative';
                const changeSymbol = data.stock_data.change >= 0 ? '▲' : '▼';
                
                stockInfo.innerHTML = `
                    <div class="info-card">
                        <h3>Current Price</h3>
                        <p class="${changeClass}">$${data.stock_data.current_price}</p>
                    </div>
                    <div class="info-card">
                        <h3>Change</h3>
                        <p class="${changeClass}">${changeSymbol} $${Math.abs(data.stock_data.change)} (${data.stock_data.change_percent}%)</p>
                    </div>
                    <div class="info-card">
                        <h3>Day High</h3>
                        <p>$${data.stock_data.day_high}</p>
                    </div>
                    <div class="info-card">
                        <h3>Day Low</h3>
                        <p>$${data.stock_data.day_low}</p>
                    </div>
                    <div class="info-card">
                        <h3>Volume</h3>
                        <p>${(data.stock_data.volume / 1000000).toFixed(2)}M</p>
                    </div>
                    <div class="info-card">
                        <h3>P/E Ratio</h3>
                        <p>${data.stock_data.pe_ratio}</p>
                    </div>
                `;
                
                createPriceChart(data.stock_data);
            }
            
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
            
            createScoreChart(data);
            
            document.getElementById('results').style.display = 'block';
        }
        
        function createPriceChart(stockData) {
            const ctx = document.getElementById('priceChart').getContext('2d');
            
            if (priceChartInstance) {
                priceChartInstance.destroy();
            }
            
            const gradient = ctx.createLinearGradient(0, 0, 0, 400);
            gradient.addColorStop(0, 'rgba(102, 126, 234, 0.5)');
            gradient.addColorStop(1, 'rgba(102, 126, 234, 0.0)');
            
            priceChartInstance = new Chart(ctx, {
                type: 'line',
                data: {
                    labels: stockData.chart_dates,
                    datasets: [{
                        label: 'Price',
                        data: stockData.chart_prices,
                        borderColor: '#667eea',
                        backgroundColor: gradient,
                        borderWidth: 4,
                        fill: true,
                        tension: 0.4,
                        pointRadius: 0,
                        pointHoverRadius: 8,
                        pointHoverBackgroundColor: '#667eea',
                        pointHoverBorderColor: '#fff',
                        pointHoverBorderWidth: 3
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: true,
                    interaction: {
                        intersect: false,
                        mode: 'index'
                    },
                    plugins: {
                        legend: { display: false },
                        tooltip: {
                            backgroundColor: 'rgba(0, 0, 0, 0.9)',
                            padding: 15,
                            titleFont: { size: 16, weight: 'bold' },
                            bodyFont: { size: 14 },
                            cornerRadius: 10,
                            displayColors: false,
                            callbacks: {
                                label: (context) => 'Price: $' + context.parsed.y.toFixed(2)
                            }
                        }
                    },
                    scales: {
                        y: {
                            beginAtZero: false,
                            grid: { color: 'rgba(0, 0, 0, 0.05)' },
                            ticks: {
                                font: { size: 13, weight: 'bold' },
                                color: '#1a1a2e',
                                callback: (value) => '$' + value.toFixed(0)
                            }
                        },
                        x: {
                            grid: { display: false },
                            ticks: {
                                font: { size: 12 },
                                color: '#666',
                                maxRotation: 45,
                                minRotation: 45
                            }
                        }
                    },
                    animation: {
                        duration: 2000,
                        easing: 'easeInOutQuart'
                    }
                }
            });
        }
        
        function createScoreChart(data) {
            const ctx = document.getElementById('scoreChart').getContext('2d');
            
            if (scoreChartInstance) {
                scoreChartInstance.destroy();
            }
            
            scoreChartInstance = new Chart(ctx, {
                type: 'bar',
                data: {
                    labels: ['Sentiment', 'Market', 'Risk', 'Event'],
                    datasets: [{
                        data: [
                            data.sentiment_score,
                            data.market_score,
                            data.risk_score,
                            data.event_score
                        ],
                        backgroundColor: [
                            'rgba(59, 130, 246, 0.9)',
                            'rgba(16, 185, 129, 0.9)',
                            'rgba(245, 158, 11, 0.9)',
                            'rgba(139, 92, 246, 0.9)'
                        ],
                        borderColor: [
                            'rgb(59, 130, 246)',
                            'rgb(16, 185, 129)',
                            'rgb(245, 158, 11)',
                            'rgb(139, 92, 246)'
                        ],
                        borderWidth: 3,
                        borderRadius: 12,
                        borderSkipped: false
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: true,
                    scales: {
                        y: {
                            beginAtZero: true,
                            grid: { color: 'rgba(0, 0, 0, 0.05)' },
                            ticks: {
                                font: { size: 13, weight: 'bold' },
                                color: '#1a1a2e'
                            }
                        },
                        x: {
                            grid: { display: false },
                            ticks: {
                                font: { size: 14, weight: 'bold' },
                                color: '#1a1a2e'
                            }
                        }
                    },
                    plugins: {
                        legend: { display: false },
                        tooltip: {
                            backgroundColor: 'rgba(0, 0, 0, 0.9)',
                            padding: 15,
                            titleFont: { size: 16, weight: 'bold' },
                            bodyFont: { size: 14 },
                            cornerRadius: 10
                        }
                    },
                    animation: {
                        duration: 1500,
                        easing: 'easeInOutQuart',
                        delay: (context) => context.dataIndex * 200
                    }
                }
            });
        }

        document.getElementById('stockInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') analyzeStock();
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
        return jsonify({'error': 'Please enter a stock symbol'})
    
    stock_data = fetch_stock_data(stock_name)
    news_list = fetch_news(stock_name)
    
    if not news_list:
        return jsonify({'error': 'No news found for this stock'})
    
    result = head_agent(stock_name, news_list)
    
    return jsonify({
        'stock': stock_name,
        'stock_data': stock_data,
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
    print("\n" + "="*70)
    print("🚀 SmartTrade AI - PROFESSIONAL VERSION")
    print("="*70)
    print("\n✅ Server starting with improved graphs...")
    print("📱 Open browser: http://127.0.0.1:5000\n")
    print("="*70 + "\n")
    app.run(debug=True, port=5000, use_reloader=False)
