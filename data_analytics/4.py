import pandas as pd
from scipy import stats

df = pd.read_csv("Mobile_Time_Minutes.csv")

sample = df['Mobile_Time_Minutes']          

t_stat, p_value = stats.ttest_1samp(sample, 144)

print("t-statistic =", round(t_stat, 4))
print("p-value =", round(p_value, 4))

alpha = 0.05

if p_value < alpha:
    print("Reject H0: mean time is significantly different from 144 minutes")
else:
    print("Fail to reject H0: no significant difference from 144 minutes")
