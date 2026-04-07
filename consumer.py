from kafka import KafkaConsumer
from pymongo import MongoClient
import json

# MongoDB connection (your local installed MongoDB)
client = MongoClient("mongodb://localhost:27017/")
db = client["kafka_db"]
collection = db["logs"]

# Kafka consumer
consumer = KafkaConsumer(
    'logs-topic',
    bootstrap_servers='192.168.88.110:9092',
    auto_offset_reset='earliest',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

print("Consuming messages...")

for message in consumer:
    data = message.value
    
    print("Received:", data)   # 👈 DEBUG
    
    collection.insert_one(data)   # 👈 SAVE
    
    print("Saved to MongoDB:", data)