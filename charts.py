import sqlite3
import matplotlib.pyplot as plt

db = sqlite3.connect("ipl.db")

rows = db.execute("SELECT season, COUNT(*) FROM matches GROUP BY season ORDER BY season").fetchall()
plt.figure(figsize=(10, 5))
plt.bar([str(r[0]) for r in rows], [r[1] for r in rows])
plt.title("Matches played in each IPL season")
plt.xlabel("Season")
plt.ylabel("Matches")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("matches_per_season.png")
plt.close()

rows = db.execute("SELECT winner, COUNT(*) AS wins FROM matches WHERE winner IS NOT NULL GROUP BY winner ORDER BY wins DESC LIMIT 5").fetchall()
plt.figure(figsize=(10, 5))
plt.bar([r[0] for r in rows], [r[1] for r in rows])
plt.title("Top 5 IPL teams by wins")
plt.ylabel("Wins")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("top_teams.png")
plt.close()

db.close()
print("Done! Two chart files are saved.")