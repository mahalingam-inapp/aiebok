# Lab Catalog

**83 labs** — 78 chapter labs below plus 5 starter labs on [Hands-on start](start-here.md).

Each row links the lab doc, runnable entrypoint, and chapter practice objective.

??? abstract "Book 01 — Foundations of Intelligence (6)"
    | § | Lab | Run | Practice objective |
    | --- | --- | --- | --- |
    | 1.1 | [What Intelligence Means](0101-what-intelligence-means.md) | `labs/0101-what-intelligence-means/main.py` | Add an all-clear and a routine message. Predict the routes, then compare them with the dispatcher's labels. |
    | 1.2 | [From Symbols to Statistics](0102-from-symbols-to-statistics.md) | `labs/0102-from-symbols-to-statistics/main.py` | Add a report with unknown passenger status. Predict its queue and explain who verifies it before dispatch. |
    | 1.3 | [Search, Planning, and Decisions](0103-search-planning-and-decisions.md) | `labs/0103-search-planning-and-decisions/main.py` | Keep the gate locked and lower the Detour travel time to 9 minutes. Predict and check the chosen route. Compare hop count with travel time. |
    | 1.4 | [The Mathematics Engineers Need](0104-the-mathematics-engineers-need.md) | `labs/0104-the-mathematics-engineers-need/main.py` | Double vector A while holding Q fixed. Calculate dot product and cosine, then confirm both in Python. |
    | 1.5 | [Learning and Generalization](0105-learning-and-generalization.md) | `labs/0105-learning-and-generalization/main.py` | Change the observed time at holdout queue size five from 10 to 15 minutes. Recompute the fitted line's holdout error. |
    | 1.6 | [Engineering with Uncertainty](0106-engineering-with-uncertainty.md) | `labs/0106-engineering-with-uncertainty/main.py` | Double the cost of a missed urgent report. Recalculate the total cost at each threshold and identify which totals changed. |

??? abstract "Book 02 — Machine Learning Systems (6)"
    | § | Lab | Run | Practice objective |
    | --- | --- | --- | --- |
    | 2.1 | [Problems, Data, and Baselines](0201-problems-data-and-baselines.md) | `labs/0201-problems-data-and-baselines/main.py` | Draw a split for six synthetic tickets, two of which share an incident ID. Reserve the newest incident and show which features exist before a new ticket is routed. |
    | 2.2 | [Supervised Learning](0202-supervised-learning.md) | `labs/0202-supervised-learning/main.py` | Run the logistic regression demo. Record its weights, add a small L2 penalty to the gradient, then compare how the weight magnitudes change on the same rows. |
    | 2.3 | [Unsupervised and Representation Learning](0203-unsupervised-and-representation-learning.md) | `labs/0203-unsupervised-and-representation-learning/main.py` | Run the term-vector example. Add another synthetic ticket to each group and compare dot products with and without a shared boilerplate term. |
    | 2.4 | [Neural Networks](0204-neural-networks.md) | `labs/0204-neural-networks/main.py` | Compute the displayed output-weight gradient by hand. Change the target in a copy of the fixture and predict the gradient's sign before running it. |
    | 2.5 | [Evaluation and Error Analysis](0205-evaluation-and-error-analysis.md) | `labs/0205-evaluation-and-error-analysis/main.py` | Use the demonstration's overall and group B counts. Model a lower cutoff by moving two group B false negatives to true positives and three true negatives to false positives. Update both group B and overall counts, then recompute precision and recall. |
    | 2.6 | [The ML Lifecycle](0206-the-ml-lifecycle.md) | `labs/0206-the-ml-lifecycle/main.py` | Run the complete and incomplete records. Add a record with debt missing, then check the reported field. Explain why one bad request may call for a hold while a sudden rise in invalid records may justify rollback. |

