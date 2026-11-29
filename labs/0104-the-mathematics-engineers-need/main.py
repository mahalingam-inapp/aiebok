"""Lab 1.4: The Mathematics Engineers Need"""

import math

def cosine(u, v):
    if len(u) != len(v):
        raise ValueError("vectors must have the same dimension")
    norm = math.hypot(*u) * math.hypot(*v)
    return sum(x * y for x, y in zip(u, v)) / norm if norm else None

def softmax(xs):
    weights = [math.exp(x - max(xs)) for x in xs]
    return [weight / sum(weights) for weight in weights]

a, b = [3.0, 0.0, 1.0], [2.0, 0.0, 2.0]
scores = [cosine(a, b), cosine(a, a)]
assert cosine(a, [0.0] * len(a)) is None
print([round(score, 3) for score in scores])
print([round(weight, 3) for weight in softmax(scores)])
