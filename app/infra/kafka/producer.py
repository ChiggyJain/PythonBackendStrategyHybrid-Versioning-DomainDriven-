from confluent_kafka import Producer
from app.core.config import settings

producer = Producer({
    "bootstrap.servers": settings.kafka_bootstrap
})

def publish(topic: str, message: str):
    producer.produce(topic, message.encode())
    producer.flush()