??? abstract "Book 03 — Language and Representation (6)"
    | § | Lab | Run | Practice objective |
    | --- | --- | --- | --- |
    | 3.1 | [Why Language Is Hard](0301-why-language-is-hard.md) | `labs/0301-why-language-is-hard/main.py` | Write two interpretations for “Can I roll PTO?” and one clarification request. Add an exact policy-ID query and a paraphrase with the same expected source. |
    | 3.2 | [Corpora and Text Pipelines](0302-corpora-and-text-pipelines.md) | `labs/0302-corpora-and-text-pipelines/main.py` | Run the normalization example with composed and decomposed café. Add a format character case. Store the original alongside the normalized form and record which changes are deliberate. |
    | 3.3 | [Tokenization](0303-tokenization.md) | `labs/0303-tokenization/main.py` | Follow the toy pair counts. Change one repeated pair and predict which pair wins. Keep a tie-breaking rule you can apply by hand. |
    | 3.4 | [From Sparse Features to Embeddings](0304-from-sparse-features-to-embeddings.md) | `labs/0304-from-sparse-features-to-embeddings/main.py` | Add a third document containing the rare term to the toy corpus. Compare its weight before and after. Keep raw term count in the comparison. |
    | 3.5 | [Similarity and Vector Search](0305-similarity-and-vector-search.md) | `labs/0305-similarity-and-vector-search/main.py` | Run the dense ranking. Add a highly similar candidate from the wrong team and write a test that excludes it before choosing the top allowed result. |
    | 3.6 | [Embedding Systems in Production](0306-embedding-systems-in-production.md) | `labs/0306-embedding-systems-in-production/main.py` | Keep the English and French examples as separate test groups. Add one plausible but wrong answer and compare the two versions on both groups. |

??? abstract "Book 04 — Transformers and Foundation Models (6)"
    | § | Lab | Run | Practice objective |
    | --- | --- | --- | --- |
    | 4.1 | [Sequence Models Before Transformers](0401-sequence-models-before-transformers.md) | `labs/0401-sequence-models-before-transformers/main.py` | List the candidates returned from the bigram example. Construct two prefixes with the same final token but different required next tokens and show why a bigram cannot distinguish them. |
    | 4.2 | [Attention](0402-attention.md) | `labs/0402-attention/main.py` | Run the attention example and compute the weighted value by hand. Change which key is masked, then record the output and the masked key's weight. |
    | 4.3 | [The Transformer Block](0403-the-transformer-block.md) | `labs/0403-the-transformer-block/main.py` | Trace the input, per-head scores, and both residual shapes. Repeat with width 12 and three heads, then confirm that changing the last token still leaves earlier outputs unchanged. |
    | 4.4 | [Training Foundation Models](0404-training-foundation-models.md) | `labs/0404-training-foundation-models/main.py` | Use the demo's token and batch assumptions to estimate updates for a corpus twice as large. Mark which assumptions would break if many rows were duplicated. |
    | 4.5 | [Inference and Sampling](0405-inference-and-sampling.md) | `labs/0405-inference-and-sampling/main.py` | Keep logits fixed and compare probabilities at temperatures 0.5 and 2.0. Then try equal logits and predict whether temperature will change the probabilities. |
    | 4.6 | [Model Families and Selection](0406-model-families-and-selection.md) | `labs/0406-model-families-and-selection/main.py` | Write down the example router's costs for its low- and high-risk cases. Add a case where the cheapest option misses a required behavior and define a measurement that would establish whether it is eligible. |

??? abstract "Book 05 — Prompt and Context Engineering (6)"
    | § | Lab | Run | Practice objective |
    | --- | --- | --- | --- |
    | 5.1 | [Instructions That Work](0501-instructions-that-work.md) | `labs/0501-instructions-that-work/main.py` | Compare the two prompts on one answerable policy question and one question with no supporting source. Write the expected source or abstention before asking a model or simulating the response. |
    | 5.2 | [Structured Generation](0502-structured-generation.md) | `labs/0502-structured-generation/main.py` | Run the validator against a valid response, invalid JSON, and a wrong field type. Add a valid value with a wrong source and identify the separate factual check it needs. |
    | 5.3 | [Context Construction](0503-context-construction.md) | `labs/0503-context-construction/main.py` | Run the packer twice. Change the budget enough to remove one optional passage, then go below the minimum required size. Record the retained IDs or the failure result. |
    | 5.4 | [Conversation and Memory](0504-conversation-and-memory.md) | `labs/0504-conversation-and-memory/main.py` | Give the memory selector a newer stale summary and an authoritative database entry. Explain how the two records should be ranked, then test the policy for an unavailable authoritative source. |
    | 5.5 | [Context Failure and Security](0505-context-failure-and-security.md) | `labs/0505-context-failure-and-security/main.py` | Run the local authorization fixture on a permitted and denied write. Keep the proposal identical and change only the trusted allowlist. Check that the denied case has no effect. |
    | 5.6 | [Prompt and Context Operations](0506-prompt-and-context-operations.md) | `labs/0506-prompt-and-context-operations/main.py` | Record the versions and quality change in the rollback example. Change the candidate score, predict which decision changes, and identify the version you would restore. |

