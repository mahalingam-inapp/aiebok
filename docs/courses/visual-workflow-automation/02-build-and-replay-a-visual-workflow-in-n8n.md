# Build and replay a visual workflow in n8n

<p class="study-position" data-course="visual-workflow-automation" data-lecture="02-build-and-replay-a-visual-workflow-in-n8n.md">Design and build the workflow · Lecture 2 of 4</p>

[← Define a workflow before choosing a tool](01-define-a-workflow-before-choosing-a-tool.md) · [Course outline](index.md#course-outline){ .study-overview } · [Translate the same workflow to Zapier, Make, and Power Automate →](03-translate-the-same-workflow-to-zapier-make-and-power-automate.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Design and build the workflow**

    - [Define a workflow before choosing a tool](01-define-a-workflow-before-choosing-a-tool.md)
    - **Build and replay a visual workflow in n8n** (current)

    **Translate and operate the workflow**

    - [Translate the same workflow to Zapier, Make, and Power Automate](03-translate-the-same-workflow-to-zapier-make-and-power-automate.md)
    - [Approve effects and recover from failed runs](04-approve-effects-and-recover-from-failed-runs.md)

## What you will learn

Run a synthetic fixture through a manual trigger, a transformation, and inspectable branches.

## Inspect the item, then follow the route

An imported demo gives each synthetic event a disposition. The malformed event and its corrected copy share an ID.

Inspect the outputs before adding a destination. Validation must finish before an ID can be reserved.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Manual trigger</li><li>Run the ordered fixtures</li><li>Inspect n8n node outputs</li></ol>

## How it works

Start an n8n workflow with Manual Trigger during development. A Code or Edit Fields node prepares records. A Switch or IF node branches on explicit values. The execution view lets you inspect the item shape at each step. A mock output node is enough to test routing before connecting a real service.

### Inspect the flow with a manual trigger

Run the five fixtures as one batch so the example can remember accepted IDs between items. Watch the malformed event and its corrected copy separately. If the malformed event creates a ledger entry, the correction gets wrongly rejected as a duplicate. A manual run makes the ordering reproducible. An execution log shows what entered each step and what left it. Once the transformation is correct, use a Switch and harmless sink steps to inspect each branch independently.

### Follow the five results in one n8n execution

Run the manual trigger. Inspect the Code node result, which shows draft, review, reject, draft, and duplicate in order. The third record is malformed, so validation rejects it before reserving its ID. The later valid record can still use that ID, and its valid repetition then appears as duplicate.

The supplied workflow retains IDs during one execution. Run the same batch again and expect the same list because the in-memory set is rebuilt. Cross-execution deduplication needs a persistent store or an idempotent destination. Test the contract before adding those connections.

## Worked example

The provided n8n example uses a manual trigger and classifies each bundled fixture in one Code node. The final output contains draft, review, reject, and duplicate dispositions for inspection.

### Follow the example

**Given:** HL-103 is first received with category billing, then as a corrected access request.

**Walkthrough:** Reject billing before reserving the ID. The corrected routine request produces a draft.

## Try it yourself

Import the workflow or follow its fixture outcomes by hand. Change one urgency value and predict the new disposition before running it again.

??? success "Compare your answer"
    A routine allowed request becomes review when it changes to urgent. In the import, repeated IDs are detected within a single execution.

## Continue

[← Define a workflow before choosing a tool](01-define-a-workflow-before-choosing-a-tool.md) · [Course outline](index.md#course-outline){ .study-overview } · [Translate the same workflow to Zapier, Make, and Power Automate →](03-translate-the-same-workflow-to-zapier-make-and-power-automate.md)
{: .study-directions .study-directions--footer }
