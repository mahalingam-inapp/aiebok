# Prompt Context Service

## Goal

Versioned prompts, memory policies, and token budgets.

## Follow one request

Load required instructions and user input → add permitted evidence and memory within budget → serialize sections.

## Replay a failure

The required sections exceed the window.

## Evidence to review

The service returns a packing error without silently discarding policy or user intent.
