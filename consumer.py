import sqlite3
import time

DB = "queue.db"

INTERVAL = 5
TASK_TIME = 30


def get_task():
    connection = sqlite3.connect(DB, timeout=10)

    try:
        cursor = connection.cursor()

        cursor.execute("BEGIN IMMEDIATE")

        cursor.execute("SELECT id, name, status FROM tasks "
                       "WHERE status = 'pending' LIMIT 1")

        task = cursor.fetchone()

        if task is None:
            connection.commit()
            return None

        task_id, name, status = task

        cursor.execute("UPDATE tasks SET status = 'in_progress' WHERE id = ?",
                       (task_id,))
        connection.commit()

        return {"id": task_id, "name": name, "status": "in_progress"}

    except Exception:
        connection.rollback()

    finally:
        connection.close()


def finish_task(task_id):
    connection = sqlite3.connect(DB)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE tasks
            SET status = 'done'
            WHERE id = ?
        """, (task_id,))

        connection.commit()

    finally:
        connection.close()


def execute_task(task):
    print(f"[START] Task: {task['id']}")

    time.sleep(TASK_TIME)

    finish_task(task["id"])

    print(f"[DONE] Task: {task['id']}")


def consumer():
    print("Consumer started")

    while True:
        task = get_task()

        if task:
            execute_task(task)
        else:
            print("No more tasks in queue")
            time.sleep(INTERVAL)


if __name__ == "__main__":
    consumer()
