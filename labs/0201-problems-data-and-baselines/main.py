"""Lab 2.1: Problems, Data, and Baselines"""

from collections import Counter

# Separate earlier, labeled requests from the later evaluation cases.
training = ["routine", "urgent", "routine", "routine", "urgent"]
evaluation = ["urgent", "routine", "routine", "urgent", "routine", "routine"]
majority = Counter(training).most_common(1)[0][0]
correct = sum(label == majority for label in evaluation)
assert majority == "routine" and correct == 4
print(f"Predict {majority} for every case: {correct}/{len(evaluation)} correct.")
print("Urgent cases caught:", sum(label == "urgent" and majority == "urgent" for label in evaluation))
