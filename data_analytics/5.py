import pandas as pd 
from scipy import stats

df = pd.read_csv("luggage.csv")

wingA = df["WingA"]
wingB = df["WingB"]

t_stat, p_value = stats.ttest_ind(wingA, wingB, equal_var=False)
print("t_stat: ", t_stat)
print("p_value: ", p_value)

alpha = 0.05

if p_value < alpha:
    print("Reject H0: mean time differs between Wing A and Wing B")
else:
    print("Failed to Reject H0: there is no significant difference between the wings")