??? abstract "Book 06 — Knowledge and Retrieval Systems (6)"
    | § | Lab | Run | Practice objective |
    | --- | --- | --- | --- |
    | 6.1 | [Knowledge Outside the Model](0601-knowledge-outside-the-model.md) | `labs/0601-knowledge-outside-the-model/main.py` | Match three requests to data sources: today's count, the exact page of a handbook, and a friendlier draft. Explain what would make each answer checkable. |
    | 6.2 | [Document Ingestion](0602-document-ingestion.md) | `labs/0602-document-ingestion/main.py` | Draw two versions of the same policy table. Give each indexed chunk a version, source, location, and effective access rule. Mark which records an unauthorized user may retrieve. |
    | 6.3 | [Retrieval](0603-retrieval.md) | `labs/0603-retrieval/main.py` | Run the ranking fixture on an exact match and a paraphrase. Record the expected source and top result. Add a miss and compute the new recall at one across the queries. |
    | 6.4 | [Ranking and Context Selection](0604-ranking-and-context-selection.md) | `labs/0604-ranking-and-context-selection/main.py` | Use ranking lists [A, B] and [B, C]. Calculate their fused scores using the workbook rule and verify the top result. Add a tie and describe how ordering is decided. |
    | 6.5 | [RAG Generation and Citations](0605-rag-generation-and-citations.md) | `labs/0605-rag-generation-and-citations/main.py` | Change the answer in the citation fixture while keeping its source ID. Test a wrong number and a wrong unit, and show the abstention when the source is absent. |
    | 6.6 | [Advanced and Enterprise RAG](0606-advanced-and-enterprise-rag.md) | `labs/0606-advanced-and-enterprise-rag/main.py` | Use the single-limit and tenure-dependent questions from the demo. Compare the chosen route and cost and specify a case where the cheap route should hand off. |

??? abstract "Book 07 — Reasoning and Tool Use (6)"
    | § | Lab | Run | Practice objective |
    | --- | --- | --- | --- |
    | 7.1 | [Reasoning as Search](0701-reasoning-as-search.md) | `labs/0701-reasoning-as-search/main.py` | Run the bounded-search example at the supplied budget and a smaller one. Record what was expanded, what remains, and how you would distinguish partial progress from success. |
    | 7.2 | [Planning](0702-planning.md) | `labs/0702-planning/main.py` | Run the plan verifier with the steps in order, then swap two dependent steps. Add a missing-source test and record which condition prevents execution. |
    | 7.3 | [Verification and Critique](0703-verification-and-critique.md) | `labs/0703-verification-and-critique/main.py` | Add a third candidate with a high quality score but an unsupported citation. Confirm that the verifier excludes it before sorting by quality. |
    | 7.4 | [Tools as Capability Boundaries](0704-tools-as-capability-boundaries.md) | `labs/0704-tools-as-capability-boundaries/main.py` | Replay the read-only search tool with a valid string, a blank string, and a list. Record where shape validation rejects a case and describe the separate access check. |
    | 7.5 | [MCP and Integration Protocols](0705-mcp-and-integration-protocols.md) | `labs/0705-mcp-and-integration-protocols/main.py` | For a mock MCP resource, record its schema, show one allowed read and one denied read, and identify where scope is derived from authenticated identity. |
    | 7.6 | [Reasoning-System Economics](0706-reasoning-system-economics.md) | `labs/0706-reasoning-system-economics/main.py` | Compare the fixture's cost and quality for the two routes. Choose a maximum budget and write down when unresolved cases should pass to review. |

??? abstract "Book 08 — Agent Systems (6)"
    | § | Lab | Run | Practice objective |
    | --- | --- | --- | --- |
    | 8.1 | [Agent or Workflow?](0801-agent-or-workflow.md) | `labs/0801-agent-or-workflow/main.py` | Write a state table for the example workflow with a pause branch for a failed service. Give one concrete observation that would require changing the plan after recovery. |
    | 8.2 | [The Agent Loop](0802-the-agent-loop.md) | `labs/0802-the-agent-loop/main.py` | Run the loop with its original budget and then with a smaller budget. Make the completion status distinguish goal reached from budget spent. |
    | 8.3 | [Agent Memory and Recovery](0803-agent-memory-and-recovery.md) | `labs/0803-agent-memory-and-recovery/main.py` | Copy the example checkpoint and simulate a crash after a successful write. Replay using a stable request key and record how many destination records exist. |
    | 8.4 | [Agent Patterns](0804-agent-patterns.md) | `labs/0804-agent-patterns/main.py` | Compare one workflow with a supervisor and two readers for the same small task. List calls, expected handoffs, and how both approaches check the same final fact. |
    | 8.5 | [Multi-Agent Systems](0805-multi-agent-systems.md) | `labs/0805-multi-agent-systems/main.py` | Replay the two conflicting policy caps. Add the version and source of each value, and return a review result when there is no controlling source. |
    | 8.6 | [Operating Long-Running Agents](0806-operating-long-running-agents.md) | `labs/0806-operating-long-running-agents/main.py` | Draw the lease timeline for two simulated workers. Identify when takeover is allowed and demonstrate how the destination prevents a duplicate write. |

