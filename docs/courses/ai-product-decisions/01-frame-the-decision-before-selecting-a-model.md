# Frame the decision before selecting a model

<p class="study-position" data-course="ai-product-decisions" data-lecture="01-frame-the-decision-before-selecting-a-model.md">Find the right problem · Lecture 1 of 4</p>

[Course outline](index.md#course-outline){ .study-overview } · [Compare rules, search, and generation →](02-compare-rules-search-and-generation.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Find the right problem**

    - **Frame the decision before selecting a model** (current)
    - [Compare rules, search, and generation](02-compare-rules-search-and-generation.md)

    **Set evidence and limits**

    - [Define success and guardrails](03-define-success-and-guardrails.md)
    - [Make a ship, revise, or stop decision](04-make-a-ship-revise-or-stop-decision.md)

## What you will learn

Describe a business workflow in terms of its user, friction, and outcome.

## Name the wait before naming the technology

Callers asking for hours wait in the same queue as callers who need staff attention. A new app would be visible to sponsors, but it is unclear which part of the queue it would improve.

Observe one shift and count repeat questions, time to answer, and which requests staff redirect. Pick a bottleneck such as routine lookup, then compare ways to reduce it before allocating scope to AI.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Broad proposal</li><li>Name the user and bottleneck</li><li>Define one measurable improvement</li></ol>

## How it works

Start with who does the work, which decision they make, how often it occurs, and where the current process fails. Quantifying the baseline makes proposals comparable. A narrow problem gives a pilot a result you can attribute to the change.

### Trace the job from the user's point of view

A product request such as “add a chatbot” names an interface rather than the burden it removes. Follow a caller from the moment they need an answer to the moment their task is resolved. Note where they wait, where they repeat information, and where a staff member exercises judgment.

Suppose a caller waits six minutes to ask for opening hours. The staff answer takes 20 seconds. A clear, maintained schedule page may reduce the wait without requiring people to explain their question to a model. If many callers need to understand how two written policies interact, search and a staff handoff may address a different gap. The two cases need different tests.

Turn an observation into a narrow decision. State the audience, workflow step, measured baseline, and change you can verify. Ask which other paths users take when the new feature fails. A pilot focused on a real bottleneck is easier to stop, improve, or expand than one that promises to automate the entire service.

### Calculate the part of the delay you can remove

The six-minute wait and 20-second answer add up to 380 seconds. A perfect shortcut that compresses only the staff answer cannot save more than 20 seconds on that path. A correct, findable schedule could avoid the wait altogether. Measure whether users actually find and trust the current page before building a more elaborate interface.

Write the first pilot around completing the opening-hours lookup. The audience is callers who can also use the site. The outcome is finding the correct time for the chosen branch. Compare time to the correct answer, the number of people who still call, and whether the page was accurate during a holiday closure.

## Worked example

Instead of proposing an AI help desk, target the time to route incoming requests to the correct team. Measure routing time and how often requests are reassigned.

### Follow the example

**Given:** A support lead wants a chatbot. A sample of 40 incoming requests contains 12 that bounced between teams.

**Walkthrough:** Start with a routing pilot. Measure first-team accuracy and time to a responsible owner on the same 40-case design before proposing a broader customer assistant.

## Try it yourself

Reframe ‘We need a chatbot for onboarding’ into a user, a repeated problem, and a measurable outcome.

??? success "Compare your answer"
    New hires have trouble finding the correct benefits form. Measure how many find it without contacting HR and how long it takes.

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [Compare rules, search, and generation →](02-compare-rules-search-and-generation.md)
{: .study-directions .study-directions--footer }
