React (UI)
   ↓ HTTP
FastAPI (API)
   ↓ publish message
RabbitMQ (Broker)
   ↓ consume
Worker (Python consumer)


In general we want to use RabbitMQ so as to not block our API and work asynchronsoyly.

RabbitMQ basics: 
- Producer sends messages
- Consumer gets messages
- Queue is the message (task in our case) queue
- exchange : how the messages are routed
In this project : direct exchange


![here should be a diagram screenshot](image.png)



specifics:

- as package manager uv is used for much faster installation
create pyproject.toml -> uv.lock -> uv sync 

- pika is the python cliend for RabbitMQ which manages the connection via the AMQP protocol

