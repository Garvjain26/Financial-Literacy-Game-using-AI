import sqlite3
import random
from llm_utils import get_llm_explanation  # Llama explanation function
from scenarios import scenarios          # Your predefined scenarios list
from typing import Tuple

DB_NAME = "financial_game.db"

# -------- Database Helpers --------
def ensure_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS players (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE,
        score INTEGER DEFAULT 0,
        savings INTEGER DEFAULT 0,
        debt INTEGER DEFAULT 0
    )
    """)
    conn.commit()
    conn.close()

def get_or_create_player(name: str) -> int:
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT id FROM players WHERE name = ?", (name,))
    row = cur.fetchone()
    if row:
        player_id = row[0]
        print(f"✅ Welcome back, {name} (ID: {player_id})")
    else:
        cur.execute("INSERT INTO players (name, score, savings, debt) VALUES (?, 0, 0, 0)", (name,))
        conn.commit()
        player_id = cur.lastrowid
        print(f"🎉 New player created: {name} (ID: {player_id})")
    conn.close()
    return player_id

def update_player(player_id: int, savings_delta: int, debt_delta: int, score_delta: int) -> None:
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        UPDATE players
        SET savings = savings + ?, debt = debt + ?, score = score + ?
        WHERE id = ?
    """, (savings_delta, debt_delta, score_delta, player_id))
    conn.commit()
    conn.close()

def get_player_summary(player_id: int):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT name, score, savings, debt FROM players WHERE id = ?", (player_id,))
    row = cur.fetchone()
    conn.close()
    return row  # Returns (name, score, savings, debt)

# -------- Scenario Helpers --------
def get_choice_text(scenario: dict, choice: str) -> str:
    return scenario.get(f"option_{choice.lower()}", "")

def get_choice_score(scenario: dict, choice: str) -> int:
    return int(scenario.get(f"score_{choice.lower()}", 0))

def default_money_effect(score_delta: int) -> (int, int): #or def improved_money_effect(player_id: int, score_delta: int) -> Tuple[int, int]:
    if score_delta >= 10:
        return (1500, 0)   # Positive → more savings
    if 1 <= score_delta <= 9:
        return (500, 0)
    if score_delta == 0:
        return (0, 0)
    if -5 <= score_delta <= -1:
        return (0, 500)
    return (0, 1000)

# -------- Game Loop --------
def play_game():
    ensure_db()

    player_name = input("Enter your player name: ").strip()
    while not player_name:
        player_name = input("Please enter a non-empty name: ").strip()

    player_id = get_or_create_player(player_name)
    print("\n📊 Starting your Financial Literacy Journey...\n")

    deck = scenarios[:]  # Copy and shuffle
    random.shuffle(deck)

    for s in deck:
        print("📌 Scenario:")
        print(s["description"])
        print(f"A. {s.get('option_a', '')}")
        print(f"B. {s.get('option_b', '')}")
        print(f"C. {s.get('option_c', '')}")

        choice = input("👉 Choose A/B/C: ").strip().upper()

        if choice not in {"A", "B", "C"}:
            print("❌ Invalid choice, skipping...\n")
            continue

        picked_text = get_choice_text(s, choice)
        score_delta = get_choice_score(s, choice)
        savings_delta, debt_delta = default_money_effect(score_delta)

        # Generate LLM explanation
        explanation = get_llm_explanation(s["description"], picked_text, score_delta)

        print("\n📖 Explanation:")
        print(explanation)

        update_player(player_id, savings_delta, debt_delta, score_delta)

        print(f"\n✅ You chose: {picked_text}")
        print(f"   → Score impact: {score_delta:+}, Savings change: {savings_delta:+}, Debt change: {debt_delta:+}\n")

    name, score, savings, debt = get_player_summary(player_id)
    print("\n🎯 GAME OVER")
    print(f"Player: {name}")
    print(f"Total Score: {score}")
    print(f"Savings: ₹{savings}")
    print(f"Debt: ₹{debt}")

# -------- Entry Point --------
if __name__ == "__main__":
    play_game()
