# Online Canary

## Situation

A new revision handles a small cohort. Its overall latency is acceptable but it fails on long requests.

## Apply the pattern

Assign the cohort in trusted routing, record the version served, and inspect the predeclared time and quality limits by cohort.

## Trade-off

Small samples can be noisy. Decide how much coverage is required and who can roll back before expanding.

## Check the result

The long-request failure triggers the stated gate. After rollback, the same request reaches the earlier revision and passes its smoke test.
