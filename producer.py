from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='192.168.88.110:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

levels = ["INFO", "ERROR", "WARNING"]

while True:
    data = {
        "level": random.choice(levels),
        "message": "User activity log",
        "user_id": random.randint(1000, 9999),
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }

    producer.send("logs-topic", data)
    print("Sent:", data)

    time.sleep(2)
