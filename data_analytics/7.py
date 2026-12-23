import numpy as np
from scipy import stats

table = np.array([
    [15, 9],
    [16, 15]
])

alpha = 0.05

chi2, p_value, dof, expected = stats.chi2_contingency(table, correction=False)
print("Chi2: ", round(chi2, 3))
print("P Value: ", round(p_value, 3))
print("DOF: ", dof)
print("Expected: ", np.round(expected, 2))

if p_value < alpha:
    print("Reject H0: promotion status depends on the original company")
else:
    print("Fail to reject H0: no evidence of bias between companies")