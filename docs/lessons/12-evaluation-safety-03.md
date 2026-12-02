# Evaluation by System Stage

**Lesson ID:** `12-evaluation-safety-03`

## Objective

Evaluate ingestion, retrieval, generation, tools, agents, UX, latency, cost, and business outcomes separately and together.

## Read

- Primary: [Evaluation by System Stage](../books/10-evaluation-safety-and-governance/03-evaluation-by-system-stage.md)

## Core concepts

- [component evals](../concepts/cards/component-evals.md)
- [retrieval metrics](../concepts/cards/retrieval-metrics.md)
- [faithfulness](../concepts/cards/faithfulness.md)

## Exercise

Add a case with correct retrieval and an invalid response shape. Show the first failing stage, then compare that diagnosis with an overall pass count.

## Practice

- [Run the matching lab](../labs/1003-evaluation-by-system-stage.md).

## Check yourself

1. A correct source is absent from the top results. Which stage failed first?
2. The source is present but the final answer misstates its number. Where do you investigate next?
3. Why keep a full journey check alongside both stage checks?

??? question "Answer guidance"
    1. Retrieval, assuming the source was available and authorized.
    2. Check grounding and citation verification against the exact returned passage.
    3. Interactions can fail even when isolated components pass.
