import pika
import json

connection = pika.BlockingConnection(
    pika.ConnectionParameters('localhost'))

channel = connection.channel()

channel.queue_declare(queue='inventory')

data={"product_id":1,"qty":1}

channel.basic_publish(
    exchange='',
    routing_key='inventory',
    body=json.dumps(data)
)

print("Order sent")