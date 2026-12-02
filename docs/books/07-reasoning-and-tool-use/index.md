# Reasoning and Tool Use

Technical course 07 · 3 sections · 6 lectures · 10–12 hours of lecture and practice time, plus the project

Understand when inference-time search, planning, verification, and external tools improve task outcomes.

[Start the first lecture](01-reasoning-as-search.md){ .md-button .md-button--primary .study-start data-course="07-reasoning-and-tool-use" }
[Download the course notebook](../../assets/notebooks/07-reasoning-and-tool-use.ipynb){ .md-button download }

## Practice case · A permit desk with three sources of truth

Ravi wants to help permit clerks answer requests that span an address register, planning rules, and human approval. Some checks are deterministic. Some require evidence from more than one source. The clerk remains responsible for sending the final decision.

This fictional case continues through the lectures.

For a documented comparison, read [Why GitHub paused queued work](../../casebook/paused-jobs.md).

## Entry prerequisites

- Courses 01 and 04–06 or equivalent experience
- Search and planning
- Typed software interfaces

## Course outline

### Search and planning

- [01 · Reasoning as Search](01-reasoning-as-search.md){ .study-lecture data-lecture="01-reasoning-as-search.md" }
- [02 · Planning](02-planning.md){ .study-lecture data-lecture="02-planning.md" }

**Checkpoint**

Specify the goal, allowed actions, and stop condition for a small research workflow.

??? success "Compare your answer"
    For a policy comparison, allow reading and validating dated records, then compare. Stop on both verified records or when the deadline leaves the evidence unresolved.

### Verification and tool contracts

- [03 · Verification and Critique](03-verification-and-critique.md){ .study-lecture data-lecture="03-verification-and-critique.md" }
- [04 · Tools as Capability Boundaries](04-tools-as-capability-boundaries.md){ .study-lecture data-lecture="04-tools-as-capability-boundaries.md" }

**Checkpoint**

Pass a complete plan and then swap two dependent steps. Compare the verifier's decisions.

??? success "Compare your answer"
    The complete plan passes only when the prerequisites precede dependent steps. The verifier should reject an otherwise complete plan with the order reversed.

### Integrations and reasoning cost

- [05 · MCP and Integration Protocols](05-mcp-and-integration-protocols.md){ .study-lecture data-lecture="05-mcp-and-integration-protocols.md" }
- [06 · Reasoning-System Economics](06-reasoning-system-economics.md){ .study-lecture data-lecture="06-reasoning-system-economics.md" }

**Checkpoint**

List the minimum tool fields and estimate the budget for one verification retry.

??? success "Compare your answer"
    For a read-only search, require a query and a verified caller scope. Set a deadline per attempt and count both initial and retry costs against the total.

## Notebook workshop

Construct a plan that contains every step but places the final review too early. Compare it with the valid plan.

Only the plan containing every required step in dependency order should pass verification. The notebook includes the workshop and its checks. [Course code sample](../../code-samples/07-planner-verifier.py) · [Notebook setup](../../labs/notebooks/index.md)

<span id="book-project"></span>

## Course project

### Start here

Use the workbook planner and verifier. Provide two dated snippets, one missing-source case, and one plan with steps out of order. [Download the course notebook](../../assets/notebooks/07-reasoning-and-tool-use.ipynb){ download }.

### What to submit

Submit a bounded research workflow that records its plan, tool results, evidence IDs, and final verified answer or unresolved status.

### How to check your work

The valid plan completes, the misordered plan is rejected, and the missing-source case ends within the declared call budget without an unsupported answer.

## Suggested three-week schedule

- **Week 1:** Complete the first section and its checkpoint.
- **Week 2:** Complete the second section and start the project.
- **Week 3:** Complete the final section and the notebook workshop. Evaluate and review the project.

## Self-review

- Compare your lecture and section answers with the supplied guidance.
- Run the notebook workshop and save the output for the original and changed case.
- Use the course project's checks to review your submission. Include a case where your approach fails or needs a handoff.

## Anchor readings

- Yao et al. — ReAct
- Primary protocol specifications for the tool interfaces studied

[All courses](../../courses/index.md) · [Learning paths](../../getting-started/learning-paths/index.md)
