# Handle sensitive information

<p class="study-position" data-course="ai-literacy" data-lecture="04-handle-sensitive-information.md">Decide when to trust the output · Lecture 4 of 4</p>

[← Choose an appropriate use](03-choose-an-appropriate-use.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Recognize the capabilities**

    - [What AI can do](01-what-ai-can-do.md)
    - [Why confident answers can be wrong](02-why-confident-answers-can-be-wrong.md)

    **Decide when to trust the output**

    - [Choose an appropriate use](03-choose-an-appropriate-use.md)
    - **Handle sensitive information** (current)

## What you will learn

Decide whether information can be shared with an AI tool.

## Remove a detail if it does no work

Amal wants to paste the parent mailing sheet to tailor the draft. The public announcement can be written without children's names or contact details.

Provide the public facts and an audience description instead. Before sharing a file, check whether each field changes the task outcome and what your organization allows. Replacing names alone can leave combinations of details that still identify someone.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Sensitive request</li><li>Keep only authorized task data</li><li>Ask a person if unsure</li></ol>

<figure class="lecture-figure" markdown="1">

![The event time, location, and audience are enough to draft this notice. The roster and contact details stay with the school.](../../assets/illustrations/literacy-04.png)

<figcaption>The event time, location, and audience are enough to draft this notice. The roster and contact details stay with the school.</figcaption>
</figure>

## How it works

Check the organization's policy, the tool's approval for the data, and whether the task needs the information. Sensitive details can appear in text, attachments, transcripts, and metadata. Removing names may leave other details that identify a person.

### Build a prompt from the minimum useful facts

A coworker sends Amal the parent contact list and says, “Tell families the workshop moved.” The attachment has names, phone numbers, classroom rosters, and the new room. Separate **drafting** a notice from **delivering** it. A draft needs the new room and time. The existing school system can handle delivery to the correct audience separately.

Write the draft request by hand: “Draft a notice for families registered for Thursday's 3 p.m. workshop. The workshop moves to Room 12. The entrance instructions are being confirmed.” Check that those facts are approved for the tool before submitting. Leave the attachment out.

Removing names is useful only if what remains is appropriate. A rare event, a class, and an unusual accommodation can identify a student without a name. If the job only needs the notice format, replace the event and details with a fictional example first. Then adapt the template inside the approved school system.

Check the response as well. A fluent answer could infer something never supplied, such as “wheelchair entrance unavailable.” Remove that claim or ask facilities to confirm it. The finished text should say which location is confirmed and what is still pending.

## Worked example

To improve the tone of a customer email, you can use a synthetic example that preserves the writing problem while removing the real account, contact, and order details.

### Follow the example

**Given:** A draft request includes a student roster, parent phone numbers, and a confirmed event time.

**Walkthrough:** Extract the time, place, and audience category into a new brief. Keep the roster with the school. Verify the resulting notice against the confirmed event information.

## Try it yourself

A teammate wants to paste a spreadsheet containing real customer complaints into a public assistant for rewriting. Propose a safer way to practice.

??? success "Compare your answer"
    Use invented examples or an approved internal tool with suitable access controls. Share only fields needed for the exercise.

## Continue

[← Choose an appropriate use](03-choose-an-appropriate-use.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
