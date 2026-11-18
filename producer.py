import pika
import uuid
import json

QUEUE_NAME = "tasks"


def create_task():
    credentials = pika.PlainCredentials("guest", "guest")

    connection = pika.BlockingConnection(
        pika.ConnectionParameters(
            host="rabbitmq",
            credentials=credentials
        )
    )

    channel = connection.channel()

    channel.queue_declare(
        queue=QUEUE_NAME,
        durable=True
    )

    task = {
        "id": str(uuid.uuid4()),
        "name": "Phone call"
    }

    channel.basic_publish(
        exchange="",
        routing_key=QUEUE_NAME,
        body=json.dumps(task),
        properties=pika.BasicProperties(
            delivery_mode=2
        )
    )

    print(f"Task added: {task['id']}")

    connection.close()


if __name__ == "__main__":
    create_task()
