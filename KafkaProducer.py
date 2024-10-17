import json
import random
import time
import datetime
from kafka import KafkaProducer

from MetingEvent import MetingEvent

print("Starting Kafka producer")

broker_address = "kafka:9092"
topic = "meting-data"





producer = KafkaProducer(
    bootstrap_servers=broker_address,
    key_serializer=str.encode,
    value_serializer=lambda x: json.dumps(x).encode('utf-8'))

while True:
    message = MetingEvent()
    print(f"Generated message: {message.__dict__}")
    try:
        producer.send(topic, key=str(message.type), value=message.__dict__).get(timeout=10)  # Wait for acknowledgment
    except Exception as e:
        print(f"Error sending message: {e}")

    producer.flush()
    print(f"Sent message: {message.__dict__}")
    time.sleep(1)
