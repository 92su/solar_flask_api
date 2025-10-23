from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

# Temporary in-memory data storage
data_log = []

@app.route('/')
def home():
    return "☀️ Solar IoT Flask API is running successfully!"

@app.route('/data', methods=['POST'])
def receive_data():
    try:
        content = request.json
        content['timestamp'] = datetime.now().isoformat()
        data_log.append(content)
        print(f"✅ Data received: {content}")
        return jsonify({"message": "Data received successfully", "data": content}), 200
    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({"error": str(e)}), 400

@app.route('/data', methods=['GET'])
def get_data():
    return jsonify(data_log)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
