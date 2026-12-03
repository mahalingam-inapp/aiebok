# Knowledge and Retrieval Systems

Technical course 06 · 3 sections · 6 lectures · 10–12 hours of lecture and practice time, plus the project

Build grounded knowledge systems whose ingestion, retrieval, generation, and citations can be evaluated separately.

[Start the first lecture](01-knowledge-outside-the-model.md){ .md-button .md-button--primary .study-start data-course="06-knowledge-and-retrieval-systems" }
[Download the course notebook](../../assets/notebooks/06-knowledge-and-retrieval-systems.ipynb){ .md-button download }

## Practice case · The policy that changed on Monday

Imani answers employee reimbursement questions. On Friday the limit is $80. A policy update makes it $60 on Monday and adds an exception for approved field work. Old copies are still in email attachments. Imani wants one answer that shows its evidence and explains which rule applied when a purchase was made.

This fictional case continues through the lectures.

For a documented comparison, read [A chatbot answer that changed a travel decision](../../casebook/bereavement-fares.md).

## Entry prerequisites

- Courses 03–05 or equivalent experience
- Embeddings and search
- Structured model output

## Course outline

### Knowledge strategy and ingestion

- [01 · Knowledge Outside the Model](01-knowledge-outside-the-model.md){ .study-lecture data-lecture="01-knowledge-outside-the-model.md" }
- [02 · Document Ingestion](02-document-ingestion.md){ .study-lecture data-lecture="02-document-ingestion.md" }

**Checkpoint**

Sketch source identifiers and chunk lineage for two versions of the same policy.

??? success "Compare your answer"
    Keep a stable source identifier and a version identifier for each revision. Each chunk points to its version and original section or page.

### Retrieval and reranking

- [03 · Retrieval](03-retrieval.md){ .study-lecture data-lecture="03-retrieval.md" }
- [04 · Ranking and Context Selection](04-ranking-and-context-selection.md){ .study-lecture data-lecture="04-ranking-and-context-selection.md" }

**Checkpoint**

Compare two ranked lists and trace how reciprocal rank fusion combines them.

??? success "Compare your answer"
    For [A, B] and [B, C], B scores 1/62 + 1/61 with the worksheet's k = 60. A and C appear only once and rank below B.

### Grounded answers and enterprise constraints

- [05 · RAG Generation and Citations](05-rag-generation-and-citations.md){ .study-lecture data-lecture="05-rag-generation-and-citations.md" }
- [06 · Advanced and Enterprise RAG](06-advanced-and-enterprise-rag.md){ .study-lecture data-lecture="06-advanced-and-enterprise-rag.md" }

**Checkpoint**

Define pass cases for authorized evidence, no relevant evidence, and a citation to the wrong passage.

??? success "Compare your answer"
    An authorized source supports the requested claim. No matching source leads to abstention. The wrong passage fails even when it belongs to the right document.

## Notebook workshop

Build rankings with one shared candidate. Test how agreement affects rank before evaluating citation faithfulness separately.

In the applied exercise for Lecture 05, you will evaluate grounded answers against an access boundary.

Documents appearing high in both rankings receive the strongest reciprocal-rank-fusion scores. The notebook includes the workshop and its checks. [Course code sample](../../code-samples/06-hybrid-rag.py) · [Notebook setup](../../labs/notebooks/index.md)

<span id="book-project"></span>

## Course project

### Start here

Start with the authorized travel and payroll passages in Lecture 5. Add a superseded travel passage and a question with no matching evidence. [Download the course notebook](../../assets/notebooks/06-knowledge-and-retrieval-systems.ipynb){ download }.

### What to submit

Submit a small policy answerer and a table recording query, role, returned source IDs, answer text, and verification result.

### How to check your work

An employee can get the current travel answer but cannot see payroll text. Unknown requests abstain. A source pointing to the wrong version or supporting a different claim fails separately from retrieval.

## Suggested three-week schedule

- **Week 1:** Complete the first section and its checkpoint.
- **Week 2:** Complete the second section and start the project.
- **Week 3:** Complete the final section and the notebook workshop. Evaluate and review the project.

## Self-review

- Compare your lecture and section answers with the supplied guidance.
- Run the notebook workshop and save the output for the original and changed case.
- Use the course project's checks to review your submission. Include a case where your approach fails or needs a handoff.

## Anchor readings

- Lewis et al. — [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401)
- Karpukhin et al. — [Dense Passage Retrieval](https://arxiv.org/abs/2004.04906)
- Cormack, Clarke, and Büttcher — [Reciprocal Rank Fusion](https://doi.org/10.1145/1571941.1572114)

[All courses](../../courses/index.md) · [Learning paths](../../getting-started/learning-paths/index.md)
