import mysql.connector

class Database:
    def __init__(self):
        self.connection = mysql.connector.connect(
            host="localhost",
            user="nimish",
            password="",          # nimish has NO password
            database="word_counter_db"
        )
        self.create_table()

    def create_table(self):
        cursor = self.connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS word_counts (
                word VARCHAR(255) PRIMARY KEY,
                frequency INT NOT NULL
            )
        """)
        self.connection.commit()
        cursor.close()

    def insert_word_counts(self, word_dict):
        cursor = self.connection.cursor()
        for word, freq in word_dict.items():
            cursor.execute("""
                INSERT INTO word_counts (word, frequency)
                VALUES (%s, %s)
                ON DUPLICATE KEY UPDATE frequency = %s
            """, (word, freq, freq))
        self.connection.commit()
        cursor.close()

    def get_results_from_db(self, limit=100):
        cursor = self.connection.cursor()
        cursor.execute("""
            SELECT word, frequency
            FROM word_counts
            ORDER BY frequency DESC
            LIMIT %s
        """, (limit,))
        results = cursor.fetchall()
        cursor.close()
        return results

    def clear_all_data(self):
        cursor = self.connection.cursor()
        cursor.execute("DELETE FROM word_counts")
        self.connection.commit()
        cursor.close()
