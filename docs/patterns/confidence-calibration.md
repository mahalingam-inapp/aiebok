# Confidence Calibration

## Situation

Among 100 labeled cases scored near 0.7, only 50 prove positive.

## Apply the pattern

Group predictions from a held-out workload into score ranges and compare the mean score with the observed event frequency.

## Trade-off

Calibration depends on the population and sample size. Ranking quality can stay high while probabilities become unreliable.

## Check the result

A report includes the 0.7 expected rate, the 0.5 observed rate, and the bin size. Reevaluate after changing the population.
