# Quality Tier Routing

## Situation

The service handles routine drafts and policy advice. Only one route has met the minimum quality checks for policy advice.

## Apply the pattern

Filter routes by task eligibility and minimum quality before comparing cost. Define a fallback for cases where no route qualifies.

## Trade-off

Routing may reduce cost and create uneven service quality. Measure failure rates by workload and affected group.

## Check the result

Require the same policy-advice gate for all users. A cheaper tier that fails it cannot serve that task.
