"""Lab 1.5: Learning and Generalization"""

train = [(1, 2), (2, 4), (3, 6)]
held_out = [(4, 8), (5, 10)]

known = dict(train)
slope = sum(x * y for x, y in train) / sum(x * x for x, _ in train)

def mse(predict, rows):
    return sum((predict(x) - y) ** 2 for x, y in rows) / len(rows)

lookup = lambda x: known.get(x, 0)
line = lambda x: slope * x
for name, model in [("lookup", lookup), ("line", line)]:
    print(name, "train:", mse(model, train), "held out:", mse(model, held_out))
assert mse(lookup, held_out) == 82
assert mse(line, held_out) == 0
