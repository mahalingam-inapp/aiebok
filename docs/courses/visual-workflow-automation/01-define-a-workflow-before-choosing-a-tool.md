# Define a workflow before choosing a tool

<p class="study-position" data-course="visual-workflow-automation" data-lecture="01-define-a-workflow-before-choosing-a-tool.md">Design and build the workflow · Lecture 1 of 4</p>

[Course outline](index.md#course-outline){ .study-overview } · [Build and replay a visual workflow in n8n →](02-build-and-replay-a-visual-workflow-in-n8n.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Design and build the workflow**

    - **Define a workflow before choosing a tool** (current)
    - [Build and replay a visual workflow in n8n](02-build-and-replay-a-visual-workflow-in-n8n.md)

    **Translate and operate the workflow**

    - [Translate the same workflow to Zapier, Make, and Power Automate](03-translate-the-same-workflow-to-zapier-make-and-power-automate.md)
    - [Approve effects and recover from failed runs](04-approve-effects-and-recover-from-failed-runs.md)

## What you will learn

Write a trigger, data contract, route, and acceptance case for a bounded task.

## Draw the decision before opening the editor

The support team knows which queue handles urgent requests, but no one has written down what counts as valid.

Agree on the required fields and possible dispositions first. Then any tool can run the same examples.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Synthetic event</li><li>Validate the contract</li><li>Choose reject, review, draft, or duplicate</li></ol>

## How it works

A trigger describes when work begins. A contract specifies required inputs and allowed values. Branches decide what happens after validation. Keep a model suggestion as optional data and check it against the contract before it can affect a route. Begin with deterministic logic so outputs are easy to review.

### Give every route a visible outcome

A valid event contains a nonempty request ID, an allowed category, and an allowed urgency. A reject is useful evidence about an invalid input. A duplicate records a repeated valid ID. Review means a person decides what happens next. A draft is an inspectable artifact with no external effect. Put these meanings in the acceptance table before choosing nodes or connectors. If you add an AI classifier later, verify its proposed category before routing and preserve a human route for uncertain results.

### Trace a rider request before choosing a connector

Take a routine fare request with a nonempty ID. Check the category and urgency against the allowed values. When both pass and the ID is new within the fixture, the request reaches draft. Change only urgency to urgent and the request goes to review. Remove category and the request is rejected before any route is chosen.

Write those outcomes next to the sample inputs. Use the same acceptance contract when changing platforms. Should a workflow propose another action later, specify the effect and approval owner explicitly before attaching a real destination.

## Worked example

HarborLink receives a request ID, category, and urgency. Routine access and fare requests go to a draft queue. Urgent requests go to human review. Unknown categories and malformed values are rejected.

### Follow the example

**Given:** HL-102 asks about access and is marked urgent.

**Walkthrough:** It has an allowed category and urgency. The result is review, where a person takes responsibility.

## Try it yourself

Predict the result when a category is absent and when an otherwise valid request is urgent.

??? success "Compare your answer"
    A missing category fails validation. A valid urgent request waits for review. A draft is an internal record ready for inspection.

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [Build and replay a visual workflow in n8n →](02-build-and-replay-a-visual-workflow-in-n8n.md)
{: .study-directions .study-directions--footer }
