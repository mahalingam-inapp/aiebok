# Opentelemetry Genai Conventions

**Purpose:** Reference card for **opentelemetry genai conventions** used across AIEBOK books and knowledge areas.

## Core explanation

OpenTelemetry GenAI semantic conventions define shared telemetry names for generative AI operations. Instrumentation and exporter versions affect field behavior, especially for optional content capture.

## Example

Two services record retrieval and generation operations in a shared trace without collecting raw prompts.

## When to use

Use when traces need to interoperate across instrumentation and monitoring backends.

## When not to use

Check backend capabilities for evaluation datasets, labels, and review workflows.

## Engineering checklist

- Pin semantic-convention versions and inspect exported span fields.

## Evidence of understanding

Pin the convention version, verify parent span links, and inspect the exported fields for accidental content.

## Common failure modes

- An exporter captures payload fields that the application did not intend to share.

## Trade-offs

No mechanism is universal. Compare opentelemetry genai conventions against a simpler baseline on normal, boundary, and adversarial cases before adding operational complexity.

## Related study

- [Run the course practicum](../../courses/langsmith-observability-and-evals/index.md)
- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
- Run the matching chapter lab under `labs/` when available
