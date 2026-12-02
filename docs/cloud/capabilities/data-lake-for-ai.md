# Data Lake for AI Training & Eval

## Capability

Durable storage for corpora, eval sets, and experiment artifacts.

## When to use

Use when datasets are large and shared across teams.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | S3 + Glue catalog |
| Azure | ADLS Gen2 + Unity catalog patterns |
| Google Cloud | GCS + BigQuery external tables |

## What to test

Register a dated source and one derived dataset. Record who can read them and show how lineage identifies both when a record must be removed.

## Common pitfalls

Missing ACLs on buckets containing sensitive fine-tune data.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
