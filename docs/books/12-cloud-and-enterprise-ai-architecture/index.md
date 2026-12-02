# Cloud and Enterprise AI Architecture

Technical course 12 · 3 sections · 6 lectures · 10–12 hours of lecture and practice time, plus the project

Design secure, governed, resilient AI platforms and map them to managed services without losing vendor-neutral reasoning.

[Start the first lecture](01-enterprise-ai-building-blocks.md){ .md-button .md-button--primary .study-start data-course="12-cloud-and-enterprise-ai-architecture" }
[Download the course notebook](../../assets/notebooks/12-cloud-and-enterprise-ai-architecture.ipynb){ .md-button download }

## Practice case · Recovery day at a public utility

Fatima designs a policy assistant for a utility. Field staff sometimes work with a poor connection. The legal team needs auditable access and the operations team needs a safe recovery path if a managed service or deployment is wrong. Her architecture review starts with those needs and then considers cloud capabilities.

This fictional case continues through the lectures.

For a documented comparison, read [Two zones and one deletion boundary](../../casebook/unisuper-recovery.md).

## Entry prerequisites

- Courses 05–11 or equivalent experience
- Cloud and identity fundamentals
- Architecture documentation

## Course outline

### Architecture and trust boundaries

- [01 · Enterprise AI Building Blocks](01-enterprise-ai-building-blocks.md){ .study-lecture data-lecture="01-enterprise-ai-building-blocks.md" }
- [02 · Identity, Data, and Trust Boundaries](02-identity-data-and-trust-boundaries.md){ .study-lecture data-lecture="02-identity-data-and-trust-boundaries.md" }

**Checkpoint**

Sketch the logical model, search, compute, and identity capabilities before picking services.

??? success "Compare your answer"
    Show a trusted identity, authorization at search, model access, and a trace. Map services only after the trust path is clear.

### AWS and Azure implementations

- [03 · AWS Managed AI](03-aws-managed-ai.md){ .study-lecture data-lecture="03-aws-managed-ai.md" }
- [04 · Azure Managed AI](04-azure-managed-ai.md){ .study-lecture data-lecture="04-azure-managed-ai.md" }

**Checkpoint**

Compare the AWS and Azure mapping. Identify which identity and data controls require verification.

??? success "Compare your answer"
    AWS IAM and Azure Entra can supply identity to the runtime. Both designs still need verified document-level access and an allowed path for telemetry.

### Portability and operating model

- [05 · Google Cloud and Portable Patterns](05-google-cloud-and-portable-patterns.md){ .study-lecture data-lecture="05-google-cloud-and-portable-patterns.md" }
- [06 · Enterprise Operating Model](06-enterprise-operating-model.md){ .study-lecture data-lecture="06-enterprise-operating-model.md" }

**Checkpoint**

Map the same design to Google Cloud and assign an owner for each operational control.

??? success "Compare your answer"
    Use the same logical contract and test cases on the Google Cloud mapping. Give identity policy, data access, and incident recovery distinct accountable owners.

## Notebook workshop

Compare the logical keys in the provider maps. Identify a capability that would need its own abstraction and conformance test.

The logical architecture remains stable while provider-specific service names change. The notebook includes the workshop and its checks. [Course code sample](../../code-samples/12-cloud-capability-map.py) · [Notebook setup](../../labs/notebooks/index.md)

<span id="book-project"></span>

## Course project

### Start here

Use a two-team policy assistant. Sketch the same model, search, identity, and logging components before mapping them to two providers covered in the course. [Download the course notebook](../../assets/notebooks/12-cloud-and-enterprise-ai-architecture.ipynb){ download }.

### What to submit

Submit an architecture diagram, a provider mapping, and evidence from a paper or local replay of one allowed read, a cross-team read, and a provider outage.

### How to check your work

Show the trusted source of identity, where document authorization is enforced, who owns recovery, and how the restricted document remains unavailable during fallback.

## Suggested three-week schedule

- **Week 1:** Complete the first section and its checkpoint.
- **Week 2:** Complete the second section and start the project.
- **Week 3:** Complete the final section and the notebook workshop. Evaluate and review the project.

## Self-review

- Compare your lecture and section answers with the supplied guidance.
- Run the notebook workshop and save the output for the original and changed case.
- Use the course project's checks to review your submission. Include a case where your approach fails or needs a handoff.

## Anchor readings

- Official AWS, Azure, and Google Cloud architecture and service documentation
- Organization security and data-governance standards

[All courses](../../courses/index.md) · [Learning paths](../../getting-started/learning-paths/index.md)
