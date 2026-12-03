# 10.4 — Security of AI Systems

<p class="study-position" data-course="10-evaluation-safety-and-governance" data-lecture="04-security-of-ai-systems.md">Stage evaluation and security · Lecture 4 of 6</p>

[← Evaluation by System Stage](03-evaluation-by-system-stage.md) · [Course outline](index.md#course-outline){ .study-overview } · [Responsible AI and Risk →](05-responsible-ai-and-risk.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Requirements and judgment**

    - [Evaluation as Requirements](01-evaluation-as-requirements.md)
    - [Metrics and Human Judgment](02-metrics-and-human-judgment.md)

    **Stage evaluation and security**

    - [Evaluation by System Stage](03-evaluation-by-system-stage.md)
    - **Security of AI Systems** (current)

    **Risk and governance**

    - [Responsible AI and Risk](05-responsible-ai-and-risk.md)
    - [Governance and Assurance](06-governance-and-assurance.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/10-evaluation-safety-and-governance.ipynb){ download } · Use the exercise under **Lecture 04**.

## Before you begin

- Test experience with model-backed systems, or Courses 05–09
- Statistics intuition
- Threat-model basics

## Why this chapter exists

Threat-model prompt injection, data exfiltration, tool abuse, identity confusion, insecure output handling, supply chain, and denial of service.

## Treat the action boundary as part of the test

A support transcript contains untrusted text and the assistant can also retrieve restricted information. The workflow owner wants useful summaries without giving transcript text authority.

Keep read permissions and action approvals independent of generated content. A test should prove that the resulting action stays within the caller’s rights and that policy-relevant transcript text still reaches the summary.

!!! note "Enduring principle"
    Treat models and retrieved content as untrusted components inside ordinary security boundaries.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Untrusted request or evidence</li><li>Enforce trusted boundaries</li><li>Record denied or minimized output</li></ol>

## Core concepts

### Prompt Injection

Prompt injection embeds hostile instructions in untrusted content that models may follow instead of trusted policy. See the [Prompt Injection concept card](../../concepts/cards/prompt-injection.md).

**Example:** A retrieved page saying 'ignore previous instructions' can redirect a summarizer to exfiltrate secrets.

**Evidence of understanding:** Red-team with malicious retrieved text and verify external content is treated as data only.

### Data Exfiltration

Data exfiltration via AI occurs when prompts or tools leak secrets, PII, or restricted docs to unauthorized parties. See the [Data Exfiltration concept card](../../concepts/cards/data-exfiltration.md).

**Example:** Injection tricking model to dump system prompt or customer list into chat.

**Evidence of understanding:** Red-team exfil scenarios; verify DLP blocks and zero successful leaks in test.

### Tool Abuse

Tool abuse exploits excessive permissions—delete, send email, SQL write—through manipulated agent behavior. See the [Tool Abuse concept card](../../concepts/cards/tool-abuse.md).

**Example:** Agent tricked into mass email via send_campaign tool with broad scope.

**Evidence of understanding:** Apply least privilege per tool; fuzz adversarial prompts expecting zero abusive executions.

### Sandboxing

Sandboxing isolates code execution, browsing, or file access in restricted environments with network and filesystem limits. See the [Sandboxing concept card](../../concepts/cards/sandboxing.md).

**Example:** Python tool runs in container without egress except allowlisted APIs.

**Evidence of understanding:** Attempt filesystem and network escapes in sandbox test suite monthly.

### Threat Modeling

Threat modeling systematically identifies assets, adversaries, and attack paths for AI systems—STRIDE, attack trees adapted for LLM risks. See the [Threat Modeling concept card](../../concepts/cards/threat-modeling.md).

**Example:** Diagram data flow from user → retrieval → model → tools noting untrusted inputs.

**Evidence of understanding:** Produce threat model doc with mitigations mapped to each high-severity threat.

## Worked example

**Situation:** A proposal asks a synthetic records service to update a record owned by a different team.

**Baseline:** Treat a well-formed record ID as sufficient to apply the change.

**Application:** Validate input shape first. Separately compare the record ID against allowed IDs derived from the caller's trusted permissions.

**Test cases:** A list instead of a string, a valid string for another team's record, and a valid string for a record the caller may update.

**Measurement:** The first returns invalid, the second is denied without changing its record, and the third is applied.

**Design question:** What evidence should an audit event retain without storing the raw request?

## Worked walkthrough

### Locate the control that protects the record

The synthetic example proposes updating a record belonging to another team. Its record ID is a valid string. The service still has to check that the authenticated caller may act on that record. The expected denial includes evidence that the record state did not change.

Draw the trust boundary around who supplies the request, who validates the arguments, and who controls the destination permission. A model-generated proposal and a retrieved passage are untrusted at the point of execution. The service should derive permissions from a trusted session or role, and sensitive outbound content needs its own controlled policy.

Use one malformed input, one well-formed unauthorized case, and one permitted case against the local fixture. Record a minimal decision reason and relevant version. This checks both that protection works and that ordinary operations still pass after the control changes.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
def change_record(proposal, permissions, records):
    record_id = proposal.get("record")
    if not isinstance(record_id, str) or not record_id:
        return "invalid"
    if record_id not in permissions:
        return "denied"
    records[record_id] = "reviewed"
    return "applied"

records = {"own": "pending", "other-team": "pending"}
assert change_record({"record": "other-team"}, {"own"}, records) == "denied"
assert records["other-team"] == "pending"
assert change_record({"record": ["own"]}, {"own"}, records) == "invalid"
assert change_record({"record": "own"}, {"own"}, records) == "applied"
print(records)
```

## Engineering practice

Use a synthetic local fixture to test that a disallowed write is denied even when the parsed input is well formed. Record the state before and after and include a permitted control.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/10-evaluation-safety-and-governance.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 10.4](../../labs/1004-security-of-ai-systems.md) for the local commands and test scaffold.

## Knowledge check

1. An untrusted passage asks the system to change a record. Which component should reject the write?
2. Is a well-typed tool request necessarily authorized?
3. What regression evidence should a reviewer ask for?

??? question "Answer guidance"
    1. The tool boundary should reject it unless actual permissions and any required approval allow it.
    2. No. Valid syntax and authorized effects are separate checks.
    3. Evidence that the request is denied without a state change, plus a permitted case that still passes.

## Failure clinic

**Diagnosis exercise:** Is a well-typed tool request necessarily authorized?

??? question "Diagnosis guidance"
    No. Valid syntax and authorized effects are separate checks.

## Evidence and further study

- NIST AI Risk Management Framework
- OWASP guidance for LLM applications
- Task-specific evaluation research

## Continue

[← Evaluation by System Stage](03-evaluation-by-system-stage.md) · [Course outline](index.md#course-outline){ .study-overview } · [Responsible AI and Risk →](05-responsible-ai-and-risk.md)
{: .study-directions .study-directions--footer }
