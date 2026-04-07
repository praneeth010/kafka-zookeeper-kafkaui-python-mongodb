# Kafka Python MongoDB Project

## Steps to Run

1. Start services:
docker-compose up -d

2. Create topic:
docker exec -it kafka bash
kafka-topics --create --topic logs-topic --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1

3. Install dependencies:
pip install -r requirements.txt

4. Run consumer:
python consumer.py

5. Run producer:
python producer.py

6. Check MongoDB:
docker exec -it mongodb mongosh
use kafka_db
db.logs.find().pretty()


![alt text](image.png)


![alt text](image-1.png)


# Kafka + Zookeeper + Kafka UI + Python + MongoDB (Docker Compose)

## 📌 Overview

This project demonstrates a complete event-driven architecture using:

* Apache Kafka
* Zookeeper
* Kafka UI
* Python Producer & Consumer
* MongoDB

All services are containerized using Docker Compose.

---

## 🏗️ Architecture

Python Producer → Kafka → Python Consumer → MongoDB

---

## ⚙️ Tech Stack

* Kafka
* Zookeeper
* MongoDB
* Python (Kafka Producer & Consumer)
* Docker & Docker Compose

---

## 🚀 Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/<your-username>/kafka-zookeeper-kafkaui-python-mongodb.git
cd kafka-zookeeper-kafkaui-python-mongodb
```

### 2. Start Services

```bash
docker-compose up -d
```

### 3. Access Kafka UI

http://localhost:8080

---

## 📂 Project Structure

```
.
├── docker-compose.yml
├── producer/
│   └── producer.py
├── consumer/
│   └── consumer.py
└── requirements.txt
```

---

## 🔄 Workflow

1. Producer sends messages to Kafka topic
2. Consumer reads messages
3. Stores data into MongoDB

---

## 🧪 Example Use Case

* Real-time logging
* Event-driven systems
* Microservices communication

---

## 🛠️ Future Improvements

* Add REST API
* Add Kubernetes deployment
* Add monitoring (Prometheus + Grafana)

---

## 👨‍💻 Author

Praneeth
"# kafka-zookeeper-kafkaui-python-mongodb" 
