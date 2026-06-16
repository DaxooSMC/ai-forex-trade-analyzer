import requests

def analyze_trade(chart_description):

    prompt = f"""
You are a professional ICT and Price Action trader.

Analyze the chart information provided.

Return:

1. Trend
2. Market Structure
3. Higher Highs / Lower Lows
4. Support Zones
5. Resistance Zones
6. Breakout Analysis
7. Pullback Analysis
8. Liquidity Sweep Possibility
9. Buy / Sell / No Trade Bias
10. Risk Rating
11. Detailed Reasoning

IMPORTANT:
Do NOT invent exact price levels.
Only discuss price action based on the information provided.
"""

    response = requests.post(
        "http://host.docker.internal:11434/api/generate",
        json={
            "model": "llama3.2:1b",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]