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
    <title>SmartTrade AI - Live Stock Analysis</title>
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
            max-width: 1200px;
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
        
        .stock-info {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-bottom: 25px;
        }
        .info-card {
            background: #f8f9fa;
            padding: 15px;
            border-radius: 8px;
            border-left: 4px solid #667eea;
        }
        .info-card h3 {
            color: #667eea;
            font-size: 0.9em;
            margin-bottom: 5px;
        }
        .info-card p {
            color: #333;
            font-size: 1.5em;
            font-weight: bold;
        }
        .positive { color: #11998e !important; }
        .negative { color: #eb3349 !important; }
        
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
        <h1>📈 SmartTrade AI</h1>
        <p class="subtitle">Live Stock Market Analysis</p>
        
        <div class="input-section">
            <input type="text" id="stockInput" placeholder="Enter stock symbol (e.g., AAPL, TSLA, MSFT)">
            <button id="analyzeBtn" onclick="analyzeStock()">Analyze</button>
        </div>
        
        <div id="loading" class="loading">Analyzing live market data...</div>
        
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
            // Display stock info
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
            
            // Display news
            const newsList = document.getElementById('newsList');
            newsList.innerHTML = '';
            data.news.forEach(news => {
                const li = document.createElement('li');
                li.textContent = news;
                newsList.appendChild(li);
            });
            
            // Display agent results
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
            
            // Display decision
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
            
            // Create gradient
            const gradient = ctx.createLinearGradient(0, 0, 0, 400);
            gradient.addColorStop(0, 'rgba(102, 126, 234, 0.4)');
            gradient.addColorStop(1, 'rgba(102, 126, 234, 0.0)');
            
            priceChartInstance = new Chart(ctx, {
                type: 'line',
                data: {
                    labels: stockData.chart_dates,
                    datasets: [{
                        label: 'Price ($)',
                        data: stockData.chart_prices,
                        borderColor: 'rgba(102, 126, 234, 1)',
                        backgroundColor: gradient,
                        borderWidth: 3,
                        fill: true,
                        tension: 0.4,
                        pointRadius: 0,
                        pointHoverRadius: 6,
                        pointHoverBackgroundColor: 'rgba(102, 126, 234, 1)',
                        pointHoverBorderColor: '#fff',
                        pointHoverBorderWidth: 2
                    }]
                },
                options: {
                    responsive: true,
                    interaction: {
                        intersect: false,
                        mode: 'index'
                    },
                    plugins: {
                        legend: {
                            display: false
                        },
                        title: {
                            display: true,
                            text: '30-Day Price Movement',
                            font: {
                                size: 18,
                                weight: 'bold',
                                family: "'Segoe UI', sans-serif"
                            },
                            color: '#333',
                            padding: 20
                        },
                        tooltip: {
                            backgroundColor: 'rgba(0, 0, 0, 0.8)',
                            padding: 12,
                            titleFont: {
                                size: 14,
                                weight: 'bold'
                            },
                            bodyFont: {
                                size: 13
                            },
                            cornerRadius: 8,
                            displayColors: false,
                            callbacks: {
                                label: function(context) {
                                    return 'Price: $' + context.parsed.y.toFixed(2);
                                }
                            }
                        }
                    },
                    scales: {
                        y: {
                            beginAtZero: false,
                            grid: {
                                color: 'rgba(0, 0, 0, 0.05)',
                                drawBorder: false
                            },
                            ticks: {
                                font: {
                                    size: 12
                                },
                                color: '#666',
                                callback: function(value) {
                                    return '$' + value.toFixed(0);
                                }
                            }
                        },
                        x: {
                            grid: {
                                display: false,
                                drawBorder: false
                            },
                            ticks: {
                                font: {
                                    size: 11
                                },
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
                        label: 'Score',
                        data: [
                            data.sentiment_score,
                            data.market_score,
                            data.risk_score,
                            data.event_score
                        ],
                        backgroundColor: [
                            'rgba(54, 162, 235, 0.85)',
                            'rgba(75, 192, 192, 0.85)',
                            'rgba(255, 159, 64, 0.85)',
                            'rgba(153, 102, 255, 0.85)'
                        ],
                        borderColor: [
                            'rgba(54, 162, 235, 1)',
                            'rgba(75, 192, 192, 1)',
                            'rgba(255, 159, 64, 1)',
                            'rgba(153, 102, 255, 1)'
                        ],
                        borderWidth: 2,
                        borderRadius: 8,
                        borderSkipped: false
                    }]
                },
                options: {
                    responsive: true,
                    scales: {
                        y: {
                            beginAtZero: true,
                            grid: {
                                color: 'rgba(0, 0, 0, 0.05)',
                                drawBorder: false
                            },
                            ticks: {
                                font: {
                                    size: 12
                                },
                                color: '#666'
                            }
                        },
                        x: {
                            grid: {
                                display: false,
                                drawBorder: false
                            },
                            ticks: {
                                font: {
                                    size: 13,
                                    weight: 'bold'
                                },
                                color: '#333'
                            }
                        }
                    },
                    plugins: {
                        legend: {
                            display: false
                        },
                        title: {
                            display: true,
                            text: 'AI Agent Scores',
                            font: {
                                size: 18,
                                weight: 'bold',
                                family: "'Segoe UI', sans-serif"
                            },
                            color: '#333',
                            padding: 20
                        },
                        tooltip: {
                            backgroundColor: 'rgba(0, 0, 0, 0.8)',
                            padding: 12,
                            titleFont: {
                                size: 14,
                                weight: 'bold'
                            },
                            bodyFont: {
                                size: 13
                            },
                            cornerRadius: 8,
                            displayColors: true,
                            boxWidth: 15,
                            boxHeight: 15
                        }
                    },
                    animation: {
                        duration: 1500,
                        easing: 'easeInOutQuart',
                        delay: (context) => {
                            let delay = 0;
                            if (context.type === 'data' && context.mode === 'default') {
                                delay = context.dataIndex * 150;
                            }
                            return delay;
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
        return jsonify({'error': 'Please enter a stock symbol'})
    
    # Fetch live stock data
    stock_data = fetch_stock_data(stock_name)
    
    # Fetch news
    news_list = fetch_news(stock_name)
    
    if not news_list:
        return jsonify({'error': 'No news found for this stock'})
    
    # Run AI agents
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
    print("\n" + "="*60)
    print("SmartTrade AI - Live Stock Market Analysis")
    print("="*60)
    print("\n✅ Server starting...")
    print("📱 Open your browser and go to:")
    print("\n   👉 http://127.0.0.1:5000\n")
    print("="*60 + "\n")
    app.run(debug=True, port=5000)
