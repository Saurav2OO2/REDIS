# Redis & MongoDB Flask Integration Projects

This repository contains a collection of micro-services built with Flask that demonstrate various integration patterns with Redis and MongoDB, focusing on caching, real-time data storage, and TTL (Time-To-Live) mechanisms.

## Project Structure

### 1. Redis Setup (`/redis-setup`)
- **Path**: `c:\Users\saurav\redis\redis-setup\src\index.py`
- **Description**: A connectivity health-check service. It validates that both the Redis and MongoDB containers are reachable.
- **Endpoint**: `GET /` - Returns the connection status and database names.
- **Port**: 5000

### 2. Site Banner API (`/site-banner`)
- **Path**: `c:\Users\saurav\redis\site-banner\index.py`
- **Description**: Demonstrates simple Key-Value storage in Redis to manage a dynamic site-wide banner message.
- **Endpoints**:
    - `GET /banner`: Retrieve current banner.
    - `POST /banner`: Update banner text.
    - `DELETE /banner`: Remove the banner.
    - `GET /banner/exists`: Check if a banner is set.
- **Port**: 9000

### 3. Login OTP with TTL (`/login-otp-ttl`)
- **Path**: `c:\Users\saurav\redis\login-otp-ttl\index.py`
- **Description**: Implements a secure One-Time Password (OTP) system. It uses Redis expiration (`ex=30`) to ensure OTPs automatically vanish after 30 seconds.
- **Endpoints**:
    - `POST /otp`: Generates and stores a 6-digit OTP for a phone number.
    - `POST /otp/verify`: Validates a provided OTP against the store.
    - `GET /otp/<phone>/ttl`: Checks how many seconds are left before the OTP expires.
- **Port**: 5001

---

## Infrastructure: Docker Compose

The `docker-compose.yml` file orchestrates the backend requirements:

- **Redis Service**: 
    - Image: `redis:7-alpine` (Lightweight version).
    - **Persistence**: Uses `--appendonly yes` to ensure data is saved to disk.
    - **Volume**: `redis-data` ensures data persists even if the container is deleted.
    - **Port**: `6379`.

- **MongoDB Service**:
    - Image: `mongo:latest`.
    - **Initialization**: Automatically creates a database named `my_mongo`.
    - **Volume**: `mongo-data` for persistent document storage.
    - **Port**: `27017`.

---

## How to Run

### Prerequisites
- Docker and Docker Compose installed.
- Python 3.x installed.
- Required Python packages: `flask`, `redis`, `pymongo`.

### Step 1: Start Databases
Navigate to the root directory and start the containers:
```bash
docker-compose up -d
```

### Step 2: Install Dependencies
```bash
pip install flask redis pymongo
```

### Step 3: Run the Services
Open separate terminals for each service:

**Service 1 (Health Check):**
```bash
python c:\Users\saurav\redis\redis-setup\src\index.py
```
**Service 2 (Banner API):**
```bash
python c:\Users\saurav\redis\site-banner\index.py
```
**Service 3 (OTP Service):**
```bash
python c:\Users\saurav\redis\login-otp-ttl\index.py
```
