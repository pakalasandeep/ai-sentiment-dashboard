import psycopg2

conn = psycopg2.connect(
    dbname="sentiment_db",
    user="postgres",
    password="password",
    host="localhost"
)

def insert_result(text, sentiment):
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO sentiment_results (text, sentiment) VALUES (%s, %s)",
        (text, sentiment)
    )
    conn.commit()
    cur.close()