# Virus Infections

# Say you are workin with the WHO to plan a
# Response to the initial conditions of a virus:
# Two exposed groups
#  - P1: 50 people, each independently infected with p = 0.1
#  - P2: 100 people, each independently infected with p = 0.4
# Question: Probability of more than 40 infections?


# P(P1 + P1 > 40) = 1 - P(P1 + P2 <= 40)
# - P(P1 + P2 = 0) : P(P1 = 0 & P2 = 0)
# - P(P1 + P2 = 1) : P(P1 = 0 & P2 = 1) + P(P1 = 1 & P2 = 0)
# - P(P1 + P2 = 2) : 
# - P(P1 + P2 = 3)
# - P(P1 + P2 = 4)
# ...
# - P(P1 + P2 = 39)
# - P(P1 + P2 = 40)

from scipy import stats
P1 = stats.binom(50, 0.1)
P2 = stats.binom(100, 0.4)

p = 0
for i in range(0, 40):
    print(i, end=':')
    for j in range(0, i+1):
        print(f"({j},{i-j})", end=',')
        p += (P1.pmf(j)*P2.pmf(i-j))
    print()
print(f"complement: {p}")
print(f"probability: {1-p}")

## or we can use poison, normal approximation
# A ~ Bin(50, 0.1) ~~ X ~ N(5, 4.5)
# B ~ Bin(100, 0.4) ~~ Y ~ N(40, 24)
# What is P(>= 40 people infected)?
# P(A+B >= 40) ~~ P(X+Y>=39.5)
# X+Y = W ~ N(5+40=45, 4.5+24 =28.5)
# P(W > 39.5) = 1 - P(39.5) = 1 - Fx(39.5) = 1 - phi(39.5-45/(28.5)^0.5) 
# ~~ 0.8485