# End To End Evals

## Core explanation

End-to-end evals measure full pipeline outcomes on realistic inputs including latency and cost.

## Example

User question to cited answer passes only if retrieval, generation, and citation all succeed.

## Check your understanding

Run weekly end-to-end suite with production config hash in report.

## When to use

Use before every release, model swap, prompt change, or retrieval index migration.

## Limits

Skip aggregate-only metrics when slices or safety cases can hide regressions.

## Common failure modes

- Benchmark overfitting without production-like queries
- Stale eval sets that no longer match user behavior
- LLM judges drifting from human standards


## Related concepts

- [Component Evals](../../concepts/cards/component-evals.md)
- [Faithfulness](../../concepts/cards/faithfulness.md)
- [Retrieval Metrics](../../concepts/cards/retrieval-metrics.md)
- [Tool Success](../../concepts/cards/tool-success.md)

## Related chapters

- [03 Evaluation By System Stage](../../books/10-evaluation-safety-and-governance/03-evaluation-by-system-stage.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
