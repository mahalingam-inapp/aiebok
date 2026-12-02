"""Lab 10.2: Metrics and Human Judgment"""

human = [1, 0, 1, 1]
judge = [1, 1, 1, 0]
agree = sum(h == j for h, j in zip(human, judge)) / len(human)
print({"agreement": round(agree, 2)})
