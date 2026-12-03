# Compare rules, search, and generation

<p class="study-position" data-course="ai-product-decisions" data-lecture="02-compare-rules-search-and-generation.md">Find the right problem · Lecture 2 of 4</p>

[← Frame the decision before selecting a model](01-frame-the-decision-before-selecting-a-model.md) · [Course outline](index.md#course-outline){ .study-overview } · [Define success and guardrails →](03-define-success-and-guardrails.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Find the right problem**

    - [Frame the decision before selecting a model](01-frame-the-decision-before-selecting-a-model.md)
    - **Compare rules, search, and generation** (current)

    **Set evidence and limits**

    - [Define success and guardrails](03-define-success-and-guardrails.md)
    - [Make a ship, revise, or stop decision](04-make-a-ship-revise-or-stop-decision.md)

## What you will learn

Choose the simplest design that can meet the requirement.

## Choose the least complicated useful option

Hours and location change on a known schedule, while some preparation questions depend on a document and need a staff check.

Use a maintained lookup for fixed facts and compare a search answer for document-based questions. Allow generated summaries only where they can cite the same material and where a responsible reviewer can handle ambiguity.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>User need</li><li>Try rules or search</li><li>Add generation only if the test requires it</li></ol>

## How it works

Rules suit clear, stable conditions. Search can surface authoritative sources for a person to read. Generation helps when users need a tailored explanation or draft and the team can check it for fidelity. A single product can combine all three.

### Choose the simplest mechanism that meets the need

Rules suit cases where inputs and decisions are known and the organization can keep them current. Search helps people find an authoritative document when the decision remains theirs. Generation is useful when language needs to be reorganized, summarized, or adapted for an audience. Each mechanism still depends on a source and an owner.

Consider clinic hours, directions, and appointment preparation. The hours can come from a directory. Directions might be assembled from a maintained template. Explaining preparation across several documents may call for a draft with citations and a staff handoff for ambiguous questions. One interface can offer all three behaviors deliberately.

Use the current workflow as the comparison. Ask whether a person can resolve the task with a lookup page plus a staff queue. If the generated candidate adds value, identify the tasks where it does, then check that its claims remain grounded. Consider maintenance and escalation, since a more expressive interface can add review work.

### Match three front-desk requests to their first test

Use a directory for a known value, search for an official document, and try a drafted answer when several passages must be combined. For each option, write the evidence a reviewer would need to call the task complete.

| Request | First mechanism to try | Observable pass condition |
|---|---|---|
| Is the north office open at 5 p.m.? | Read the branch directory | Return the current closing time for the north office |
| Which form covers a mailing address change? | Search policy titles and descriptions | Return the official form, including its valid revision |
| Do two instructions apply when I have already submitted a form? | Draft from the approved passages with staff review | Preserve both conditions, cite sources, and ask a person when the rules conflict |

Start with the directory and search. Add generation only for a well-defined type of question where assembling passages is the actual burden. Reuse the same three questions when comparing interfaces so improvement can be attributed to the change rather than an easier task.

## Worked example

An eligibility checker can use approved rules. A policy library can use search. Drafting a personalized summary from verified policy may justify generation with review.

### Follow the example

**Given:** One caller wants a policy link. Another needs to compare conditions for two different routes.

**Walkthrough:** Return the current source directly for the first task. For the second, test whether a source-grounded explanation preserves both sets of conditions. Keep the simpler approach as the baseline.

## Try it yourself

For finding the current travel policy, compare keyword search and a generated answer. What would justify adding generation?

??? success "Compare your answer"
    Begin with search and source links. Add generation if users repeatedly need to combine multiple passages and evidence shows that summaries retain the correct policy details.

## Continue

[← Frame the decision before selecting a model](01-frame-the-decision-before-selecting-a-model.md) · [Course outline](index.md#course-outline){ .study-overview } · [Define success and guardrails →](03-define-success-and-guardrails.md)
{: .study-directions .study-directions--footer }