??? abstract "Book 09 — AI Software and Product Engineering (6)"
    | § | Lab | Run | Practice objective |
    | --- | --- | --- | --- |
    | 9.1 | [Discovering the Right Problem](0901-discovering-the-right-problem.md) | `labs/0901-discovering-the-right-problem/main.py` | Draw the existing onboarding process and identify where the delay occurs. Compare a checklist and an assistant using time to verified access and missed approvals. |
    | 9.2 | [Specification-Driven Development](0902-specification-driven-development.md) | `labs/0902-specification-driven-development/main.py` | Add a missing-evidence acceptance example to the workbook. Show a permissive implementation failing it and a conservative implementation passing it. |
    | 9.3 | [AI-Native Development Workflow](0903-ai-native-development-workflow.md) | `labs/0903-ai-native-development-workflow/main.py` | Write a brief for a synthetic checkpoint bug. Include the file boundary, failing replay, allowed changes, and expected evidence from the review. |
    | 9.4 | [Testing AI Systems](0904-testing-ai-systems.md) | `labs/0904-testing-ai-systems/main.py` | Write an exact test for the output schema and a separate scenario test for a missing fact. Show which check catches a plausible unsupported answer. |
    | 9.5 | [Human-Centered AI UX](0905-human-centered-ai-ux.md) | `labs/0905-human-centered-ai-ux/main.py` | Sketch a confirmation panel for one proposed change. Show its exact target and source, a cancel path, and either undo or a clear explanation that the effect is permanent. |
    | 9.6 | [Experiments, Adoption, and Value](0906-experiments-adoption-and-value.md) | `labs/0906-experiments-adoption-and-value/main.py` | Begin with 15% time savings. Run the release gate with one clean result and one with a missed approval rate above the allowed limit. Record the decision and explain whether your time estimate includes review. |

??? abstract "Book 10 — Evaluation, Safety, and Governance (6)"
    | § | Lab | Run | Practice objective |
    | --- | --- | --- | --- |
    | 10.1 | [Evaluation as Requirements](1001-evaluation-as-requirements.md) | `labs/1001-evaluation-as-requirements/main.py` | Specify an answerable request and a critical failure case. For each, provide the source, expected outcome, and a concrete result that should fail the evaluation. |
    | 10.2 | [Metrics and Human Judgment](1002-metrics-and-human-judgment.md) | `labs/1002-metrics-and-human-judgment/main.py` | Apply a small rubric to four paired reviews. Calculate raw agreement and write one clarified rule that resolves an actual disagreement. |
    | 10.3 | [Evaluation by System Stage](1003-evaluation-by-system-stage.md) | `labs/1003-evaluation-by-system-stage/main.py` | Add a case with correct retrieval and an invalid response shape. Show the first failing stage, then compare that diagnosis with an overall pass count. |
    | 10.4 | [Security of AI Systems](1004-security-of-ai-systems.md) | `labs/1004-security-of-ai-systems/main.py` | Use a synthetic local fixture to test that a disallowed write is denied even when the parsed input is well formed. Record the state before and after and include a permitted control. |
    | 10.5 | [Responsible AI and Risk](1005-responsible-ai-and-risk.md) | `labs/1005-responsible-ai-and-risk/main.py` | Compare grammar assistance and a promotion recommendation. Name the affected person, what an erroneous output would change, and a way for someone to correct the evidence. |
    | 10.6 | [Governance and Assurance](1006-governance-and-assurance.md) | `labs/1006-governance-and-assurance/main.py` | Make a release record for a fictional revision. Remove the rollback plan from the evidence packet, then state who can review it and what the missing plan must prove. |

