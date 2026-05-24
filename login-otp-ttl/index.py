from flask import Flask, jsonify, request
import redis
import random

app = Flask(__name__)

# Initialize database clients using the asyncio-compatible Redis client
redis_client = redis.Redis(
    host='localhost',
    port=6379,
    db=0,
    decode_responses=True
)

def otp_key(phone):
    return f"otp:{phone}"

@app.post('/otp')
def get_otp():
    phone = request.json.get('phone')
    otp = random.randint(100000, 999999)
    # Fixed syntax: ex=30 sets the TTL. Added await for async operation.
    redis_client.set(otp_key(phone), str(otp), ex=30) 
    return jsonify({'otp': otp}), 200

@app.post('/otp/verify')
def verify_otp():
    phone = request.json.get('phone')
    otp = request.json.get('otp')
    # Await the async get call
    stored_otp = redis_client.get(otp_key(phone))
    
    # Ensure we compare strings to strings
    if not stored_otp or str(otp) != stored_otp:
        return jsonify({'error': 'Invalid OTP'}), 400
    
    return jsonify({'message': 'OTP verified'}), 200

@app.get('/otp/<phone>/ttl')
def get_otp_ttl(phone):
    ttl = redis_client.ttl(otp_key(phone))
    return jsonify({'ttl': ttl}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)