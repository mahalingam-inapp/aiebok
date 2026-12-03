# 7.6 — Reasoning-System Economics

<p class="study-position" data-course="07-reasoning-and-tool-use" data-lecture="06-reasoning-system-economics.md">Integrations and reasoning cost · Lecture 6 of 6</p>

[← MCP and Integration Protocols](05-mcp-and-integration-protocols.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Search and planning**

    - [Reasoning as Search](01-reasoning-as-search.md)
    - [Planning](02-planning.md)

    **Verification and tool contracts**

    - [Verification and Critique](03-verification-and-critique.md)
    - [Tools as Capability Boundaries](04-tools-as-capability-boundaries.md)

    **Integrations and reasoning cost**

    - [MCP and Integration Protocols](05-mcp-and-integration-protocols.md)
    - **Reasoning-System Economics** (current)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/07-reasoning-and-tool-use.ipynb){ download } · Use the exercise under **Lecture 06**.

## Before you begin

- Courses 01 and 04–06 or equivalent experience
- Search and planning
- Typed software interfaces

## Why this chapter exists

Balance accuracy, latency, token use, parallel candidates, tool calls, caches, failure rates, and task value.

## A second attempt should buy evidence

The first plan cannot disambiguate two parcel candidates. Ravi can pay for another reasoning pass or ask the clerk for one missing field.

Compare expected resolution time and review cost. A second call is justified if it can use new evidence or recover from a transient failure. If the address register lacks a field, a human clarification is more useful.

!!! note "Enduring principle"
    Spend additional computation only where expected outcome improvement justifies it.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Task and budget</li><li>Choose reasoning effort</li><li>Compare marginal quality and spend</li></ol>

## Core concepts

### Test-Time Compute

Test-time compute spends extra inference—search, sampling, verification—at query time to improve accuracy. It trades latency and cost for quality on hard inputs. See the [Test-Time Compute concept card](../../concepts/cards/test-time-compute.md).

**Example:** Spending 5× tokens on best-of-N may be worth it for $10k loan decisions only.

**Evidence of understanding:** Plot quality versus total tokens and mark Pareto-optimal operating points.

### Latency

Latency is time from request to usable response—dominated by model, retrieval, tools, and serialization. User workflows break when p95 exceeds interaction tolerance. See the [Latency concept card](../../concepts/cards/latency.md).

**Example:** Adding reranking adds 200ms; measure whether task success gain justifies it.

**Evidence of understanding:** Track p50 and p95 end-to-end latency with breakdown by stage in traces.

### Cost-Quality Curves

Cost-quality curves plot spend—tokens, GPU seconds, API dollars—against task metrics. They guide routing and when to stop adding compute. See the [Cost-Quality Curves concept card](../../concepts/cards/cost-quality-curves.md).

**Example:** Best-of-N may lift accuracy 2 points for 4× cost—acceptable only above a revenue threshold.

**Evidence of understanding:** Generate curve points for three strategies and document chosen operating point rationale.

### Routing

Routing directs requests to models, tools, or strategies by task type, risk, or budget. Routers encode product policy about cheap versus capable paths. See the [Routing concept card](../../concepts/cards/routing.md).

**Example:** Simple FAQs route to small model; compliance questions route to audited large model.

**Evidence of understanding:** Log routing decisions and compare quality and cost versus always-large baseline.

### Budgets

Budgets cap tokens, tool calls, wall time, or dollars per task or session. Hard budgets prevent runaway agents and make economics predictable. See the [Budgets concept card](../../concepts/cards/budgets.md).

**Example:** A research agent stops after $0.50 API spend or ten tool calls, whichever comes first.

**Evidence of understanding:** Verify 100% of runs respect budget caps in stress tests with tempting infinite loops.

## Worked example

**Situation:** Leadership wants higher answer quality but budget caps tokens and tool calls per research task.

**Baseline:** Always run best-of-5 with full verifier loop—quality up, costs unsustainable.

**Application:** Plot cost-quality curves for single-pass, best-of-N, verifier loops; route easy queries cheaply, spend test-time compute only on high-value uncertain cases.

**Test cases:** (1) Normal: low-uncertainty FAQ. (2) Boundary: uncertainty score near routing threshold. (3) Adversarial: attacker triggers expensive loops via ambiguous queries.

**Measurement:** Quality by route tier, average $/task, loop explosion incidents.

**Design question:** What signal routes a query to expensive reasoning without sending everything there?

## Worked walkthrough

### Compare escalation with a fixed serving budget

The fixture lists a single route at cost 1 and quality 0.78, and a wider search at cost 3 and quality 0.86. If quality represents the verified fraction, these declared values imply eight additional verified outcomes per hundred attempts at two extra cost units per attempt. Treat the numbers as a comparison exercise, then measure them on the intended workloads before making an operating decision.

A cascade first tries the cheap route and sends difficult cases onward. If a case escalates, count the cost and latency of both attempts including the verifier. Report the easy and hard slices separately. A policy that sends nearly every request onward may cost more than directly selecting the more capable route.

A maximum cost or deadline can eliminate every option in the list. Return an explicit unresolved result with a manual path. Score that outcome under the same contract as the other routes rather than leaving it out of the denominator.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
routes = [
    {"name": "single", "cost": 1, "quality": 0.78},
    {"name": "best3", "cost": 3, "quality": 0.86},
    {"name": "verify", "cost": 5, "quality": 0.91},
]
def pick(uncertainty, budget):
    opts = [r for r in routes if r["cost"] <= budget]
    if not opts:
        return None
    if uncertainty < 0.3:
        return min(opts, key=lambda r: r["cost"])
    return max(opts, key=lambda r: r["quality"])
print(pick(0.25, 4))
print(pick(0.8, 4))
```

**Read the result.** The option set can be empty. A budgeted selector then returns no route, which a deployed system should handle through a documented fallback.

## Engineering practice

Compare the fixture's cost and quality for the two routes. Choose a maximum budget and write down when unresolved cases should pass to review.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/07-reasoning-and-tool-use.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 7.6](../../labs/0706-reasoning-system-economics.md) for the local commands and test scaffold.

## Knowledge check

1. The fixture reports quality 0.78 at cost 1 and 0.86 at cost 3. What does the higher-cost policy buy in this comparison?
2. Which cohort would you inspect before escalating every case?
3. What should happen when the verifier times out?

??? question "Answer guidance"
    1. An increase of 0.08 in fixture quality for two additional cost units.
    2. Separate difficult cases that may gain from easy cases that already pass under the cheaper policy.
    3. Stop at the deadline and use the approved fallback or return unresolved.

## Failure clinic

**Diagnosis exercise:** Which cohort would you inspect before escalating every case?

??? question "Diagnosis guidance"
    Separate difficult cases that may gain from easy cases that already pass under the cheaper policy.

## Evidence and further study

- Yao et al. — ReAct
- Primary protocol specifications for the tool interfaces studied

## Continue

[← MCP and Integration Protocols](05-mcp-and-integration-protocols.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
