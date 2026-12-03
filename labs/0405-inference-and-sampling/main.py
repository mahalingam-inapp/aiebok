"""Lab 4.5: Inference and Sampling"""

from math import exp, isfinite
from random import Random

def probabilities(logits, temperature):
    if temperature <= 0 or not isfinite(temperature):
        raise ValueError("temperature must be finite and positive")
    largest = max(logits)
    weights = [exp((value - largest) / temperature) for value in logits]
    total = sum(weights)
    return [weight / total for weight in weights]

logits = [2.0, 1.0, 0.5, 0.1]
cold = probabilities(logits, 0.5)
warm = probabilities(logits, 2.0)
assert cold[0] > warm[0]
assert abs(sum(warm) - 1) < 1e-12
assert probabilities([1.0, 1.0], 0.5) == probabilities([1.0, 1.0], 2.0)
print("Cold:", [round(p, 3) for p in cold])
print("Warm:", [round(p, 3) for p in warm])
print("One reproducible warm draw:", Random(7).choices(range(len(logits)), weights=warm)[0])
