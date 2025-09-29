from flask import Flask, request, jsonify
import time

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    time.sleep(0.3)  # szimulált válaszidő
    return jsonify({"status": "success", "message": "Login successful", "user": data.get("email")})

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('query', '')
    time.sleep(0.4)
    return jsonify({"status": "success", "results": [f"{query} item {i}" for i in range(1, 6)]})

@app.route('/product', methods=['GET'])
def product():
    product_id = request.args.get('id', '0')
    time.sleep(0.2)
    return jsonify({"status": "success", "id": product_id, "name": f"Product {product_id}", "price": 99.99})

@app.route('/cart', methods=['POST'])
def cart():
    item = request.json.get('item', {})
    time.sleep(0.3)
    return jsonify({"status": "success", "message": f"Added to cart: {item}"})

@app.route('/checkout', methods=['POST'])
def checkout():
    time.sleep(0.5)
    return jsonify({"status": "success", "message": "Order placed", "order_id": 12345})

@app.route('/')
def home():
    return "Dummy API is running!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
