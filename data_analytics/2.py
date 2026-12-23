from math import comb

n = 10
p = 0.8

all_buys = p ** n

at_most_7_buys = 0
for k in range(0, 8):
    prob = comb(n, k) * (p ** k) * ((1 - p) ** (n - k))
    at_most_7_buys += prob

print("Probability of all buys: ", round(all_buys, 6))
print("Probability of at most 7 buys: ", round(at_most_7_buys, 6))
