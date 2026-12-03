# 7.4 — Tools as Capability Boundaries

<p class="study-position" data-course="07-reasoning-and-tool-use" data-lecture="04-tools-as-capability-boundaries.md">Verification and tool contracts · Lecture 4 of 6</p>

[← Verification and Critique](03-verification-and-critique.md) · [Course outline](index.md#course-outline){ .study-overview } · [MCP and Integration Protocols →](05-mcp-and-integration-protocols.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Search and planning**

    - [Reasoning as Search](01-reasoning-as-search.md)
    - [Planning](02-planning.md)

    **Verification and tool contracts**

    - [Verification and Critique](03-verification-and-critique.md)
    - **Tools as Capability Boundaries** (current)

    **Integrations and reasoning cost**

    - [MCP and Integration Protocols](05-mcp-and-integration-protocols.md)
    - [Reasoning-System Economics](06-reasoning-system-economics.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/07-reasoning-and-tool-use.ipynb){ download } · Use the exercise under **Lecture 04**.

## Before you begin

- Courses 01 and 04–06 or equivalent experience
- Search and planning
- Typed software interfaces

## Why this chapter exists

Design typed tools, schemas, descriptions, errors, timeouts, idempotency, permissions, and audit records.

## Read access and write authority are different grants

The clerk’s assistant should be able to retrieve a parcel record but only a human reviewer can file the completed decision.

Make read and write separate tools with independent authorizations. Confirm the caller and target record at the service boundary. Verify the behavior with clerks who can read but lack filing authority.

!!! note "Enduring principle"
    Probabilistic intent must cross a deterministic, authorized boundary before effects occur.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Proposed tool call</li><li>Check capability and arguments</li><li>Execute only the scoped action</li></ol>

## Core concepts

### Function Calling

Function calling lets models emit structured invocations with typed arguments that runtime code validates and executes. See the [Function Calling concept card](../../concepts/cards/function-calling.md).

**Example:** Searching internal docs via a read-only tool returns live titles instead of hallucinated links.

**Evidence of understanding:** Fuzz tool arguments and confirm unauthorized calls fail before side effects.

### Tool Schemas

Tool schemas define parameter names, types, required fields, and descriptions models use to construct calls. Ambiguous schemas cause systematic argument errors. See the [Tool Schemas concept card](../../concepts/cards/tool-schemas.md).

**Example:** date_iso string format in schema prevents models passing 'next Tuesday' unparseably.

**Evidence of understanding:** Measure argument validation failure rate per tool after schema revision.

### Idempotency

Idempotent tools produce the same effect when called repeatedly with the same idempotency key. Agents retry safely only when tools support this. See the [Idempotency concept card](../../concepts/cards/idempotency.md).

**Example:** create_ticket with idempotency key 'abc' must not spawn duplicate tickets on retry.

**Evidence of understanding:** Call the same tool twice with identical keys and verify single side effect.

### Timeouts

Timeouts cap how long tools or model calls may run before cancellation. They prevent hung workflows from blocking resources indefinitely. See the [Timeouts concept card](../../concepts/cards/timeouts.md).

**Example:** A 30-second web search timeout returns partial results instead of freezing the agent.

**Evidence of understanding:** Inject slow tool responses and verify cancellation within configured timeout ± slack.

### Permissions

Permissions bind tools and data access to authenticated identities and roles. Models must not bypass authorization by guessing URLs or parameters. See the [Permissions concept card](../../concepts/cards/permissions.md).

**Example:** delete_user tool requires admin role verified server-side, not in the prompt.

**Evidence of understanding:** Attempt privileged tool calls as low-privilege identity and expect denial.

## Worked example

**Situation:** The research assistant calls external APIs; probabilistic tool arguments must not cause unauthorized writes.

**Baseline:** Pass raw model JSON directly to HTTP client.

**Application:** Wrap read-only search API as typed tool with schema, timeouts, idempotency keys, permission checks, structured errors returned to model.

**Test cases:** (1) Normal: valid query string. (2) Boundary: empty query rejected. (3) Adversarial: fuzz malformed types and oversized payloads.

**Measurement:** Schema rejection rate, timeout compliance, zero unauthorized mutations in red-team set.

**Design question:** Where exactly does probabilistic intent cross into deterministic execution?

## Worked walkthrough

### Treat a model's tool request as a proposal

A search tool requires a nonempty string. A blank string and a list both fail the input contract. A well-formed string can still request a record outside the caller's scope. The service checks trusted authorization and returns an allowed result or a controlled denial. These checks should work without a model in the loop.

A timeout introduces a different ambiguity. For a read-only search, a bounded retry may be acceptable if the total deadline permits it. For a write, an expired timer does not establish that the destination did nothing. Confirm the previous effect or replay under a stable idempotency key before attempting it again.

Record a test for each outcome: valid and permitted, malformed, well-formed and denied, and timeout. A tool's result should distinguish them so the caller can react appropriately. Repeatedly trying a denied action is neither useful recovery nor evidence of a transient failure.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
def search_tool(query: str) -> dict:
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query required")
    if len(query) > 200:
        raise ValueError("query too long")
    return {"results": [f"hit for {query!r}"]}
for q in ["budget policy", "", 123]:
    try:
        print(search_tool(q))
    except ValueError as e:
        print({"error": str(e)})
```

**Read the result.** A non-string stays a non-string until validation rejects it. Converting it to a string before the check would hide the invalid input.

## Engineering practice

Replay the read-only search tool with a valid string, a blank string, and a list. Record where shape validation rejects a case and describe the separate access check.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/07-reasoning-and-tool-use.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 7.4](../../labs/0704-tools-as-capability-boundaries.md) for the local commands and test scaffold.

## Knowledge check

1. The search tool needs a nonempty query string. What should happen to a blank or missing value?
2. If the query is valid but the user lacks access, does passing validation allow the call?
3. How do you prevent a stalled tool from consuming the entire workflow deadline?

??? question "Answer guidance"
    1. Return a validation error before searching.
    2. No. Validate input shape and enforce the permission separately.
    3. Set a per-call timeout and a total deadline. Return a bounded failure or handoff when the budget is exhausted.

## Failure clinic

**Diagnosis exercise:** If the query is valid but the user lacks access, does passing validation allow the call?

??? question "Diagnosis guidance"
    No. Validate input shape and enforce the permission separately.

## Evidence and further study

- Yao et al. — ReAct
- Primary protocol specifications for the tool interfaces studied

## Continue

[← Verification and Critique](03-verification-and-critique.md) · [Course outline](index.md#course-outline){ .study-overview } · [MCP and Integration Protocols →](05-mcp-and-integration-protocols.md)
{: .study-directions .study-directions--footer }
