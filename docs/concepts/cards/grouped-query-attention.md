# Grouped Query Attention

## Core explanation

Grouped-query attention shares one key and value head among multiple query heads. It reduces KV storage relative to multi-head attention at the same sequence length, head dimension and precision.

## Example

A layer with 32 query heads and 8 KV heads stores one quarter of the conventional per-token KV elements, before overhead.

## Check your understanding

Measure cache memory and long-context task quality at equal workload and decoding settings.

## When to use

Use when KV memory or bandwidth constrains decoding.

## Limits

Avoid assuming a checkpoint trained with independent KV heads can be converted without quality evaluation.

## Common failure modes

- More contexts fit in memory but long-context quality drops.

## Implementation check

- Count KV heads, not query heads, when estimating cached elements.


## Related study

- [Run the course practicum](../../courses/sparse-model-architectures/index.md)
- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
