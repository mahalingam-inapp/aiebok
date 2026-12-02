# Fallback Cascade

## Situation

The primary policy service times out. A backup is faster but is approved for public data only.

## Apply the pattern

Apply the same data and quality constraints to every route before using it. Return a manual handoff when no eligible route remains.

## Trade-off

Every attempted route consumes time and cost. Account for both in the deadline and outcome report.

## Check the result

A public request may use the backup. A restricted request stays in the approved region and does not reach it.
