# 7.3 — Verification and Critique

<p class="study-position" data-course="07-reasoning-and-tool-use" data-lecture="03-verification-and-critique.md">Verification and tool contracts · Lecture 3 of 6</p>

[← Planning](02-planning.md) · [Course outline](index.md#course-outline){ .study-overview } · [Tools as Capability Boundaries →](04-tools-as-capability-boundaries.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Search and planning**

    - [Reasoning as Search](01-reasoning-as-search.md)
    - [Planning](02-planning.md)

    **Verification and tool contracts**

    - **Verification and Critique** (current)
    - [Tools as Capability Boundaries](04-tools-as-capability-boundaries.md)

    **Integrations and reasoning cost**

    - [MCP and Integration Protocols](05-mcp-and-integration-protocols.md)
    - [Reasoning-System Economics](06-reasoning-system-economics.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/07-reasoning-and-tool-use.ipynb){ download } · Use the exercise under **Lecture 03**.

## Before you begin

- Courses 01 and 04–06 or equivalent experience
- Search and planning
- Typed software interfaces

## Why this chapter exists

Use deterministic checks, tests, rubrics, critics, self-consistency, best-of-N, and external evidence.

## A second pass needs independent evidence

A model proposes that a permit requirement has been met. Asking the same model if it agrees produces agreement even when the official record is missing.

Verify against a rule or a separate evidence source. Keep proposal and verification outcomes separate, and make one test where fluent wording accompanies missing proof.

!!! note "Enduring principle"
    Verification should exploit signals different from those used to generate the answer.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Proposed answer or plan</li><li>Verify constraints independently</li><li>Accept, revise, or abstain</li></ol>

## Core concepts

### Verifiers

Verifiers check candidate outputs with independent logic—unit tests, schemas, calculators—not the same model that generated them. See the [Verifiers concept card](../../concepts/cards/verifiers.md).

**Example:** A Python assert verifies JSON plan steps include all required migration phases.

**Evidence of understanding:** Report verifier catch rate on intentionally corrupted candidate outputs.

### Critique

Critique models or rubrics evaluate drafts and suggest fixes before finalization. Separating generation from critique reduces shared blind spots. See the [Critique concept card](../../concepts/cards/critique.md).

**Example:** A critic flags unsupported claims in a research draft before user delivery.

**Evidence of understanding:** Measure error reduction with generate-then-critique versus single-pass on 50 tasks.

### Self-Consistency

Self-consistency samples multiple reasoning paths and aggregates answers by majority vote. It improves reliability when individual samples are noisy. See the [Self-Consistency concept card](../../concepts/cards/self-consistency.md).

**Example:** Five chain-of-thought samples that agree on '42' outweigh one outlier '41'.

**Evidence of understanding:** Compare accuracy of majority vote versus single sample at equal total token budget.

### best-of-N

Best-of-N generates N candidates and selects the best by a scorer or verifier. Quality rises with N but so do cost and latency. See the [best-of-N concept card](../../concepts/cards/best-of-n.md).

**Example:** Generate ten JSON plans; pick the one passing all schema and dependency checks.

**Evidence of understanding:** Plot task success versus N and identify diminishing returns knee.

### Tests

Tests provide executable specifications for tools, plans, and outputs in reasoning pipelines. They turn vague correctness into pass/fail signals. See the [Tests concept card](../../concepts/cards/tests.md).

**Example:** A migration plan test asserts rollback step exists before destructive changes.

**Evidence of understanding:** Run test suite on every candidate plan and require 100% pass before execution.

## Worked example

**Situation:** The workflow generates three draft answers; one sounds best but cites nonexistent sections.

**Baseline:** Pick the most fluent candidate by model self-rank.

**Application:** Generate N candidates, score with independent verifier (citation overlap, unit tests on claims, rubric checklist), select best-of-N, reject all if none pass threshold.

**Test cases:** (1) Normal: one candidate fully verified. (2) Boundary: tie scores within noise. (3) Adversarial: fluent answer failing citation check.

**Measurement:** Verifier precision, gain over single-sample, extra latency/token cost.

**Design question:** Why must verification use signals different from generation?

## Worked walkthrough

### Gate correctness before comparing candidate scores

A high-scoring answer cites a passage containing the wrong cap. A lower-scoring answer states 240 and cites the supporting passage. Start with a verifier that sees both the claim and the authoritative source. Reject the unsupported answer, then compare scores among the remaining eligible candidates.

Self-consistency combines votes from multiple samples. Agreement can be useful when individual mistakes differ. Several samples can also repeat the same unsupported answer because they see the same ambiguous context. An independent check against source evidence detects a kind of failure that counting votes cannot.

Try adding a particularly fluent unsupported candidate. The verifier should exclude it before any quality ranking, and a set with no passing answers should return unresolved. Compare the gain in verified successes with the cost of producing and checking candidates.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
candidates = [
    {"text": "Cap is 240", "cite_ok": True, "score": 0.7},
    {"text": "Cap is 300", "cite_ok": False, "score": 0.9},
]
def select(cands):
    passing = [c for c in cands if c["cite_ok"]]
    return max(passing, key=lambda c: c["score"]) if passing else None
print("selected:", select(candidates))
```

## Engineering practice

Add a third candidate with a high quality score but an unsupported citation. Confirm that the verifier excludes it before sorting by quality.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/07-reasoning-and-tool-use.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 7.3](../../labs/0703-verification-and-critique.md) for the local commands and test scaffold.

## Knowledge check

1. A fluent candidate scores 0.9 but cites the wrong passage. A 0.7 candidate cites the right passage. What should a hard citation gate do?
2. Why are three repeated copies of the same unsupported claim weak evidence?
3. What must a verifier see to test the citation?

??? question "Answer guidance"
    1. Reject the 0.9 candidate. The 0.7 candidate is eligible if it passes the remaining checks.
    2. Agreement does not add independent evidence when the same mistake recurs.
    3. The claim, a precise reference, and the actual source text or a trusted evaluation label.

## Failure clinic

**Diagnosis exercise:** Why are three repeated copies of the same unsupported claim weak evidence?

??? question "Diagnosis guidance"
    Agreement does not add independent evidence when the same mistake recurs.

## Evidence and further study

- Yao et al. — ReAct
- Primary protocol specifications for the tool interfaces studied

## Continue

[← Planning](02-planning.md) · [Course outline](index.md#course-outline){ .study-overview } · [Tools as Capability Boundaries →](04-tools-as-capability-boundaries.md)
{: .study-directions .study-directions--footer }
