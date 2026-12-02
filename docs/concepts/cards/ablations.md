# Ablations

## Core explanation

Ablations remove components to measure contribution—essential for judging which mechanism drives reported gains.

## Example

Paper claims graph RAG helps; ablation removing graph should show drop if claim holds.

## Check your understanding

Require ablation table or run own component removal on reproduction attempt.

## When to use

Use before every release, model swap, prompt change, or retrieval index migration.

## Limits

Skip aggregate-only metrics when slices or safety cases can hide regressions.

## Common failure modes

- Benchmark overfitting without production-like queries
- Stale eval sets that no longer match user behavior
- LLM judges drifting from human standards


## Related concepts

- [Benchmarks](../../concepts/cards/benchmarks.md)
- [Primary Sources](../../concepts/cards/primary-sources.md)
- [Reproduction](../../concepts/cards/reproduction.md)
- [Technology Forecasting](../../concepts/cards/technology-forecasting.md)

## Related chapters

- [06 How To Track The Frontier](../../books/13-multimodal-and-frontier-systems/06-how-to-track-the-frontier.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
