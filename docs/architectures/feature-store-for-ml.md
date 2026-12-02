# Feature Store for ML

## Goal

Consistent features between training and serving.

## Follow one request

Materialize timestamped features → join as of prediction time for training → serve matching feature definitions.

## Replay a failure

A later value leaks into an earlier training record.

## Evidence to review

A point-in-time test rejects the future value and the same raw input yields comparable offline and online features.
