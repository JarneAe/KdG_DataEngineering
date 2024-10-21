import hashlib
import json
import time

from kafka import KafkaProducer

from MetingEvent import MetingEvent, MeasurementType

print("Starting Kafka producer")

broker_address = "kafka:9092"
topic = "meting-data"
num_partitions = len(
    MeasurementType) + 1  # This is higher that the number of partitions in the topic because otherwise the partitioning will not work


def get_partition(key):
    hash_value = int(hashlib.md5(key.encode('utf-8')).hexdigest(), 16)
    return hash_value % num_partitions


producer = KafkaProducer(
    bootstrap_servers=broker_address,
    key_serializer=str.encode,
    value_serializer=lambda x: json.dumps(x).encode('utf-8'))

while True:
    event = MetingEvent()
    message_dict = event.to_dict()
    key = str(event.type.name)
    print(f"Generated message: {message_dict}")

    partition = get_partition(key)

    try:
        producer.send(topic, key=key, value=message_dict, partition=partition).get(
            timeout=10)  # Wait for acknowledgment
    except Exception as e:
        print(f"Error sending message: {e}")

    producer.flush()
    print(f"Sent message: {message_dict}")
    time.sleep(1)
