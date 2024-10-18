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
    event = MetingEvent()
    message_dict = event.to_dict()
    print(f"Generated message: {message_dict}")

    try:
        producer.send(topic, key=str(event.type.name), value=message_dict).get(timeout=10)  # Wait for acknowledgment
    except Exception as e:
        print(f"Error sending message: {e}")

    producer.flush()
    print(f"Sent message: {message_dict}")
    time.sleep(1)
