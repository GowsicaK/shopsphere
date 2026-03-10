from rest_framework.decorators import api_view
from rest_framework.response import Response
import stripe
import pika
import json

stripe.api_key="sk_test_key"

@api_view(['POST'])

def checkout(request):

    price=request.data['price']

    payment=stripe.PaymentIntent.create(
        amount=int(price*100),
        currency='usd'
    )

    connection=pika.BlockingConnection(pika.ConnectionParameters('localhost'))
    channel=connection.channel()

    channel.queue_declare(queue='orders')

    channel.basic_publish(
        exchange='',
        routing_key='orders',
        body=json.dumps(request.data)
    )

    return Response({"client_secret":payment.client_secret})