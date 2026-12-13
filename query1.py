import sqlite3

db = sqlite3.connect("ipl.db")

print("Matches played in each season:")
q1 = "SELECT season, COUNT(*) AS total_matches FROM matches GROUP BY season ORDER BY season"
for row in db.execute(q1):
    print(row)

print("\nTop 5 cities by number of matches:")
q2 = "SELECT city, COUNT(*) AS total FROM matches GROUP BY city ORDER BY total DESC LIMIT 5"
for row in db.execute(q2):
    print(row)

db.close()