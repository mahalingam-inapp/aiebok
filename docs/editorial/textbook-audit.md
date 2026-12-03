# Textbook Content Audit

Reviewed on 21 November 2026. The audit covers the **142 lectures in the 29-course curriculum**. It distinguishes the 78 technical book chapters from the 64 lectures used for no-code courses and applied practicums.

## What the audit found

| Lecture group | Before | After |
|---|---:|---:|
| Technical book chapters | Median 1,739 words | Median 1,605 words |
| No-code and applied lectures | Median 232 words | Median 364 words |
| Explanation section in no-code and applied lectures | Median 38 words | Median 192 words |

Counts use rendered lecture text, including headings, captions, and exercises. They exclude code blocks, launch buttons, the lecture progress row, and the new course navigation. Medians are rounded to whole words. The audit also examined the sequence of explanation, practice, evidence, and feedback. Word count identifies thin material and does not certify that a lesson teaches its objective.

The short lectures often put an objective, a definition, a scenario, and an exercise back to back. A learner could see what to do without learning how to reason from the facts to the decision. The technical chapters had substantial explanations and code. Repeated remarks about prerequisites, diagrams, and book-level samples made the reading sequence feel procedural. The technical revision trims that boilerplate and keeps the concepts, runnable examples, and knowledge checks.

## Changes across the curriculum

Each of the 64 shorter lectures now develops its own method or mechanism. A reading should define the key distinction, use it on realistic inputs, and explain what changes at a boundary or why a plausible answer fails. Some worked examples use arithmetic, such as coverage and selective risk. Others follow a sequence, such as restoring a workflow after approval or verifying a citation against the particular revision the user could see.

| Test the approach with | What to look for |
|---|---|
| [Why confident answers can be wrong](../courses/ai-literacy/02-why-confident-answers-can-be-wrong.md) | The chapter explains why plausible wording is weak evidence and shows the practical cost of confusing “next update” with “reopening.” |
| [Measure selective risk and cost](../courses/model-selection-and-adaptation/03-measure-selective-risk-and-cost.md) | A threshold comparison makes accuracy, coverage, and review workload separate observations. |
| [Citation verification and freshness checks](../courses/retrieval-system-engineering/04-citation-verification-and-freshness-checks.md) | The chapter distinguishes a valid source identifier from evidence that actually supports the answer. |
| [Rollback verification and incident review](../courses/ai-reliability-release/04-rollback-verification-and-incident-review.md) | The chapter follows a rollback decision through the affected request and the remaining manual work. |

The [real-world casebook](../casebook/index.md) provides sourced examples. Fictional scenarios inside the lectures let learners reuse the reasoning under different conditions.

## Check a course as a learner

Start on a learning path, open a course, and use **Jump to a lecture** or the previous and next links. The course overview offers to resume the last opened lecture when browser storage is available. When a learner enters through a path, links lead back to it and from the course overview to the next course. The last lecture leads to the course project. The slides keep the presenter view concise, with the longer explanation on the lecture page.

A useful follow-up audit is to observe someone learning a new topic without help. Check whether they can explain the mechanism and complete the exercise using the reading, and note which assumptions still require outside context. The present audit checks coverage and structure across the catalog. It does not measure learner outcomes.

## Engineering audit · 29 November 2026

The follow-up covers **162 lectures in 34 courses**. It checks the lessons separately from the published learning cards.

| Review | Evidence |
|---|---|
| 78 core technical lectures | Each has an outcome, concept explanations, a worked example, an independent Python demonstration, a diagnosis exercise, and feedback. The audit runs the Python from the Markdown in a fresh process. |
| 60 applied lectures | Each has a worked example and a code cell that matches the downloadable notebook. The notebook suite runs the cells in sequence, including the setup required by later lectures. |
| 24 no-code lectures | Each teaches a decision with a worked trace, a practice prompt, and answer guidance. |
| All 162 lectures | Each has its own ordered text outline of the mechanism. |
| Published learning cards | The separate audit reads the HTML emitted by MkDocs and compares learning outcomes, examples, diagrams, practice, and exact Python against the lecture source. It verifies links in both directions and the 377 concept-card entry points. |

Several code defects would have taught the wrong boundary. The tokenization and text-pipeline material now distinguishes Unicode normalization from other text policies. The embedding lesson compares both versions on each cohort. Attention computes the weighted value after masking. Context packing preserves the required fields or returns a failure. Citation checks distinguish a correct number from an incorrect unit, and plan verification tests both dependencies and order. [Attention](../books/04-transformers-and-foundation-models/02-attention.md) · [Context construction](../books/05-prompt-and-context-engineering/03-context-construction.md) · [RAG generation and citations](../books/06-knowledge-and-retrieval-systems/05-rag-generation-and-citations.md)

The [Learning cards](../concept-decks/index.md) retain the lecture’s mechanism and examples in a review sequence. They include knowledge checks with revealable guidance, and technical card sets show the same Python as their lectures. Section links let the reader return to deeper explanation and setup.

The execution checks use local or synthetic data and the notebook defaults. Hosted variants and production performance require separate evaluation. The audits check correspondence and instructional coverage. They do not measure learning outcomes.

