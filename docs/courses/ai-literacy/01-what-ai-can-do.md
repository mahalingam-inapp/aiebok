# What AI can do

<p class="study-position" data-course="ai-literacy" data-lecture="01-what-ai-can-do.md">Recognize the capabilities · Lecture 1 of 4</p>

[Course outline](index.md#course-outline){ .study-overview } · [Why confident answers can be wrong →](02-why-confident-answers-can-be-wrong.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Recognize the capabilities**

    - **What AI can do** (current)
    - [Why confident answers can be wrong](02-why-confident-answers-can-be-wrong.md)

    **Decide when to trust the output**

    - [Choose an appropriate use](03-choose-an-appropriate-use.md)
    - [Handle sensitive information](04-handle-sensitive-information.md)

## What you will learn

Distinguish prediction, generation, and rules in a familiar workflow.

## A draft and a decision are different jobs

Amal can ask a tool to simplify the closure notice or ask it what the district will decide tomorrow. Only one of those requests takes a confirmed decision as an input.

Rewriting confirmed information can save time because Amal can compare the draft with the original. A model's prediction about reopening cannot substitute for a decision by the school. Look for who has access to the relevant facts and who has authority to act.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Confirmed event</li><li>Identify rule, prediction or generation</li><li>Verify what would be published</li></ol>

<figure class="lecture-figure" markdown="1">

![One school closure produces three jobs. The rule emits a flag, the predictor estimates demand, and the generator writes text a person still has to check.](../../assets/illustrations/literacy-01.png)

<figcaption>One school closure produces three jobs. The rule emits a flag, the predictor estimates demand, and the generator writes text a person still has to check.</figcaption>
</figure>

## How it works

A rule applies a condition someone specified. A predictive model estimates a label or value from patterns. A generative model produces content, such as text or an image, from a request and the information it receives. Several of these can coexist in one workflow.

### Follow one closure report through three tools

At 8:20, the school office has one confirmed fact. North Wing is closed today. The head teacher has yet to confirm a reopening date. Amal wants to send a notice and decide how many people should answer calls. Those are two different jobs, and a third job is making sure the notice is complete.

A **rule** runs a condition someone wrote. Set a rule that shows “Reopening date missing” if the date field is blank. On today's record it raises the flag. On tomorrow's record, if a date is present, it stays quiet. This rule has no opinion about when the building might reopen.

A **prediction** estimates an unknown from examples. Suppose comparable closures previously produced 18, 24, and 30 calls in the first hour. Their average, 24, is a starting estimate for staffing. Amal can schedule help using it and still record how many calls come in. A bigger closure or a different communication channel could make that estimate poor.

A **generator** produces text. Give it the confirmed closure and ask for two sentences for parents. It might draft “North Wing is closed today. We’ll share the reopening date when we have it.” Amal compares both sentences with the head teacher's note before sending.

Draw a line from each output to the person who uses it. The flag goes to the editor, the estimate goes to the person staffing the phones, and the checked notice goes to parents. If the generator adds a date, compare it to the source before anyone acts on it.

## Worked example

A help desk uses a rule to acknowledge every ticket, predicts which team should own it, and drafts a response with a generative model. The support employee still checks that the response answers the right question.

### Follow the example

**Given:** The office receives ‘North Wing closed. No reopening date yet.’

**Walkthrough:** A rule can flag the missing reopening date. A prediction can estimate call volume using past closures. A generator can draft an update from the confirmed note. Only the last step produces text for families, and a person checks it before sending.

## Try it yourself

Classify three tasks as rules, predictions, or generation. Warn when a field is empty, estimate when a parcel will arrive, and draft an update to the customer.

??? success "Compare your answer"
    The missing-field warning is a rule, the arrival estimate is prediction, and the draft update is generation.

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [Why confident answers can be wrong →](02-why-confident-answers-can-be-wrong.md)
{: .study-directions .study-directions--footer }
