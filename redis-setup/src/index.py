from flask import Flask, jsonify
import redis
from pymongo import MongoClient

app = Flask(__name__)

# Initialize database clients
redis_client = redis.Redis(
    host='localhost',
    port=6379,
    db=0,
    decode_responses=True
)
mongo_client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=2000)
db = mongo_client["my_mongo"]

@app.route('/')
def health_check():
    status = {
        "redis": "Disconnected",
        "mongodb": "Disconnected",
        "redis_value": None
    }
    
    try:
        # Check Redis
        if redis_client.ping():
            status["redis"] = "Connected"
            redis_client.set("app_status", "running")
            status["redis_value"] = redis_client.get("app_status")

        # Check MongoDB
        mongo_client.admin.command('ping')
        status["mongodb"] = "Connected"
        status["mongodb_database"] = db.name
        
        return jsonify(status)
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    print("Server starting! Access it at http://localhost:5000")
    app.run(host='0.0.0.0', port=5000)
