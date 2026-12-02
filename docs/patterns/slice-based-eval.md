# Slice-Based Evaluation

## Situation

Overall recall is 83%, but one group records 5 correct detections among 11 actual positives.

## Apply the pattern

Retain labels for the relevant group and report its denominator and score separately. Define the action that follows failure or missing coverage.

## Trade-off

Small groups give uncertain estimates. Collect more representative labels before treating a difference as stable.

## Check the result

A 45% group recall is visible even under a strong average. A group with no labels is marked unevaluated.
