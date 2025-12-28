from fastapi import FastAPI
import pika
import json

app = FastAPI()

"""
Connect with rabbitmq container
opens tcp socket on host:port & makes a AMQP handshake

Blocking connection meaning python is blocked unti the handshake is ok.
"""


def get_connection():
    return pika.BlockingConnection(
        pika.ConnectionParameters(host="rabbitmq")
    )

@app.post("/send-task")
def send_task(message:str):
    connection = get_connection()
    channel = connection.channel()

    
    # Δημιουργία queue (idempotent)
    channel.queue_declare(queue="task_queue", durable=True)

    channel.basic_publish(
        exchange="",
        routing_key="task_queue",
        body=json.dumps({"message": message}),
        properties=pika.BasicProperties(
            delivery_mode=2  # persistent
        )
    )

    connection.close()
    return {"status": "Task sent", "message": message}   


