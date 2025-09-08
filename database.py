# database.py
import sqlite3

DB_NAME = "financial_game.db"

def create_tables():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    # Create scenarios table
    cur.execute('''CREATE TABLE IF NOT EXISTS scenarios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    description TEXT,
                    option_a TEXT,
                    option_b TEXT,
                    option_c TEXT,
                    score_a INTEGER DEFAULT 0,
                    score_b INTEGER DEFAULT 0,
                    score_c INTEGER DEFAULT 0
                )''')

    # Player progress
    cur.execute('''CREATE TABLE IF NOT EXISTS players (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    score INTEGER DEFAULT 0,
                    savings REAL DEFAULT 0,
                    debt REAL DEFAULT 0
                )''')

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()
    print("✅ Database setup completed!")
