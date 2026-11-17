import sqlite3
import uuid

connection = sqlite3.connect("queue.db")
cursor = connection.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS tasks
                  (id TEXT PRIMARY KEY, name TEXT, status TEXT)""")


def create_task():
    task_id = str(uuid.uuid4())

    cursor.execute("INSERT INTO tasks VALUES (?, ?, ?)",
                   (task_id, "Phone call", "pending"))
    connection.commit()

    print(f"Task added: {task_id}")


if __name__ == "__main__":
    create_task()
