# Security Red-Team Assistant

## Goal

Tool-enabled assistant with sandbox and audit.

## Follow one request

Load authorized synthetic tests → replay locally against a scoped fixture → inspect denials → store minimal evidence.

## Replay a failure

Untrusted test content requests a write outside the fixture contract.

## Evidence to review

The sandbox or service authorization denies it and the destination remains unchanged.
