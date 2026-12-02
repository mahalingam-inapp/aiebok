# Metadata Filter First

## Situation

A payroll record is the closest vector match to an employee's query. That employee may see only the public policy.

## Apply the pattern

Derive scope from authenticated identity and apply access filters before any result reaches the model or user.

## Trade-off

Restrictive filters can leave too few candidates. Measure recall over the permitted set and use an explicit no-evidence result.

## Check the result

The permitted policy can be returned. The payroll text and its citation never enter the assistant context.
