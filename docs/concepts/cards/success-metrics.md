# Success Metrics

## Core explanation

Success metrics tie releases to user-valued outcomes—task success, time saved, revenue—not model perplexity alone.

## Example

Deflect 20% of L1 tickets without increasing reopen rate defines success for support bot.

## Check your understanding

Pre-register primary and guardrail metrics before launch with target deltas.

## When to use

Use before every release, model swap, prompt change, or retrieval index migration.

## Limits

Skip aggregate-only metrics when slices or safety cases can hide regressions.

## Common failure modes

- Benchmark overfitting without production-like queries
- Stale eval sets that no longer match user behavior
- LLM judges drifting from human standards


## Related concepts

- [Baseline Workflow](../../concepts/cards/baseline-workflow.md)
- [Feasibility](../../concepts/cards/feasibility.md)
- [Jobs To Be Done](../../concepts/cards/jobs-to-be-done.md)
- [User Research](../../concepts/cards/user-research.md)

## Related chapters

- [01 Discovering The Right Problem](../../books/09-ai-software-and-product-engineering/01-discovering-the-right-problem.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
