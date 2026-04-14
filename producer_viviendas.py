from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda x: json.dumps(x).encode('utf-8')
)

while True:
    data = {
        "Neighborhood": random.choice(["NAmes", "CollgCr", "OldTown"]),
        "SalePrice": random.randint(50000, 300000)
    }

    producer.send('viviendas_topic', value=data)
    print("Enviado:", data)
    time.sleep(2)
    