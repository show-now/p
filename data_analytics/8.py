import pandas as pd
from scipy import stats

df = pd.read_csv("ANOVA.csv")

petrol = df[df["Fuel_Type"] == "Petrol"]["Carbon_Emission_gkm"]
diesel = df[df["Fuel_Type"] == "Diesel"]["Carbon_Emission_gkm"]
cng = df[df["Fuel_Type"] == "CNG"]["Carbon_Emission_gkm"]

f_stat, p_value = stats.f_oneway(petrol, diesel, cng)

print(f"F-Statistic: {f_stat}")
print(f"P-value: {p_value}")

alpha = 0.05
if p_value < alpha:
    print("Reject null hypothesis: Mean carbon emission differs significantly across fuel types")
else:
    print("Fail to reject null hypothesis. Mean carbon emission does not differs significantly across fuel types")