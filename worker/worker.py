import pika
import json
import time

def connect_to_rabbitmq():
    while True:
        try:
            print("⏳ Trying to connect to RabbitMQ...")
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(
                    host="rabbitmq",
                    heartbeat=600,
                    blocked_connection_timeout=300
                ))

            print("✅ Connected to RabbitMQ", flush=True)           
            return connection
        

        except pika.exceptions.AMQPConnectionError:
            print("❌ RabbitMQ not ready, retrying in 5 seconds...", flush=True)
            time.sleep(5)




def callback(ch, method, properties, body):
    try:
        data = json.loads(body)
        print("📩 Received and parsed:", data)
        
        """here could have all the processing.."""
        time.sleep(3)

        print("✅ Done", flush=True)
        ch.basic_ack(delivery_tag=method.delivery_tag)
   
    except json.JSONDecodeError:
        print("❌ Failed to parse JSON")
        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)
    except Exception as e:
        print(f"❌ Error processing message: {e}")
        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)

print("🚀 Worker starting...", flush=True)

connection = connect_to_rabbitmq()
channel = connection.channel()

channel.queue_declare(queue="task_queue", durable=True)
channel.basic_qos(prefetch_count=1)

channel.basic_consume(
    queue="task_queue",
    on_message_callback=callback
)

print("👷 Worker waiting for messages...")
channel.start_consuming()




     
            