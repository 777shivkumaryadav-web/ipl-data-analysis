import sqlite3

db = sqlite3.connect("ipl.db")
cols = [r[1] for r in db.execute("PRAGMA table_info(deliveries)")]
print("deliveries columns:", cols)

batter = "batter" if "batter" in cols else "batsman"
runs = "batsman_runs" if "batsman_runs" in cols else "batter_runs"

if batter not in cols or runs not in cols or "match_id" not in cols:
    print("Could not find the column names. Send me the list above.")
    raise SystemExit

print("\nTop 10 run scorers (JOIN):")
q1 = f"SELECT d.{batter}, SUM(d.{runs}) AS total_runs FROM deliveries d JOIN matches m ON d.match_id = m.id GROUP BY d.{batter} ORDER BY total_runs DESC LIMIT 10"
for row in db.execute(q1):
    print(row)

print("\nTotal runs scored in each season (JOIN):")
q2 = f"SELECT m.season, SUM(d.{runs}) AS total_runs FROM deliveries d JOIN matches m ON d.match_id = m.id GROUP BY m.season ORDER BY m.season"
for row in db.execute(q2):
    print(row)

db.close()