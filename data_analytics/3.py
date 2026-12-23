import pandas as pd

df = pd.read_csv("sat_score.csv")
total = len(df)

below_600 = (df["SAT_Score"] < 600).sum()
above_800 = (df["SAT_Score"] > 800).sum()

p_below_600 = below_600 / total
p_above_800 = above_800 / total

print("Total Students: ", total)
print("Students Scored below 600: ", below_600)
print("Students Scored above 800: ", above_800)
print("Probability of Students Scored below 600: ", p_below_600)
print("Probability of Students Scored above 800: ", p_above_800)

