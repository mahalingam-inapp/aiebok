"""Lab 1.4: The Mathematics Engineers Need"""

from math import hypot

def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))

def cosine(a, b):
    numerator = dot(a, b)
    lengths = hypot(*a) * hypot(*b)
    return numerator / lengths if lengths else None

query = (2, 1)
for name, v in {"A": (2, 0), "B": (0, 2), "C": (4, 2)}.items():
    print(name, "dot:", dot(query, v), "cosine:", round(cosine(query, v), 3))
assert cosine(query, (0, 0)) is None
assert abs(cosine(query, (4, 2)) - 1) < 1e-12
