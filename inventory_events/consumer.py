import pika
import json

connection=pika.BlockingConnection(
    pika.ConnectionParameters('localhost'))

channel=connection.channel()

channel.queue_declare(queue='inventory')

def callback(ch,method,properties,body):

    data=json.loads(body)

    print("Inventory updated",data)

channel.basic_consume(
    queue='inventory',
    on_message_callback=callback,
    auto_ack=True)

print("Waiting events")

channel.start_consuming()