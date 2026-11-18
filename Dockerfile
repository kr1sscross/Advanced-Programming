FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY consumer.py .
COPY producer.py .
COPY multi_tasks_queue.py .

CMD ["python", "consumer.py"]
