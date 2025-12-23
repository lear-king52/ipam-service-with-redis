# IPAM Server

A lightweight **IP Address Management (IPAM) server** built with **FastAPI**, **Docker SDK**, and **Redis** to allocate and manage **unique IP addresses** dynamically.  
The service is container-friendly and designed to work smoothly with Docker-based environments.

---

## 🚀 Features

- Dynamic IP allocation & release
- Ensures **unique IP assignment**
- Redis-backed storage (fast & persistent)
- Docker SDK integration
- RESTful API using FastAPI
- Python virtual environment support
- Easy to extend and containerize

---

## 🧰 Tech Stack

- **Python 3.10+**
- **FastAPI**
- **Docker SDK for Python**
- **Redis**
- **Uvicorn**
- **Virtual Environment (venv)**


 

 ## 📁 Project Structure

```text
.
├── main.py              # FastAPI application entry point
├── ipam.py              # IPAM logic (allocation & release)
├── requirements.txt     # Python dependencies
├── README.md            # Project documentation
├── .gitignore
└── venv/                # Python virtual environment



 ```   




 
 ## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/ipam-server.git
cd ipam-server

```  



## 2️⃣ Create & Activate Virtual Environment

```bash

python -m venv venv
source venv/bin/activate   # Linux / macOS
# venv\Scripts\activate    # Windows

```
 
## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt

```


## 4️⃣ Run Redis (Docker)
```bash
docker run -d \
  --name redis-ipam \
  -p 6379:6379 \
  redis:latest


```

## ▶️ Run the Application

```bash
uvicorn main:app --reload
Server will start at: http://127.0.0.1:8000 

```

<br>  
 
## 📡 API Endpoints


```bash

Allocate IP
POST /ip/allocate

Release IP
POST /ip/release

Health Check
GET /health

```

