import pandas as pd
import sqlite3

db = sqlite3.connect("ipl.db")

for name in ["matches", "deliveries"]:
    df = pd.read_csv(name + ".csv")
    df.to_sql(name, db, if_exists="replace", index=False)
    print(name, "loaded:", df.shape)

db.close()