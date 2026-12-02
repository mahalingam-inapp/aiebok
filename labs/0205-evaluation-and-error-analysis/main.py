"""Lab 2.5: Evaluation and Error Analysis"""

confusion = {"TP": 40, "FP": 15, "FN": 8, "TN": 137}
def metrics(c):
    predicted_positive = c["TP"] + c["FP"]
    actual_positive = c["TP"] + c["FN"]
    precision = c["TP"] / predicted_positive if predicted_positive else None
    recall = c["TP"] / actual_positive if actual_positive else None
    return precision, recall
slice_b = {"TP": 5, "FP": 12, "FN": 6, "TN": 20}
other = {outcome: confusion[outcome] - slice_b[outcome] for outcome in confusion}
assert all(count >= 0 for count in other.values())
for name, counts in (("Overall", confusion), ("Group B", slice_b)):
    precision, recall = metrics(counts)
    print(f"{name}: precision {precision:.1%}, recall {recall:.1%}")
