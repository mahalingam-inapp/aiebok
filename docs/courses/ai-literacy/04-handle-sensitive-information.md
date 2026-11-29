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

## How it works

Check the organization's policy, the tool's approval for the data, and whether the task needs the information. Sensitive details can appear in text, attachments, transcripts, and metadata. Removing names may leave other details that identify a person.

### Minimize the data before you think about the prompt

Start with a copy of the task description, then list the facts the tool actually needs. For a closure announcement, the date, building, and audience category are enough. A spreadsheet with family names, email addresses, accessibility needs, and pickup arrangements adds exposure without improving the public draft.

Removing names is only one step. A unique combination of class, date, and event can still point to a specific child. A substitute example is often easier to verify: write a fictitious situation with the same form and no real personal details, then adapt the output privately. Follow your organization’s rules for which tools can handle which classes of information.

Checking the input and checking the output are separate jobs. An approved input might still produce a draft with inappropriate inferred details. Before sharing it, read it as the intended audience would and ask whether it reveals anything they do not need to know. Assign that check to a person, rather than relying on a line in the prompt.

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
