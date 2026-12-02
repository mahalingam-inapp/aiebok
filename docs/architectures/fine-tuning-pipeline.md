# Fine-Tuning Pipeline

## Goal

Data cards, training, eval, and registry.

## Follow one request

Version and split data → train an adapter → compare with the fixed baseline → register an approved artifact.

## Replay a failure

Duplicate examples appear across training and evaluation.

## Evidence to review

The split check catches the duplicates and evaluation is repeated on isolated data before release.
