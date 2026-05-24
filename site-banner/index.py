from flask import Flask, jsonify, request
import redis

app = Flask(__name__)

# Initialize database clients
redis_client = redis.Redis(
    host='localhost',
    port=6379,
    db=0,
    decode_responses=True
)

BANNER_KEY = "app:banner"

@app.route('/')
def index():
    return jsonify({
        "service": "Banner API",
        "redis_connected": redis_client.ping()
    }), 200

@app.get("/banner")
def get_banner():
    banner = redis_client.get(BANNER_KEY)
    if banner:
        return jsonify({"banner": banner}), 200
    return jsonify({"error": "Banner not found"}), 404

@app.post("/banner")
def set_banner():
    data = request.get_json()
    if not data or "banner" not in data:
        return jsonify({"error": "Payload must include 'banner'"}), 400
    
    redis_client.set(BANNER_KEY, data["banner"])
    return jsonify({"status": "success", "message": "Banner updated"}), 200

@app.delete("/banner")
def delete_banner():
    redis_client.delete(BANNER_KEY)
    return jsonify({"status": "success", "message": "Banner deleted"}), 200

@app.get("/banner/exists")
def check_banner():
    exists = redis_client.exists(BANNER_KEY)
    return jsonify({"exists": bool(exists)}), 200

if __name__ == "__main__":
    print("Banner service starting on http://localhost:5000")
    app.run(host='0.0.0.0', port=9000)