??? abstract "Book 11 — Training, Serving, and AI Operations (6)"
    | § | Lab | Run | Practice objective |
    | --- | --- | --- | --- |
    | 11.1 | [Choosing Adaptation](1101-choosing-adaptation.md) | `labs/1101-choosing-adaptation/main.py` | Classify a stale policy fact, inconsistent JSON format, and a current inventory count. Pick the smallest intervention and define how to test each result. |
    | 11.2 | [Post-Training Methods](1102-post-training-methods.md) | `labs/1102-post-training-methods/main.py` | Create one example reference answer and one preferred/rejected pair for the same synthetic request. Explain which method would use each and define a held-out regression case. |
    | 11.3 | [Dataset Engineering](1103-dataset-engineering.md) | `labs/1103-dataset-engineering/main.py` | Find the overlapping case ID in the sample data. Add a copy with a new ID and devise a split that keeps the two records together. |
    | 11.4 | [Inference Infrastructure](1104-inference-infrastructure.md) | `labs/1104-inference-infrastructure/main.py` | Use the simulated batch sizes in the demonstration. Calculate relative throughput, then add a queue delay estimate and explain how you would measure real tail latency. |
    | 11.5 | [Deployment and Routing](1105-deployment-and-routing.md) | `labs/1105-deployment-and-routing/main.py` | Write two routes for a synthetic request. Mark the hosted route prohibited for one data class and test that it cannot be selected even when it is cheaper. |
    | 11.6 | [LLMOps](1106-llmops.md) | `labs/1106-llmops/main.py` | Replay the rollback example at two candidate scores. Record the selected version, the gate result, and the request you would use to verify recovery. |

??? abstract "Book 12 — Cloud and Enterprise AI Architecture (6)"
    | § | Lab | Run | Practice objective |
    | --- | --- | --- | --- |
    | 12.1 | [Enterprise AI Building Blocks](1201-enterprise-ai-building-blocks.md) | `labs/1201-enterprise-ai-building-blocks/main.py` | Map one policy question to the gateway, identity, retrieval, model, and logging components. Mark which component owns each decision before assigning cloud services. |
    | 12.2 | [Identity, Data, and Trust Boundaries](1202-identity-data-and-trust-boundaries.md) | `labs/1202-identity-data-and-trust-boundaries/main.py` | Draw Alice's permitted and denied query paths across two teams. Show where authentic identity is checked and where the source decision is enforced. |
    | 12.3 | [AWS Managed AI](1203-aws-managed-ai.md) | `labs/1203-aws-managed-ai/main.py` | Use the example AWS mapping for a synthetic policy assistant. Add a test for which runtime identity can read which record. Keep deployment optional. |
    | 12.4 | [Azure Managed AI](1204-azure-managed-ai.md) | `labs/1204-azure-managed-ai/main.py` | Map a group claim to an Azure search filter and test a user removed from that group. Document what remains under the application owner's control. |
    | 12.5 | [Google Cloud and Portable Patterns](1205-google-cloud-and-portable-patterns.md) | `labs/1205-google-cloud-and-portable-patterns/main.py` | Use the workbook's provider mappings to draw the same request through two clouds. Separate portable source data from provider-specific indexing and permissions. |
    | 12.6 | [Enterprise Operating Model](1206-enterprise-operating-model.md) | `labs/1206-enterprise-operating-model/main.py` | Write a service catalog entry for the shared gateway. Name the owner for outages and the owner for evaluating a new team's use case. |

??? abstract "Book 13 — Multimodal and Frontier Systems (6)"
    | § | Lab | Run | Practice objective |
    | --- | --- | --- | --- |
    | 13.1 | [Vision and Document Intelligence](1301-vision-and-document-intelligence.md) | `labs/1301-vision-and-document-intelligence/main.py` | Use a synthetic two-row table and extract one amount with a page and region. Add a wrong-row fixture and show how a reviewer detects it. |
    | 13.2 | [Speech and Audio](1302-speech-and-audio.md) | `labs/1302-speech-and-audio/main.py` | Transcribe or use a supplied short reference and mark a low-confidence span. Report word errors separately from speaker attribution errors. |
    | 13.3 | [Image and Video Generation](1303-image-and-video-generation.md) | `labs/1303-image-and-video-generation/main.py` | Score one synthetic generated asset on brand, safety, and provenance. Change the rights status and show whether the same asset can still be released. |
    | 13.4 | [Computer Use and Embodied Action](1304-computer-use-and-embodied-action.md) | `labs/1304-computer-use-and-embodied-action/main.py` | On a mock interface, specify a reversible preview and a state-changing confirmation. Show what information an approver sees and when an interrupted effect can be retried. |
    | 13.5 | [Long Context, World Models, and Continual Learning](1305-long-context-world-models-and-continual-lea.md) | `labs/1305-long-context-world-models-and-continual-lea/main.py` | Compare the workbook's fixture options on the same request. Add a restart requirement and identify which option exposes saved state for inspection. |
    | 13.6 | [How to Track the Frontier](1306-how-to-track-the-frontier.md) | `labs/1306-how-to-track-the-frontier/main.py` | Choose a measurable claim, define a matched baseline, and record what would falsify it. Run a local comparison or mark your plan as awaiting measurement. |

