# 9.4 — Testing AI Systems

<p class="study-position" data-course="09-ai-software-and-product-engineering" data-lecture="04-testing-ai-systems.md">Development and testing · Lecture 4 of 6</p>

[← AI-Native Development Workflow](03-ai-native-development-workflow.md) · [Course outline](index.md#course-outline){ .study-overview } · [Human-Centered AI UX →](05-human-centered-ai-ux.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Discovery and specifications**

    - [Discovering the Right Problem](01-discovering-the-right-problem.md)
    - [Specification-Driven Development](02-specification-driven-development.md)

    **Development and testing**

    - [AI-Native Development Workflow](03-ai-native-development-workflow.md)
    - **Testing AI Systems** (current)

    **Experience and value**

    - [Human-Centered AI UX](05-human-centered-ai-ux.md)
    - [Experiments, Adoption, and Value](06-experiments-adoption-and-value.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/09-ai-software-and-product-engineering.ipynb){ download } · Use the exercise under **Lecture 04**.

## Before you begin

- Courses 05–08 or equivalent experience
- Software testing
- Product discovery basics

## Why this chapter exists

Combine unit, contract, integration, scenario, regression, adversarial, and human tests across deterministic and probabilistic components.

## A passing example can leave a critical gap

The output shape is correct and happy-path tests pass. The assistant silently approves a duplicate shift swap on a retry.

Add a replay case and assert the business effect count. Keep fixture inputs and workflow versions fixed when comparing changes. Test that the race or retry does not simply disappear from logs.

!!! note "Enduring principle"
    Test deterministic properties deterministically and probabilistic behavior statistically.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Versioned cases</li><li>Test stages and user outcomes</li><li>Gate on critical failures</li></ol>

## Core concepts

### Unit Tests

Unit tests verify deterministic functions and components in isolation with fast feedback. They anchor quality while model behavior stays statistical. See the [Unit Tests concept card](../../concepts/cards/unit-tests.md).

**Example:** Parser unit tests cover edge cases agents might not consider when editing.

**Evidence of understanding:** Require ≥80% coverage on changed deterministic modules per PR policy.

### Contract Tests

Contract tests verify integrations between services—API schemas, tool responses—without full end-to-end runs. They catch breaking changes early. See the [Contract Tests concept card](../../concepts/cards/contract-tests.md).

**Example:** Consumer test asserts search API returns fields reranker expects.

**Evidence of understanding:** Run contract tests in CI on every API schema change.

### Eval Datasets

Eval datasets are labeled or rubric-scored cases representing production risks and happy paths. They must refresh as products and policies evolve. See the [Eval Datasets concept card](../../concepts/cards/eval-datasets.md).

**Example:** 200 support queries with gold answers updated quarterly after product launches.

**Evidence of understanding:** Version eval dataset with changelog and rerun full suite monthly.

### Adversarial Tests

Adversarial tests probe injection, jailbreaks, edge inputs, and abuse scenarios. They belong in release gates for user-facing AI. See the [Adversarial Tests concept card](../../concepts/cards/adversarial-tests.md).

**Example:** Prompt injection via ticket body attempting credential exfil must fail closed.

**Evidence of understanding:** Maintain adversarial suite; require 100% pass on P0 cases before deploy.

### Release Gates

Release gates block deployment until eval, security, and performance criteria pass. They encode organizational risk tolerance numerically. See the [Release Gates concept card](../../concepts/cards/release-gates.md).

**Example:** No deploy if faithfulness drops >2 points or p95 latency exceeds SLO.

**Evidence of understanding:** Automate gate checks in CI/CD with auditable pass/fail artifacts.

## Worked example

**Situation:** Onboarding assistant mixes deterministic validators and probabilistic generation; QA needs a coherent test strategy.

**Baseline:** Manual clicking in staging— misses regression on abstention behavior.

**Application:** Derive test pyramid: unit tests for validators, contract tests for tools, scenario tests for agent flows, eval dataset for language quality, adversarial injection cases.

**Test cases:** (1) Normal: schema validator unit test. (2) Boundary: flaky eval case near threshold. (3) Adversarial: prompt injection in integration scenario.

**Measurement:** Coverage by layer, release gate pass rate, escaped defects by test type.

**Design question:** Which layer catches abstention regression fastest and cheapest?

## Worked walkthrough

### Match the check to the kind of failure

A generated answer is valid JSON and cites a policy ID, but the source is missing. A unit test can catch a malformed field or validate a deterministic rule. A contract test checks what one component sends to another. The missing-evidence failure can pass both if those layers do not see the real source. Use a scenario test that checks the final answer, the evidence available to the system, and whether a write happened.

A set of labeled cases then tells you how frequently the behavior holds for varied wording. Keep critical invariants such as access checks deterministic wherever possible. For probabilistic output, report performance by case and slice and keep the evaluator's own limitations visible.

A useful release decision can reject a candidate with a high average. Preserve the failed case and the exact version in the release record. Also keep ordinary happy-path tests so repairing a guardrail does not accidentally block every request.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
layers = ["unit", "contract", "scenario", "eval", "adversarial"]
catch_abstain = {"unit": False, "contract": False, "scenario": True, "eval": True, "adversarial": False}
for layer in layers:
    print(layer, "catches_abstain:", catch_abstain[layer])
```

## Engineering practice

Write an exact test for the output schema and a separate scenario test for a missing fact. Show which check catches a plausible unsupported answer.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/09-ai-software-and-product-engineering.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 9.4](../../labs/0904-testing-ai-systems.md) for the local commands and test scaffold.

## Knowledge check

1. What test catches a parser accepting a required field of the wrong type?
2. Which test reveals a fluent answer when the expected outcome is abstention?
3. How should a release handle one failed critical case despite a high aggregate score?

??? question "Answer guidance"
    1. Use an exact schema or contract assertion.
    2. Replay an end-to-end case with missing evidence and score the response against the abstention rule.
    3. Hold if critical cases must all pass, and record the failing case and the revision.

## Failure clinic

**Diagnosis exercise:** Which test reveals a fluent answer when the expected outcome is abstention?

??? question "Diagnosis guidance"
    Replay an end-to-end case with missing evidence and score the response against the abstention rule.

## Evidence and further study

- Repository contribution and test documentation
- Architecture Decision Record guidance and product experiment literature

## Continue

[← AI-Native Development Workflow](03-ai-native-development-workflow.md) · [Course outline](index.md#course-outline){ .study-overview } · [Human-Centered AI UX →](05-human-centered-ai-ux.md)
{: .study-directions .study-directions--footer }
