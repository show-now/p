import pandas as pd 
from scipy import stats

df = pd.read_csv("Concrete.csv") 
day_2 = df["Day_2"]
day_7 = df["Day_7"]

t_stat, p_value = stats.ttest_rel(day_2, day_7, alternative="less") 

print("T Stats: ", t_stat)
print("P Value: ", p_value)

alpha = 0.01

if p_value < alpha:
    print("Reject H0: day 2 strength is significantly lower than day 7")
else:
    print("Failed to Reject H0: there is no significant evidence that day 2 is lower")