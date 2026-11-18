import pika
import json
import time

QUEUE_NAME = "tasks"
TASK_TIME = 30


def execute_task(task):
    print(f"[START] Task: {task['id']}")

    time.sleep(TASK_TIME)

    print(f"[DONE] Task: {task['id']}")


def callback(ch, method, properties, body):
    try:
        task = json.loads(body)

        execute_task(task)

        ch.basic_ack(delivery_tag=method.delivery_tag)

    except Exception as e:
        print(f"Task error: {e}")

        ch.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=True
        )


def consumer():
    credentials = pika.PlainCredentials(
        "guest",
        "guest"
    )

    connection = pika.BlockingConnection(
        pika.ConnectionParameters(
            host="rabbitmq",
            credentials=credentials,
            heartbeat=600
        )
    )

    channel = connection.channel()

    channel.queue_declare(
        queue=QUEUE_NAME,
        durable=True
    )

    channel.basic_qos(prefetch_count=1)

    channel.basic_consume(
        queue=QUEUE_NAME,
        on_message_callback=callback
    )

    print("Consumer started. Waiting for tasks...")

    channel.start_consuming()


if __name__ == "__main__":
    consumer()
