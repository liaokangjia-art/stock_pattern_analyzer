from flask import Flask, jsonify, request
import yfinance as yf

app = Flask(__name__)

@app.route('/stock', methods=['GET'])
def get_stock_price():
    ticker_symbol = request.args.get('ticker', 'AAPL') # Default to AAPL
    try:
        stock = yf.Ticker(ticker_symbol)
        price = stock.fast_info['last_price']
        return jsonify({"ticker": ticker_symbol, "price": round(price, 2)})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
