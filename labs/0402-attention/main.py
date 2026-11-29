"""Lab 4.2: Attention"""

from math import exp, sqrt

query = (1, 0)
keys = [(1, 0), (0, 1), (1, 0)]
values = [10, 2, 99]
allowed = [True, True, False]
scores = [sum(q * k for q, k in zip(query, key)) / sqrt(len(query)) for key in keys]
largest = max(score for score, keep in zip(scores, allowed) if keep)
weights = [exp(score - largest) if keep else 0 for score, keep in zip(scores, allowed)]
weights = [weight / sum(weights) for weight in weights]
assert weights[2] == 0
print("attention output", round(sum(w * v for w, v in zip(weights, values)), 3))
