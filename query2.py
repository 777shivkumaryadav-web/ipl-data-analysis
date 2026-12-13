import sqlite3

db = sqlite3.connect("ipl.db")

print("Top 5 teams by wins:")
q1 = "SELECT winner, COUNT(*) AS wins FROM matches WHERE winner IS NOT NULL GROUP BY winner ORDER BY wins DESC LIMIT 5"
for row in db.execute(q1):
    print(row)

q2 = "SELECT COUNT(*), SUM(CASE WHEN toss_winner = winner THEN 1 ELSE 0 END) FROM matches WHERE winner IS NOT NULL"
total, won = db.execute(q2).fetchone()
print("\nToss winner also won the match:", round(won * 100 / total, 1), "% of", total, "matches")

print("\nTop 5 Player of the Match winners:")
q3 = "SELECT player_of_match, COUNT(*) AS awards FROM matches WHERE player_of_match IS NOT NULL GROUP BY player_of_match ORDER BY awards DESC LIMIT 5"
for row in db.execute(q3):
    print(row)

db.close()