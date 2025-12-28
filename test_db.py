from tasks.db import get_connection

def test_db_connection():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT 1;")
    print("DB Connected:", cur.fetchone())
    conn.close()

if __name__ == "__main__":
    test_db_connection()
