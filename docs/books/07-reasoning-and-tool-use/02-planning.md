# 7.2 — Planning

<p class="study-position" data-course="07-reasoning-and-tool-use" data-lecture="02-planning.md">Search and planning · Lecture 2 of 6</p>

[← Reasoning as Search](01-reasoning-as-search.md) · [Course outline](index.md#course-outline){ .study-overview } · [Verification and Critique →](03-verification-and-critique.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Search and planning**

    - [Reasoning as Search](01-reasoning-as-search.md)
    - **Planning** (current)

    **Verification and tool contracts**

    - [Verification and Critique](03-verification-and-critique.md)
    - [Tools as Capability Boundaries](04-tools-as-capability-boundaries.md)

    **Integrations and reasoning cost**

    - [MCP and Integration Protocols](05-mcp-and-integration-protocols.md)
    - [Reasoning-System Economics](06-reasoning-system-economics.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/07-reasoning-and-tool-use.ipynb){ download } · Use the exercise under **Lecture 02**.

## Before you begin

- Courses 01 and 04–06 or equivalent experience
- Search and planning
- Typed software interfaces

## Why this chapter exists

Represent goals, prerequisites, steps, dependencies, state, uncertainty, and replanning without confusing a plausible plan with execution.

## The order of checks protects the counter staff

A plan starts by drafting approval and then checks whether the parcel is even in the jurisdiction. A polished draft can bias the subsequent review.

Make eligibility a dependency before drafting. Represent missing evidence as a reason to stop and test the plan with a parcel outside the jurisdiction so the workflow never creates a misleading approval draft.

!!! note "Enduring principle"
    Plans are hypotheses about action sequences and must be updated by observations.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Goal and dependencies</li><li>Order executable steps</li><li>Review preconditions before acting</li></ol>

## Core concepts

### Goal Decomposition

Goal decomposition maps a top-level objective into subgoals with success conditions and dependencies. It clarifies what 'done' means at each level. See the [Goal Decomposition concept card](../../concepts/cards/goal-decomposition.md).

**Example:** 'Ship feature' decomposes into spec approved, code merged, eval passed, and canary clean.

**Evidence of understanding:** Validate dependency graph: no circular deps and every leaf goal is testable.

### Plan Representation

Plan representation encodes steps, preconditions, effects, and dependencies in structures machines can validate—DAGs, STRIPS, or typed JSON plans. See the [Plan Representation concept card](../../concepts/cards/plan-representation.md).

**Example:** A migration plan lists DB schema change before app deploy as a hard dependency edge.

**Evidence of understanding:** Reject plans where any step's preconditions are unmet given simulated initial state.

### Dependencies

Dependencies constrain execution order—step B requires output or state from step A. Violating them causes flaky failures or data corruption. See the [Dependencies concept card](../../concepts/cards/dependencies.md).

**Example:** Sending customer emails before database migration commits references wrong product IDs.

**Evidence of understanding:** Topological sort the plan and simulate; flag any out-of-order execution.

### Replanning

Replanning updates the action sequence when observations invalidate assumptions. Static plans fail in open environments with changing data. See the [Replanning concept card](../../concepts/cards/replanning.md).

**Example:** If inventory check shows zero stock, replan from 'ship item' to 'notify backorder'.

**Evidence of understanding:** Inject mid-run observation changes and measure replan latency and success rate.

### State

State captures variables the system believes true at a point in execution—inventory, user intent, pending approvals. Explicit state enables recovery and verification. See the [State concept card](../../concepts/cards/state.md).

**Example:** Agent state tracks current_step, artifacts_created, and budget_remaining across turns.

**Evidence of understanding:** Serialize and deserialize state; resume mid-run and verify identical next action.

## Worked example

**Situation:** The research workflow must produce a validated plan: gather sources, compare jurisdictions, draft summary—steps have dependencies and prerequisites.

**Baseline:** Model outputs numbered list with hidden dependency violations.

**Application:** Build planner emitting DAG of steps with prerequisites; validate acyclicity and required tools; replan when observation shows missing document.

**Test cases:** (1) Normal: linear plan with clear deps. (2) Boundary: parallelizable searches. (3) Adversarial: circular dependency "approve before fetch."

**Measurement:** Plan validity rate, replans per task, wall-clock vs ad-hoc prompting.

**Design question:** What observation should trigger replanning rather than continuing the current branch?

## Worked walkthrough

### Check dependencies independently from the list of steps

Suppose a plan must read a policy, draft a proposed notice, review it, and publish. The four names appearing somewhere is the completeness check. The review has to occur after drafting, and publication must follow a valid review. A plan that lists all four in the wrong order fails even though its vocabulary is complete.

Represent each step and its prerequisites so a deterministic validator can check them. At execution, conditions can still change. If reading fails, mark its state and either find a permitted alternative or pause. Do not set “read complete” just to proceed. A successful review also applies to an exact draft revision, so rewriting the draft after review can invalidate the step.

Add three fixtures: a complete ordered plan, a complete misordered plan, and a plan missing review. Inspect the separate error reasons. They tell an operator whether to reorder, complete, or escalate the work.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
steps = {"fetch_US": [], "fetch_CA": [], "compare": ["fetch_US", "fetch_CA"], "draft": ["compare"]}

def valid_plan(plan):
    completed = set()
    for step in plan:
        if step not in steps or step in completed or not set(steps[step]) <= completed:
            return False
        completed.add(step)
    return completed == set(steps)

assert not valid_plan(["compare", "fetch_US", "fetch_CA", "draft"])
assert not valid_plan(["fetch_US"])
assert valid_plan(["fetch_CA", "fetch_US", "compare", "draft"])
print("order and completeness checks passed")
```

**Read the result.** A plan with all steps in the wrong order fails. A partial plan also fails the full-plan contract. Both conditions matter for later execution.

## Engineering practice

Run the plan verifier with the steps in order, then swap two dependent steps. Add a missing-source test and record which condition prevents execution.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/07-reasoning-and-tool-use.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 7.2](../../labs/0702-planning.md) for the local commands and test scaffold.

## Knowledge check

1. A plan reads a policy, checks its version, then compares it. Is a complete list of all three steps sufficient?
2. What defect does swapping the comparison and the version check introduce?
3. What if execution discovers that the policy cannot be read?

??? question "Answer guidance"
    1. No. The order and prerequisites must be valid.
    2. Comparison uses evidence whose version has yet to be verified.
    3. Stop, ask for authorized evidence, or replan around a permitted source.

## Failure clinic

**Diagnosis exercise:** What defect does swapping the comparison and the version check introduce?

??? question "Diagnosis guidance"
    Comparison uses evidence whose version has yet to be verified.

## Evidence and further study

- Yao et al. — ReAct
- Primary protocol specifications for the tool interfaces studied

## Continue

[← Reasoning as Search](01-reasoning-as-search.md) · [Course outline](index.md#course-outline){ .study-overview } · [Verification and Critique →](03-verification-and-critique.md)
{: .study-directions .study-directions--footer }
