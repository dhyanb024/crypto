from flask import Flask, render_template, jsonify, request
import requests

app = Flask(__name__)

COINGECKO_URL = "https://api.coingecko.com/api/v3/simple/price"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/price/<coin>', methods=['GET'])
def get_price(coin):
    params = {
        'ids': coin.lower(),
        'vs_currencies': 'usd'
    }
    response = requests.get(COINGECKO_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        if coin.lower() in data:
            return jsonify({
                'coin': coin.lower(),
                'price_usd': data[coin.lower()]['usd']
            })
        else:
            return jsonify({'error': 'Coin not found'}), 404
    return jsonify({'error': 'API fetch failed'}), 500

if __name__ == '__main__':
    app.run(port=5002,debug=True)
