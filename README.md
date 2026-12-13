# IPL Data Analysis

SQL and Python analysis of IPL cricket matches (2008-2024), using the IPL Complete Dataset from Kaggle (by Prateek Bhardwaj).

## What I did
- Loaded matches and deliveries data into an SQLite database using pandas
- Wrote SQL queries (GROUP BY, WHERE, ORDER BY, JOIN) to answer cricket questions
- Made charts with matplotlib

## Questions answered
- How many matches were played in each season?
- Which teams have the most wins?
- Does winning the toss help win the match?
- Who has won Player of the Match most often?
- Who are the top 10 run scorers? (JOIN of matches and deliveries)

## Key findings
- Mumbai Indians has the most wins in the dataset (144 wins).
- The toss winner won the match in about 50.8 % of 1090 matches
- Player V Kohli has the most runs in IPL history (8014 runs).

## Charts
![Matches per season](matches_per_season.png)
![Top teams](top_teams.png)

## How to run
1. Download the dataset from Kaggle and put matches.csv and deliveries.csv in the project folder
2. pip install pandas matplotlib
3. python load.py
4. python query1.py, query2.py, query3.py, charts.py
