# 5.6 — Prompt and Context Operations

<p class="study-position" data-course="05-prompt-and-context-engineering" data-lecture="06-prompt-and-context-operations.md">Trust and prompt operations · Lecture 6 of 6</p>

[← Context Failure and Security](05-context-failure-and-security.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Instructions and output contracts**

    - [Instructions That Work](01-instructions-that-work.md)
    - [Structured Generation](02-structured-generation.md)

    **Context and memory**

    - [Context Construction](03-context-construction.md)
    - [Conversation and Memory](04-conversation-and-memory.md)

    **Trust and prompt operations**

    - [Context Failure and Security](05-context-failure-and-security.md)
    - **Prompt and Context Operations** (current)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/05-prompt-and-context-engineering.ipynb){ download } · Use the exercise under **Lecture 06**.

## Before you begin

- Course 04 or equivalent experience
- Model inference
- Tokens and context windows

## Why this chapter exists

Version prompts, trace context, cache safely, run regressions, compare variants, and monitor cost and quality.

## Save the evidence for the next revision

A prompt edit shortens drafts. The operator notices that follow-up messages now omit the uncertainty marker on pending dates.

Version the prompt, input fixture, output validation, and reviewer decision together. Put pending-date cases in a release suite and restore the previous configuration if a critical field regresses.

!!! note "Enduring principle"
    Context changes are software changes and require evidence, review, and rollback.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Prompt revision</li><li>Replay fixed cases</li><li>Compare metrics</li><li>Promote or restore</li></ol>

## Core concepts

### Prompt Versioning

Prompt versioning tracks template changes with IDs, authors, and diffs like code. Unversioned prompt edits cause silent regressions impossible to roll back. See the [Prompt Versioning concept card](../../concepts/cards/prompt-versioning.md).

**Example:** Prompt v2.3.1 changes abstention wording—eval must compare v2.3.0 versus v2.3.1 before deploy.

**Evidence of understanding:** Store prompt hash on every trace and correlate with quality metrics by version.

### Context Traces

Context traces log the assembled prompt sections, token counts, and sources for debugging and compliance. They make probabilistic failures reproducible. See the [Context Traces concept card](../../concepts/cards/context-traces.md).

**Example:** Replaying a failed answer with its trace shows whether retrieval or ranking dropped the key passage.

**Evidence of understanding:** Sample 1% of requests with full traces retained for 30 days minimum.

### Caching

Caching stores prompt prefixes, embeddings, or completions to cut latency and cost. Cache keys must include model version and prompt hash to avoid stale wrong answers. See the [Caching concept card](../../concepts/cards/caching.md).

**Example:** Caching the system prompt KV states saves compute on every request with identical instructions.

**Evidence of understanding:** Measure cache hit rate and verify cache invalidation when prompt version changes.

### A/B Tests

A/B tests compare prompt or context variants on live traffic with guardrail metrics. They need sufficient power and ethical review for user-facing experiments. See the [A/B Tests concept card](../../concepts/cards/a-b-tests.md).

**Example:** Testing two retrieval packing orders measures answer quality impact on 5% of queries.

**Evidence of understanding:** Pre-register primary metric, minimum detectable effect, and stopping rules before launch.

### Regression Evaluation

Regression evaluation re-runs fixed test suites after prompt or context changes to catch quality drops. It complements aggregate monitoring with known hard cases. See the [Regression Evaluation concept card](../../concepts/cards/regression-evaluation.md).

**Example:** A 30-case eval set includes injection attempts and acronym queries that must never regress.

**Evidence of understanding:** Block release if any P0 case fails or overall score drops more than two points.

## Worked example

**Situation:** Prompt engineers ship weekly tweaks without regression tests; production quality swings unpredictably.

**Baseline:** Edit prompts in production with no version control or eval trail.

**Application:** Version prompts in git, trace context assembly per request, cache deterministic prefixes safely, run A/B eval on 50-case suite before promote, monitor cost and quality dashboards.

**Test cases:** (1) Normal: prompt v1.3 → v1.4 wording fix. (2) Boundary: cache key includes model version. (3) Adversarial: cached prefix from old policy after corpus update.

**Measurement:** Regression delta on eval suite, $/request trend, mean time to rollback prompt.

**Design question:** What must invalidate a cached prefix besides prompt text changes?

## Worked walkthrough

### Isolate a regression to one assembled request

The example holds v1.3 at 0.84 and reports 0.81 for candidate v1.4. That is a fall of three percentage points. With a tolerance of two points, the gate cannot promote the candidate. In a staged rollout, interpretation also depends on whether v1.4 was already serving a small cohort or was evaluated offline only.

To find what changed, compare the versions of the system instruction, packing rules, source set, and model configuration. Keep private evidence out of default traces. Log safe identifiers for the sections that made it into requests. A prompt change can appear responsible when a new retriever silently provided a different source.

If a cache key ignores prompt revision or user scope, a cached response can conceal a regression or outlive authorization. Include the relevant versions and scope in the cache contract. Replay the failed case after restoring the approved configuration and separately check a request that was unaffected.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
prompts = {"v1.3": {"success": 0.84}, "v1.4": {"success": 0.81}}
active = "v1.3"
candidate = "v1.4"
gate = 0.02
delta = prompts[candidate]["success"] - prompts[active]["success"]
decision = "promote" if delta >= -gate else "rollback"
print({"active": active, "candidate": candidate, "delta": round(delta, 3), "decision": decision})
```

## Engineering practice

Record the versions and quality change in the rollback example. Change the candidate score, predict which decision changes, and identify the version you would restore.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/05-prompt-and-context-engineering.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 5.6](../../labs/0506-prompt-and-context-operations.md) for the local commands and test scaffold.

## Knowledge check

1. Candidate v1.4 falls three points in the demonstration. What does the gate decide?
2. Which request details would help isolate a context regression?
3. What should rollback restore so the result can be compared with the old behavior?

??? question "Answer guidance"
    1. The example chooses rollback.
    2. Compare the versions and IDs of the assembled sections, with any permitted diagnostics.
    3. Restore the tested prompt, assembly rules, and any paired model or index versions.

## Failure clinic

**Diagnosis exercise:** Which request details would help isolate a context regression?

??? question "Diagnosis guidance"
    Compare the versions and IDs of the assembled sections, with any permitted diagnostics.

## Evidence and further study

- Provider documentation for structured output and tool calling
- Current prompt-injection guidance from authoritative security sources

## Continue

[← Context Failure and Security](05-context-failure-and-security.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
