# Hybrid Attention Backbones

## Core explanation

Hybrid backbones combine full attention with layers that use another mechanism, such as gated linear attention or a state-space model. Full-attention layers still allocate context-dependent KV cache during standard decoding.

## Example

A 32-layer hybrid with eight full-attention layers carries both growing KV state and per-sequence recurrent state.

## Check your understanding

Measure state memory by sequence length and include long-context tasks that require exact evidence retrieval.

## When to use

Use when long contexts make per-layer KV growth expensive.

## Limits

Require separate evidence for tasks that depend on exact long-range recall.

## Common failure modes

- Memory estimates overlook state that scales with the number of active sequences.

## Implementation check

- Account for recurrent state and full-attention KV separately.


## Related study

- [Run the course practicum](../../courses/sparse-model-architectures/index.md)
- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
