"""Lab 1.6: Engineering with Uncertainty"""

reports = [(0.92, True), (0.61, True), (0.48, False), (0.33, False)]

def count_cost(threshold):
    unnecessary = sum(score >= threshold and not urgent for score, urgent in reports)
    missed = sum(score < threshold and urgent for score, urgent in reports)
    return unnecessary, missed, 2 * unnecessary + 20 * missed

for threshold in (0.30, 0.50, 0.70, 0.95):
    print(threshold, count_cost(threshold))
assert count_cost(0.30) == (2, 0, 4)
assert count_cost(0.50) == (0, 0, 0)
assert count_cost(0.70) == (0, 1, 20)
