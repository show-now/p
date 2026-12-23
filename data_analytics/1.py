import pandas as pd

df = pd.read_csv("players_info.csv")

print("First 5 rows")
print(df.head())

print("Columns: ")
print(df.columns)

cols = ["Player_Name", "Gender", "Batting_Style", "Bowling_Style", "Position", "Country"]

for col in cols:
    prob_dist = df[col].value_counts(normalize=True).round(3)
    print(f"\n{col} Probability Distribution")
    print(prob_dist)
