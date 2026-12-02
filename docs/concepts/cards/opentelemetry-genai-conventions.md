# Opentelemetry Genai Conventions

## Core explanation

OpenTelemetry GenAI semantic conventions define shared telemetry names for generative AI operations. Instrumentation and exporter versions affect field behavior, especially for optional content capture.

## Example

Two services record retrieval and generation operations in a shared trace without collecting raw prompts.

## Check your understanding

Pin the convention version, verify parent span links, and inspect the exported fields for accidental content.

## When to use

Use when traces need to interoperate across instrumentation and monitoring backends.

## Limits

Check backend capabilities for evaluation datasets, labels, and review workflows.

## Common failure modes

- An exporter captures payload fields that the application did not intend to share.

## Implementation check

- Pin semantic-convention versions and inspect exported span fields.


## Related study

- [Run the course practicum](../../courses/langsmith-observability-and-evals/index.md)
- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
