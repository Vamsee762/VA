from psycopg2.extras import RealDictCursor

class DBManager:
    def __init__(self, conn):
        self.conn = conn
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id SERIAL PRIMARY KEY,
            user_id INTEGER,
            task_name TEXT NOT NULL,
            time TEXT,
            duration TEXT,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """)
        self.conn.commit()

    def add_task(self, user_id, task_name, time=None, duration=None):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO tasks (user_id, task_name, time, duration) VALUES (%s, %s, %s, %s) RETURNING id;",
            (user_id, task_name, time, duration)
        )
        task_id = cursor.fetchone()[0]
        self.conn.commit()
        return task_id

    def load_tasks(self, user_id):
        cursor = self.conn.cursor(cursor_factory=RealDictCursor)
        cursor.execute("SELECT * FROM tasks WHERE user_id=%s ORDER BY time;", (user_id,))
        rows = cursor.fetchall()
        print("DBManager load_tasks rows:", rows)
        return rows


    def delete_task(self, task_id):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id=%s", (task_id,))
        self.conn.commit()
