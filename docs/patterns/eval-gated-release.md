# Eval-Gated Release

## Situation

A candidate passes 99 routine requests and fails one required restricted-access case.

## Apply the pattern

Record case membership and evaluate the critical gate separately from the pooled rate. Hold the release when either gate fails.

## Trade-off

A strict gate needs trustworthy labels and coverage. Treat missing required cases as missing evidence.

## Check the result

The candidate stays on hold despite 99% overall success. A candidate with no critical cases evaluated also stays on hold.