## Introductory revision · 2 December 2026

The earlier review counted text outlines as illustrations. This revision adds ten annotated figures across two introductory courses. The AI Literacy lectures follow a school office through four decisions, from writing a closure notice to removing unnecessary personal data. The Foundations of Intelligence lectures follow a transit dispatcher and use the same data in the text, figures, and code. The workbooks and learning cards use the revised examples. [AI Literacy](../courses/ai-literacy/index.md) · [Foundations of Intelligence](../books/01-foundations-of-intelligence/index.md)

The published card audit now checks that the illustrated lectures and cards display the same figure with alternative text. The other courses still need a reader-level review of their explanations and illustrations.

## Catalog and assessment audit · 2 December 2026

The catalog-wide scan covered the published Markdown pages, including practice, reference, and library pages. Editorial fixes were made at the source so regeneration preserves them. The scan checked document structure, links, repeated and cut-off template prose, and consistency between course material and its learning artifacts.

| Area | What changed |
|---|---|
| 78 technical lectures and chapter labs | Checks use concrete cases with separate answers. Exercises say what input to change and what observation to record. The code now distinguishes invalid data from a release decision, tests approval separately from input shape, and demonstrates a checkpoint replay. |
| 92 applied and no-code lectures | The coverage audit checks every exercise and its feedback. The applied examples execute through their workbooks. The AI Literacy answer about unanimity now distinguishes an incomplete vote tally from a record that does not establish whether a decision was made. |
| 39 technical section checkpoints | Added answer guidance in the course outlines and notebooks. The search checkpoint reports equal route lengths and different routes, with the exact expansion counts. |
| 163 guided lessons | Removed the same three questions repeated under every lesson. Book-linked lessons use their chapter's cases and answers. Supplementary lessons have completion criteria specific to their exercises. |
| 36 course projects | Each brief identifies starting material, a submission, and criteria for checking it. Downloadable workbooks use the same briefs for courses that have a notebook. |
| Knowledge areas and library | Removed sentence truncation in the 20 knowledge areas. The 25 architecture pages now trace different requests and failures. Each of the 26 cloud capability pages has a relevant test. Concept cards omit generic rollout advice where it did not apply. Twenty patterns now use an example and a completion check. |
| Illustrated explanations | Added a precision and recall comparison and a masked attention chart. The charts use the actual lesson fixtures and appear in the matching learning cards and notebooks. |

For a representative check, try the group B threshold exercise before revealing its answers. The overall confusion matrix must include every group B outcome. The exercise asks what happens to precision and recall when specific counts move, because the fixture has counts and no individual prediction scores. [Evaluation lecture](../books/02-machine-learning-systems/05-evaluation-and-error-analysis.md) · [Machine Learning Systems project](../books/02-machine-learning-systems/index.md#course-project)

The structural scan reached the whole published catalog. It was not a line-by-line editorial rewrite of the library or a test with learners. Many lectures still use ordered text outlines, and the library still includes concise reference entries.

## Textbook edition review · 3 December 2026

The technical books had assessment prompts and short code examples, but many chapters jumped from definitions to a design brief. The reader had to infer the intermediate reasoning. In several places the demonstration exercised only a small part of what the surrounding prose claimed. The transformer-block chapter also reused the glossary definition for text normalization, a different operation.

The six Foundations chapters already have full walkthroughs. The other 72 technical chapters now each add a worked reading that follows a case through its mechanism, gives an observation or calculation the reader can check, and explains where the example stops supporting a conclusion. The same readings appear in the course notebooks. The learning cards use excerpts and return to the walkthrough for the derivation and limits.

| Test the material with | What to check |
|---|---|
| [Problems, Data, and Baselines](../books/02-machine-learning-systems/01-problems-data-and-baselines.md) | Fit the majority rule on earlier tickets, score it on six later tickets, and explain why four correct routes still leave both urgent requests missed. |
| [The Transformer Block](../books/04-transformers-and-foundation-models/03-the-transformer-block.md) | Follow both residual additions in the diagram and verify that changing the last token leaves all earlier outputs unchanged. The implementation uses fixed weights to isolate that behavior. |
| [Ranking and Context Selection](../books/06-knowledge-and-retrieval-systems/04-ranking-and-context-selection.md) | Compute both reciprocal-rank contributions to candidate B and distinguish fusion from reranking and evidence verification. |
| [AI Product Decisions](../courses/ai-product-decisions/index.md) | Use one front-desk pilot to connect the bottleneck, mechanism, benefit, guardrail, and next decision. |
| [Decision Models and Policies](../courses/decision-models-and-policies/index.md) | Calculate the costs of acting, waiting, and review. Work through a capacity-constrained assignment, an off-policy estimate, and a two-period plan. |

The revision also expands the six applied or no-code courses with the shortest readings. Learners can now recompute an enterprise pilot's cost, trace a fixed release revision through coding and evaluation, derive sparse serving costs, compare inference policies, and replay the same intake cases across workflow tools. In total, 32 applied or no-code lectures received new worked material. The other courses retain their existing readings. The reference library and learner outcomes require separate review.
