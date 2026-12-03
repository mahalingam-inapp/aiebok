# 7.5 — MCP and Integration Protocols

<p class="study-position" data-course="07-reasoning-and-tool-use" data-lecture="05-mcp-and-integration-protocols.md">Integrations and reasoning cost · Lecture 5 of 6</p>

[← Tools as Capability Boundaries](04-tools-as-capability-boundaries.md) · [Course outline](index.md#course-outline){ .study-overview } · [Reasoning-System Economics →](06-reasoning-system-economics.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Search and planning**

    - [Reasoning as Search](01-reasoning-as-search.md)
    - [Planning](02-planning.md)

    **Verification and tool contracts**

    - [Verification and Critique](03-verification-and-critique.md)
    - [Tools as Capability Boundaries](04-tools-as-capability-boundaries.md)

    **Integrations and reasoning cost**

    - **MCP and Integration Protocols** (current)
    - [Reasoning-System Economics](06-reasoning-system-economics.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/07-reasoning-and-tool-use.ipynb){ download } · Use the exercise under **Lecture 05**.

## Before you begin

- Courses 01 and 04–06 or equivalent experience
- Search and planning
- Typed software interfaces

## Why this chapter exists

Understand clients, servers, tools, resources, prompts, discovery, transport, authentication, and protocol security.

## A discovered tool is still a dependency

A connector’s lookup contract changes and starts returning a nullable address. The workflow used to assume the field was always populated.

Keep a compatibility check at the tool boundary and treat missing data explicitly. A protocol simplifies discovering capabilities, while the application still owns compatibility, permitted usage, and the fallback.

!!! note "Enduring principle"
    Protocols standardize capability exchange; they do not remove authorization or trust decisions.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Client and MCP server</li><li>Discover schema</li><li>Validate invocation</li><li>Inspect structured result</li></ol>

## Core concepts

### MCP

Model Context Protocol standardizes how clients discover tools, resources, and prompts from servers. It reduces bespoke integration code but not trust decisions. See the [MCP concept card](../../concepts/cards/mcp.md).

**Example:** An MCP server exposes filesystem read tools; the client still enforces path allowlists.

**Evidence of understanding:** Connect a hostile client and verify server rejects out-of-scope resource requests.

### Resources

MCP resources expose readable data—files, records, configs—to clients with URI identifiers. Resource access must respect same authorization as APIs. See the [Resources concept card](../../concepts/cards/resources.md).

**Example:** resource://policy/2024 exposes the PDF bytes; listing must not leak unauthorized URIs.

**Evidence of understanding:** Enumerate resources as unprivileged user and confirm restricted URIs are absent.

### Tool Discovery

Tool discovery lets clients list available tools and schemas at runtime instead of hardcoding integrations. Discovery responses must be filtered by permission. See the [Tool Discovery concept card](../../concepts/cards/tool-discovery.md).

**Example:** A client sees only search_docs, not admin_delete, when connected with read-only scope.

**Evidence of understanding:** Compare discovered tool list across role configurations in automated tests.

### Transports

MCP transports—stdio, SSE, HTTP—carry protocol messages between clients and servers. Choice affects latency, deployment, and security boundaries. See the [Transports concept card](../../concepts/cards/transports.md).

**Example:** Stdio suits local IDE agents; SSE suits remote servers behind auth proxies.

**Evidence of understanding:** Measure round-trip latency for tool call over each transport in your deployment.

### Authentication

Authentication verifies identity of users, clients, and services before access to models, tools, or data. It applies equally to MCP sessions, enterprise assistants, and REST APIs. See the [Authentication concept card](../../concepts/cards/authentication.md).

**Example:** OAuth tokens gate MCP server access; SSO identifies employees before internal doc retrieval.

**Evidence of understanding:** Reject unauthenticated requests and verify token expiry across MCP and HTTP entry points.

## Worked example

**Situation:** Internal tools expose HR policies via MCP; a hostile client attempts discovery of admin-only resources.

**Baseline:** Trust any connected client equally.

**Application:** Implement local MCP server exposing read tools, authenticate clients, validate hostile list-resources requests, log transport errors, deny escalation paths.

**Test cases:** (1) Normal: authorized client lists tools. (2) Boundary: expired token. (3) Adversarial: client requests resource outside declared scope.

**Measurement:** Unauthorized access attempts blocked, discovery latency, audit log completeness.

**Design question:** What does MCP standardize—and what must your org still decide?

## Worked walkthrough

### Trace discovery, invocation, and permission separately

A client connects to a local agenda service and asks what tools it provides. Discovery describes a read-only lookup with a meeting ID. The client can use that schema to form a request. It has acquired a description, so it still needs an authenticated identity and authorization to read the actual meeting.

MCP supplies interaction conventions for capabilities, messages, and transports. An application still defines which server it trusts, which data it sends, and which actions a user can authorize. A process connected by standard streams and a service connected over HTTP can expose the same tool description. Their authentication and deployment boundaries are different.

Replay an allowed meeting, an allowed-looking meeting from another team, and an invalid ID type. Note whether each request stops at validation, authorization, or the operation itself. Keep exposed discovery metadata and audit records within the intended data boundary.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
CLIENT_SCOPES = {"analyst": ["search_policy"]}
REQUEST = {"client": "analyst", "tool": "admin_delete"}
def authorize(client, tool):
    return tool in CLIENT_SCOPES.get(client, [])
print({"allowed": authorize(REQUEST["client"], REQUEST["tool"])})
```

## Engineering practice

For a mock MCP resource, record its schema, show one allowed read and one denied read, and identify where scope is derived from authenticated identity.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/07-reasoning-and-tool-use.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 7.5](../../labs/0705-mcp-and-integration-protocols.md) for the local commands and test scaffold.

## Knowledge check

1. An MCP server advertises a tool. Can any caller invoke it based on discovery alone?
2. Where does the decision about a user's allowed resources belong?
3. What would a safe integration test assert?

??? question "Answer guidance"
    1. No. Advertisement describes a capability.
    2. Enforce authorization at the service or resource boundary using the authenticated identity and trusted policy.
    3. An allowed call succeeds and the same valid input from an unauthorized caller returns no protected data.

## Failure clinic

**Diagnosis exercise:** Where does the decision about a user's allowed resources belong?

??? question "Diagnosis guidance"
    Enforce authorization at the service or resource boundary using the authenticated identity and trusted policy.

## Evidence and further study

- Yao et al. — ReAct
- Primary protocol specifications for the tool interfaces studied

## Continue

[← Tools as Capability Boundaries](04-tools-as-capability-boundaries.md) · [Course outline](index.md#course-outline){ .study-overview } · [Reasoning-System Economics →](06-reasoning-system-economics.md)
{: .study-directions .study-directions--footer }
