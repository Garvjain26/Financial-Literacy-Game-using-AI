import sqlite3
from scenarios import scenarios

DB_NAME = "financial_game.db"

def insert_scenarios():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    for s in scenarios:
        cur.execute("""
            INSERT INTO scenarios (description, option_a, option_b, option_c, score_a, score_b, score_c)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (s["description"], s["option_a"], s["option_b"], s["option_c"], s["score_a"], s["score_b"], s["score_c"]))

    conn.commit()
    conn.close()
    print("✅ Scenarios inserted successfully!")

if __name__ == "__main__":
    insert_scenarios()
