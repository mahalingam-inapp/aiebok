# Approve effects and recover from failed runs

<p class="study-position" data-course="visual-workflow-automation" data-lecture="04-approve-effects-and-recover-from-failed-runs.md">Translate and operate the workflow · Lecture 4 of 4</p>

[← Translate the same workflow to Zapier, Make, and Power Automate](03-translate-the-same-workflow-to-zapier-make-and-power-automate.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Design and build the workflow**

    - [Define a workflow before choosing a tool](01-define-a-workflow-before-choosing-a-tool.md)
    - [Build and replay a visual workflow in n8n](02-build-and-replay-a-visual-workflow-in-n8n.md)

    **Translate and operate the workflow**

    - [Translate the same workflow to Zapier, Make, and Power Automate](03-translate-the-same-workflow-to-zapier-make-and-power-automate.md)
    - **Approve effects and recover from failed runs** (current)

## What you will learn

Distinguish replay, duplicate delivery, approval, and operator recovery.

## A retry arrives after the write has succeeded

The receiving system creates a record, but the acknowledgment never reaches the sender.

A repeated delivery should recover the result by stable ID. An operator handles the request when the destination cannot confirm its state.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Repeated or failed run</li><li>Check durable state</li><li>Confirm one effect or hand off</li></ol>

## How it works

Connectors can retry or redeliver events. A check followed by a separate write can race with another run. A durable unique request ID or destination idempotency contract is needed if an effect must occur once. Keep reviewer decisions tied to a version or revision. Use error handling and a manual queue when the destination is unavailable.

### Design for a lost response

Many triggers or destinations can redeliver the same request. If checking an ID and writing a record are separate operations, two runs can both see an empty ledger. Batch-local memory lets you demonstrate the expected routing, but it resets across executions. For a real effect, reserve the key durably or use a destination that can treat multiple attempts as one operation. Record what happened before replying. When the outcome is uncertain, show that state to the named operator.

### Recover an acknowledgement lost after a write

Suppose a draft record was created but the connector never received confirmation. A retry can query the destination by request ID or send the same idempotency key again. If the destination returns the previous result, record it and finish. If the outcome is unknown and duplication has consequences, hand off to the operator.

Tie a reviewer decision to the draft version that person saw. A later edit needs fresh approval before the reviewed effect can run. Keep fixture tests for a repeated valid event, an uncertain result, and a declined or stale approval.

## Worked example

Two deliveries arrive for the same rider request. The sandbox demonstrates a duplicate outcome within a batch. A production handoff would use persistent uniqueness and record the actual write result.

### Follow the example

**Given:** A valid draft was created, but the sender did not receive confirmation.

**Walkthrough:** On retry, the destination resolves the existing result by request ID. If it cannot do so, send the uncertainty to the operator.

## Try it yourself

Describe what would happen if a write succeeded and the acknowledgement was lost. Name who handles an unresolved retry.

??? success "Compare your answer"
    Recover by checking the durable result or reusing the destination's idempotency key. Keep manual ownership when the destination cannot confirm the result.

## Continue

[← Translate the same workflow to Zapier, Make, and Power Automate](03-translate-the-same-workflow-to-zapier-make-and-power-automate.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
