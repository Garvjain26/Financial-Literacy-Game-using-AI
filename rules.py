import sqlite3

DB_NAME = "financial_game.db"

def apply_choice(player_id, scenario_id, choice):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    # Fetch scenario details
    cur.execute("SELECT * FROM scenarios WHERE id=?", (scenario_id,))
    scenario = cur.fetchone()

    if not scenario:
        print("❌ Scenario not found")
        return

    # Map choice to score
    choice_map = {"A": (2, 5), "B": (3, 6), "C": (4, 7)}
    desc_idx, score_idx = choice_map[choice.upper()]
    description = scenario[desc_idx]
    score_change = scenario[score_idx]

    # Update player
    cur.execute("SELECT score, savings, debt FROM players WHERE id=?", (player_id,))
    player = cur.fetchone()

    if not player:
        print("❌ Player not found")
        return

    new_score = player[0] + score_change
    new_savings = player[1]
    new_debt = player[2]

    # Example: adjust savings/debt
    if score_change > 0:
        new_savings += 1000  # reward
    else:
        new_debt += 500  # penalty

    cur.execute("UPDATE players SET score=?, savings=?, debt=? WHERE id=?",
                (new_score, new_savings, new_debt, player_id))

    conn.commit()
    conn.close()

    print(f"✅ Choice '{choice}' applied! Score: {new_score}, Savings: {new_savings}, Debt: {new_debt}")
