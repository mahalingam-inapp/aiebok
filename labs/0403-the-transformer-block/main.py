"""Lab 4.3: The Transformer Block"""

from math import exp, sqrt

def layer_normalize(row):
    mean = sum(row) / len(row)
    variance = sum((value - mean) ** 2 for value in row) / len(row)
    return [(value - mean) / sqrt(variance + 1e-5) for value in row]

def add_rows(left, right):
    return [a + b for a, b in zip(left, right, strict=True)]

def causal_attention(rows, heads):
    # Use identity projections for Q, K, V and the combined output.
    width = len(rows[0])
    if heads <= 0 or width % heads:
        raise ValueError("width must be divisible by a positive head count")
    depth = width // heads
    updates = []
    for i, row in enumerate(rows):
        merged = []
        for head in range(heads):
            start = head * depth
            stop = start + depth
            query = row[start:stop]
            visible = [key[start:stop] for key in rows[:i + 1]]
            scores = [sum(q * k for q, k in zip(query, key)) / sqrt(depth)
                      for key in visible]
            peak = max(scores)
            weights = [exp(score - peak) for score in scores]
            total = sum(weights)
            merged.extend(sum(w * value for w, value in zip(weights, column)) / total
                          for column in zip(*visible))
        updates.append(merged)
    return updates

def feed_forward(row):
    # Fixed position-wise weights expand width d to 2d, then project to d.
    positive = [max(0, value) for value in row]
    negative = [max(0, -value) for value in row]
    return [0.5 * a + 0.25 * b for a, b in zip(positive, negative)]

def block(rows, heads):
    normalized = [layer_normalize(row) for row in rows]
    attention = causal_attention(normalized, heads)
    stream = [add_rows(row, update) for row, update in zip(rows, attention)]
    return [add_rows(row, feed_forward(layer_normalize(row))) for row in stream]

length, width, heads = 4, 8, 2
inputs = [[(position + 1) * (feature + 1) / 10 for feature in range(width)]
          for position in range(length)]
output = block(inputs, heads)
changed_last = [*inputs[:-1], inputs[-1][::-1]]
assert len(output) == length and all(len(row) == width for row in output)
assert output != inputs
assert block(changed_last, heads)[:-1] == output[:-1]
assert block(changed_last, heads)[-1] != output[-1]
print(f"Input/output: {length} × {width}; each head: {length} × {width // heads}")
print("Earlier positions match after changing the last token.")
