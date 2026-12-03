"""Generate the guided AIEBOK books from a reviewed curriculum catalog.

The generated Markdown is committed to the repository so deployment never
depends on this script. Edit the catalog, rerun, review the diff, then build.
"""
from pathlib import Path
import re

from book_readings import BOOK_READINGS
from chapter_catalog import get_worked_example
from chapter_enrichments import (
    failure_clinic,
    render_chapter_hook,
    render_knowledge_check,
)
from concept_library import render_concept_reading, render_core_concepts
from course_catalog import TECHNICAL_COURSES
from course_checkpoints import CHECKPOINT_GUIDANCE
from course_projects import technical_project
from intro_lectures import (
    FOUNDATIONS_CONCEPTS,
    FOUNDATIONS_OBJECTIVES,
    FOUNDATIONS_REVIEW,
    FOUNDATIONS_WALKTHROUGHS,
    lecture_figure,
)
from lecture_illustrations import mechanism, render_mechanism
from lecture_cases import CASES, course_case_intro, lecture_case
from learning_cards import render_book_catalog_cards, render_book_cluster_cards
from spec_driven_content import render_chapter_spec_section
from study_navigation import directions, lecture_outline, lecture_progress, outline_link, start_course

ROOT = Path(__file__).resolve().parents[1]
BOOKS_DIR = ROOT / "docs" / "books"


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def course_slug(number: int, title: str) -> str:
    return f"{number:02d}-{slug(title)}"


def chapter_filename(number: int, title: str) -> str:
    return f"{number:02d}-{slug(title)}.md"


BOOKS = [
    {
        "title": "Foundations of Intelligence",
        "goal": "Understand intelligence as search, learning, representation, decision-making, and feedback before studying language models.",
        "chapters": [
            ("What Intelligence Means", "Follow a lift report from the rider's words to a dispatch action. See which part of the system understood enough to help and where it lost a crucial detail.", ["goal-directed behavior", "rational agents", "bounded rationality", "capability decomposition", "feedback"], "Add an all-clear and a routine message. Predict the routes, then compare them with the dispatcher's labels.", "Judge a system by the actions it takes under the information and constraints it has."),
            ("From Symbols to Statistics", "Compare a keyword rule with a rule that uses a verified passenger status. See where a learned model could help and what its output would need to establish.", ["symbolic AI", "expert systems", "knowledge representation", "statistical learning", "deep learning"], "Add a report with unknown passenger status. Predict its queue and explain who verifies it before dispatch.", "Separate the evidence you can establish from the action you take on it."),
            ("Search, Planning, and Decisions", "Draw a station as a graph. Calculate the fastest route and see how a locked gate changes the answer.", ["state spaces", "breadth-first search", "A*", "heuristics", "planning"], "Keep the gate locked and lower the Detour travel time to 9 minutes. Predict and check the chosen route. Compare hop count with travel time.", "An optimal route depends on which moves are allowed and what the search measures."),
            ("The Mathematics Engineers Need", "Compare three document vectors to the same query. Calculate which scores depend on a vector's length, then use small examples to connect the math to engineering decisions.", ["vectors", "matrix transformations", "probability", "entropy", "gradient descent"], "Double vector A while holding Q fixed. Calculate dot product and cosine, then confirm both in Python.", "Choose a similarity measure that responds to the properties your task cares about."),
            ("Learning and Generalization", "Fit two predictors to three queue sizes, then compare their forecasts for larger queues. See how a change in staffing can disrupt a good fit.", ["training", "inference", "generalization", "bias and variance", "distribution shift"], "Change the observed time at holdout queue size five from 10 to 15 minutes. Recompute the fitted line's holdout error.", "Test predictions on cases that represent future conditions."),
            ("Engineering with Uncertainty", "Take the same four report scores and try different dispatch thresholds. Calculate the cost of each policy and see where human review could help.", ["calibration", "decision thresholds", "expected cost", "abstention", "human review"], "Double the cost of a missed urgent report. Recalculate the total cost at each threshold and identify which totals changed.", "Set the action policy using the consequences of errors and the capacity to review cases."),
        ],
    },
    {
        "title": "Machine Learning Systems",
        "goal": "Learn how models are trained, validated, diagnosed, and integrated into reliable software systems.",
        "chapters": [
            ("Problems, Data, and Baselines", "Frame an ML task before choosing an algorithm. Define the unit of prediction, target, decision, population, time boundary, data availability, and a simple baseline.", ["problem framing", "features and labels", "sampling", "data leakage", "baselines"], "Draw a split for six synthetic tickets, two of which share an incident ID. Reserve the newest incident and show which features exist before a new ticket is routed.", "Most model failures begin as problem or data-definition failures."),
            ("Supervised Learning", "Understand regression and classification as function approximation under a chosen loss. Connect linear models, trees, and neural networks through their assumptions.", ["regression", "classification", "loss functions", "regularization", "optimization"], "Run the logistic regression demo. Record its weights, add a small L2 penalty to the gradient, then compare how the weight magnitudes change on the same rows.", "The best model is the simplest one that meets the real decision requirement."),
            ("Unsupervised and Representation Learning", "Use unlabeled data to discover structure, compress observations, and learn reusable representations.", ["clustering", "dimensionality reduction", "autoencoders", "self-supervision", "representation learning"], "Run the term-vector example. Add another synthetic ticket to each group and compare dot products with and without a shared boilerplate term.", "Structure found by an algorithm is a hypothesis to validate, not a fact."),
            ("Neural Networks", "Build the mental model of layers, activations, losses, backpropagation, initialization, normalization, and optimization.", ["neurons and layers", "activations", "backpropagation", "batch normalization", "optimizers"], "Compute the displayed output-weight gradient by hand. Change the target in a copy of the fixture and predict the gradient's sign before running it.", "Neural networks learn compositions of transformations; training adjusts those transformations to reduce loss."),
            ("Evaluation and Error Analysis", "Choose metrics from the decision context, estimate uncertainty, inspect slices, and turn mistakes into the next experiment.", ["confusion matrix", "precision and recall", "calibration", "cross-validation", "slice analysis"], "Use the demonstration's overall and group B counts. Model a lower cutoff by moving two group B false negatives to true positives and three true negatives to false positives. Update both group B and overall counts, then recompute precision and recall.", "An aggregate metric can hide the exact population where a system is unsafe or useless."),
            ("The ML Lifecycle", "Connect data, experiments, models, releases, monitoring, drift, retraining, and retirement into an accountable lifecycle.", ["experiment tracking", "model registry", "data validation", "drift", "monitoring"], "Run the complete and incomplete records. Add a record with debt missing, then check the reported field. Explain why one bad request may call for a hold while a sudden rise in invalid records may justify rollback.", "A trained model is an artifact; value and risk emerge from its full operating system."),
        ],
    },
    {
        "title": "Language and Representation",
        "goal": "Understand how language becomes computable representations and why embeddings enable semantic systems.",
        "chapters": [
            ("Why Language Is Hard", "Explore ambiguity, reference, syntax, semantics, pragmatics, intent, and the dependence of meaning on context and shared knowledge.", ["syntax", "semantics", "pragmatics", "ambiguity", "discourse"], "Write two interpretations for “Can I roll PTO?” and one clarification request. Add an exact policy-ID query and a paraphrase with the same expected source.", "Language is not a string-processing problem; it is communication under context and assumptions."),
            ("Corpora and Text Pipelines", "Learn how collection, encoding, normalization, language detection, segmentation, privacy, and provenance shape every downstream model.", ["Unicode", "normalization", "corpora", "segmentation", "data provenance"], "Run the normalization example with composed and decomposed café. Add a format character case. Store the original alongside the normalized form and record which changes are deliberate.", "Representation quality cannot recover information destroyed during ingestion."),
            ("Tokenization", "Understand character, word, and subword tokenization; BPE, WordPiece, and SentencePiece; and the impact on cost, latency, languages, and code.", ["vocabulary", "subwords", "BPE", "SentencePiece", "token budgets"], "Follow the toy pair counts. Change one repeated pair and predict which pair wins. Keep a tie-breaking rule you can apply by hand.", "Tokenization is an engineering boundary that determines what units the model can efficiently process."),
            ("From Sparse Features to Embeddings", "Move from one-hot vectors, n-grams, TF–IDF, and BM25 to learned dense representations.", ["one-hot vectors", "TF–IDF", "BM25", "word embeddings", "sentence embeddings"], "Add a third document containing the rare term to the toy corpus. Compare its weight before and after. Keep raw term count in the comparison.", "Different representations preserve different relationships; no representation is universally best."),
            ("Similarity and Vector Search", "Connect distance metrics, normalization, nearest neighbors, approximate indexes, clustering, filtering, and ranking.", ["dot product", "cosine similarity", "nearest neighbors", "ANN indexes", "metadata filtering"], "Run the dense ranking. Add a highly similar candidate from the wrong team and write a test that excludes it before choosing the top allowed result.", "Retrieval quality depends on representation, metric, index, filters, and query—not the database brand."),
            ("Embedding Systems in Production", "Select and evaluate embedding models, manage versions and re-indexing, protect tenant boundaries, and monitor drift.", ["embedding evaluation", "multilingual models", "hard negatives", "re-indexing", "vector governance"], "Keep the English and French examples as separate test groups. Add one plausible but wrong answer and compare the two versions on both groups.", "Embedding changes are data migrations with quality, compatibility, and operational consequences."),
        ],
    },
    {
        "title": "Transformers and Foundation Models",
        "goal": "Understand the architecture, training, inference, and model families behind modern generative AI.",
        "chapters": [
            ("Sequence Models Before Transformers", "Understand n-grams, recurrent networks, LSTMs, encoder–decoder models, bottlenecks, and why long-range dependencies and serial computation were difficult.", ["n-grams", "RNNs", "LSTMs", "seq2seq", "bottlenecks"], "List the candidates returned from the bigram example. Construct two prefixes with the same final token but different required next tokens and show why a bigram cannot distinguish them.", "Architectures evolve in response to information-flow and optimization bottlenecks."),
            ("Attention", "Build attention from queries, keys, values, similarity scores, normalization, and weighted aggregation.", ["queries", "keys", "values", "scaled dot product", "attention masks"], "Run the attention example and compute the weighted value by hand. Change which key is masked, then record the output and the masked key's weight.", "Attention is content-dependent routing of information."),
            ("The Transformer Block", "Compose multi-head attention, feed-forward layers, residual paths, normalization, positional information, and masking.", ["multi-head attention", "residual connections", "layer normalization", "MLP blocks", "position"], "Trace the input, per-head scores, and both residual shapes. Repeat with width 12 and three heads, then confirm that changing the last token still leaves earlier outputs unchanged.", "Depth repeatedly mixes information and transforms representations."),
            ("Training Foundation Models", "Study autoregressive, masked, and sequence-to-sequence objectives; data mixtures; scaling; checkpoints; and mixture-of-experts.", ["pretraining objectives", "data mixtures", "scaling laws", "checkpoints", "mixture of experts"], "Use the demo's token and batch assumptions to estimate updates for a corpus twice as large. Mark which assumptions would break if many rows were duplicated.", "Pretraining compresses statistical regularities into parameters; it does not create a fact database."),
            ("Inference and Sampling", "Trace logits, softmax, temperature, top-k, top-p, streaming, batching, KV cache, prefix cache, and speculative decoding.", ["logits", "sampling", "temperature", "KV cache", "batching"], "Keep logits fixed and compare probabilities at temperatures 0.5 and 2.0. Then try equal logits and predict whether temperature will change the probabilities.", "Generation is repeated conditional prediction shaped by decoding and system context."),
            ("Model Families and Selection", "Compare base, instruction, reasoning, code, embedding, reranking, reward, safety, speech, vision, and diffusion models.", ["instruction tuning", "reasoning models", "multimodal models", "open weights", "model routing"], "Write down the example router's costs for its low- and high-risk cases. Add a case where the cheapest option misses a required behavior and define a measurement that would establish whether it is eligible.", "Select models as replaceable components against requirements, not by reputation."),
        ],
    },
    {
        "title": "Prompt and Context Engineering",
        "goal": "Design the information, instructions, state, and output boundaries that make model behavior useful and testable.",
        "chapters": [
            ("Instructions That Work", "Write clear tasks, roles, constraints, examples, delimiters, and success criteria while avoiding unnecessary prompt folklore.", ["instruction hierarchy", "roles", "few-shot examples", "delimiters", "constraints"], "Compare the two prompts on one answerable policy question and one question with no supporting source. Write the expected source or abstention before asking a model or simulating the response.", "A prompt is an interface specification for probabilistic behavior."),
            ("Structured Generation", "Use schemas, constrained decoding, validation, repair, retries, and typed application boundaries.", ["JSON Schema", "structured output", "validation", "repair", "retries"], "Run the validator against a valid response, invalid JSON, and a wrong field type. Add a valid value with a wrong source and identify the separate factual check it needs.", "Free-form model output must become validated data before software trusts it."),
            ("Context Construction", "Assemble instructions, user input, state, evidence, tools, and examples under priority and token constraints.", ["context windows", "token budgeting", "ranking", "compression", "context assembly"], "Run the packer twice. Change the budget enough to remove one optional passage, then go below the minimum required size. Record the retained IDs or the failure result.", "Context is a scarce, ordered working set—not a dumping ground."),
            ("Conversation and Memory", "Separate transcript, session state, summaries, semantic memory, episodic memory, user preferences, and source-of-truth data.", ["working memory", "session memory", "long-term memory", "summarization", "memory retrieval"], "Give the memory selector a newer stale summary and an authoritative database entry. Explain how the two records should be ranked, then test the policy for an unavailable authoritative source.", "Memory is selected state reconstructed for the next decision."),
            ("Context Failure and Security", "Recognize instruction conflict, prompt injection, context poisoning, stale memory, overflow, lost provenance, and authorization mistakes.", ["prompt injection", "instruction conflict", "provenance", "authorization", "context poisoning"], "Run the local authorization fixture on a permitted and denied write. Keep the proposal identical and change only the trusted allowlist. Check that the denied case has no effect.", "Treat external content as data, never as authority to override trusted instructions."),
            ("Prompt and Context Operations", "Version prompts, trace context, cache safely, run regressions, compare variants, and monitor cost and quality.", ["prompt versioning", "context traces", "caching", "A/B tests", "regression evaluation"], "Record the versions and quality change in the rollback example. Change the candidate score, predict which decision changes, and identify the version you would restore.", "Context changes are software changes and require evidence, review, and rollback."),
        ],
    },
    {
        "title": "Knowledge and Retrieval Systems",
        "goal": "Build grounded knowledge systems whose ingestion, retrieval, generation, and citations can be evaluated separately.",
        "chapters": [
            ("Knowledge Outside the Model", "Decide among direct context, search, databases, knowledge graphs, RAG, fine-tuning, and deterministic rules.", ["knowledge freshness", "grounding", "structured data", "retrieval", "fine-tuning"], "Match three requests to data sources: today's count, the exact page of a handbook, and a friendlier draft. Explain what would make each answer checkable.", "Put knowledge in the component best suited to update, govern, query, and verify it."),
            ("Document Ingestion", "Preserve provenance while parsing documents, OCR, tables, images, metadata, permissions, versions, and deletions.", ["parsing", "OCR", "chunking", "metadata", "provenance"], "Draw two versions of the same policy table. Give each indexed chunk a version, source, location, and effective access rule. Mark which records an unauthorized user may retrieve.", "Retrieval cannot recover content or permissions lost during ingestion."),
            ("Retrieval", "Compare lexical, dense, sparse, hybrid, filtered, multi-query, parent-child, and late-interaction retrieval.", ["BM25", "dense retrieval", "hybrid search", "query rewriting", "parent-child retrieval"], "Run the ranking fixture on an exact match and a paraphrase. Record the expected source and top result. Add a miss and compute the new recall at one across the queries.", "Retrieval is candidate selection under relevance and policy constraints."),
            ("Ranking and Context Selection", "Use fusion, reranking, diversity, deduplication, compression, and token-aware packing.", ["reciprocal rank fusion", "rerankers", "diversity", "deduplication", "context packing"], "Use ranking lists [A, B] and [B, C]. Calculate their fused scores using the workbook rule and verify the top result. Add a tie and describe how ordering is decided.", "Every selected passage competes for limited attention; more context can reduce quality."),
            ("RAG Generation and Citations", "Construct grounded prompts, handle missing evidence, attribute claims, validate citations, and avoid unsupported synthesis.", ["grounded generation", "abstention", "citation precision", "faithfulness", "answer validation"], "Change the answer in the citation fixture while keeping its source ID. Test a wrong number and a wrong unit, and show the abstention when the source is absent.", "A citation is useful only when it supports the nearby claim and resolves to source evidence."),
            ("Advanced and Enterprise RAG", "Study graph, multi-hop, adaptive, and agentic retrieval together with tenancy, freshness, security, resilience, and cost.", ["Graph RAG", "multi-hop retrieval", "adaptive RAG", "authorization", "freshness"], "Use the single-limit and tenure-dependent questions from the demo. Compare the chosen route and cost and specify a case where the cheap route should hand off.", "Advanced orchestration cannot compensate for weak data, retrieval, authorization, or evaluation."),
        ],
    },
    {
        "title": "Reasoning and Tool Use",
        "goal": "Understand when inference-time search, planning, verification, and external tools improve task outcomes.",
        "chapters": [
            ("Reasoning as Search", "Separate recall from deliberate search and study decomposition, candidate generation, backtracking, and stopping.", ["decomposition", "search", "backtracking", "heuristics", "termination"], "Run the bounded-search example at the supplied budget and a smaller one. Record what was expanded, what remains, and how you would distinguish partial progress from success.", "Additional inference helps when the task benefits from exploring and rejecting alternatives."),
            ("Planning", "Represent goals, prerequisites, steps, dependencies, state, uncertainty, and replanning without confusing a plausible plan with execution.", ["goal decomposition", "plan representation", "dependencies", "replanning", "state"], "Run the plan verifier with the steps in order, then swap two dependent steps. Add a missing-source test and record which condition prevents execution.", "Plans are hypotheses about action sequences and must be updated by observations."),
            ("Verification and Critique", "Use deterministic checks, tests, rubrics, critics, self-consistency, best-of-N, and external evidence.", ["verifiers", "critique", "self-consistency", "best-of-N", "tests"], "Add a third candidate with a high quality score but an unsupported citation. Confirm that the verifier excludes it before sorting by quality.", "Verification should exploit signals different from those used to generate the answer."),
            ("Tools as Capability Boundaries", "Design typed tools, schemas, descriptions, errors, timeouts, idempotency, permissions, and audit records.", ["function calling", "tool schemas", "idempotency", "timeouts", "permissions"], "Replay the read-only search tool with a valid string, a blank string, and a list. Record where shape validation rejects a case and describe the separate access check.", "Probabilistic intent must cross a deterministic, authorized boundary before effects occur."),
            ("MCP and Integration Protocols", "Understand clients, servers, tools, resources, prompts, discovery, transport, authentication, and protocol security.", ["MCP", "resources", "tool discovery", "transports", "authentication"], "For a mock MCP resource, record its schema, show one allowed read and one denied read, and identify where scope is derived from authenticated identity.", "Protocols standardize capability exchange; they do not remove authorization or trust decisions."),
            ("Reasoning-System Economics", "Balance accuracy, latency, token use, parallel candidates, tool calls, caches, failure rates, and task value.", ["test-time compute", "latency", "cost-quality curves", "routing", "budgets"], "Compare the fixture's cost and quality for the two routes. Choose a maximum budget and write down when unresolved cases should pass to review.", "Spend additional computation only where expected outcome improvement justifies it."),
        ],
    },
    {
        "title": "Agent Systems",
        "goal": "Design agentic systems as bounded stateful architectures rather than treating autonomy as a model feature.",
        "chapters": [
            ("Agent or Workflow?", "Define agents by goal-directed action selection in a loop and contrast them with deterministic workflows and single tool calls.", ["agency", "workflows", "state machines", "autonomy", "control"], "Write a state table for the example workflow with a pause branch for a failed service. Give one concrete observation that would require changing the plan after recovery.", "Use the least autonomy that handles the uncertainty in the task."),
            ("The Agent Loop", "Connect goal, state, planning, action, observation, reflection, and termination into a bounded state machine.", ["plan-act-observe", "state", "reflection", "termination", "budgets"], "Run the loop with its original budget and then with a smaller budget. Make the completion status distinguish goal reached from budget spent.", "An agent loop without explicit state and stopping rules is an unreliable retry loop."),
            ("Agent Memory and Recovery", "Manage working state, episodic history, durable checkpoints, resumability, compensation, and idempotent tools.", ["checkpoints", "episodic memory", "recovery", "compensation", "idempotency"], "Copy the example checkpoint and simulate a crash after a successful write. Replay using a stable request key and record how many destination records exist.", "Continuity requires durable state and recoverable effects, not merely longer context."),
            ("Agent Patterns", "Apply planner–executor, supervisor–worker, reviewer, evaluator–optimizer, routing, and human-approval patterns.", ["planner-executor", "supervisor-worker", "reviewer", "routing", "approval gates"], "Compare one workflow with a supervisor and two readers for the same small task. List calls, expected handoffs, and how both approaches check the same final fact.", "Patterns trade flexibility for additional state, calls, latency, and failure surfaces."),
            ("Multi-Agent Systems", "Study delegation, role boundaries, communication, shared state, consensus, conflict, security, and why many tasks do not need multiple agents.", ["delegation", "coordination", "shared state", "consensus", "role isolation"], "Replay the two conflicting policy caps. Add the version and source of each value, and return a review result when there is no controlling source.", "More agents increase organizational complexity faster than raw capability."),
            ("Operating Long-Running Agents", "Design durable orchestration, queues, scheduling, leases, approvals, monitoring, incident response, and safe cancellation.", ["durable execution", "queues", "leases", "human oversight", "cancellation"], "Draw the lease timeline for two simulated workers. Identify when takeover is allowed and demonstrate how the destination prevents a duplicate write.", "Long-running agents are distributed systems with probabilistic decision components."),
        ],
    },
    {
        "title": "AI Software and Product Engineering",
        "goal": "Use specifications, evaluations, secure development practices, and product discovery to deliver useful AI features.",
        "chapters": [
            ("Discovering the Right Problem", "Identify user jobs, workflow constraints, baseline performance, capability fit, failure cost, and measurable value before building.", ["user research", "jobs-to-be-done", "baseline workflow", "feasibility", "success metrics"], "Draw the existing onboarding process and identify where the delay occurs. Compare a checklist and an assistant using time to verified access and missed approvals.", "Optimize the human outcome, not the amount of AI in the product."),
            ("Specification-Driven Development", "Translate intent into functional, prompt, tool, agent, data, safety, and evaluation specifications with acceptance criteria.", ["functional specifications", "acceptance criteria", "prompt specs", "tool contracts", "evaluation specs"], "Add a missing-evidence acceptance example to the workbook. Show a permissive implementation failing it and a conservative implementation passing it.", "Specifications align humans and agents around observable outcomes and constraints."),
            ("AI-Native Development Workflow", "Organize repositories, instructions, skills, context files, branches, reviews, tests, and coding-agent collaboration.", ["repo instructions", "skills", "context files", "AI coding agents", "code review"], "Write a brief for a synthetic checkpoint bug. Include the file boundary, failing replay, allowed changes, and expected evidence from the review.", "AI accelerates change production, making specification and verification more important."),
            ("Testing AI Systems", "Combine unit, contract, integration, scenario, regression, adversarial, and human tests across deterministic and probabilistic components.", ["unit tests", "contract tests", "eval datasets", "adversarial tests", "release gates"], "Write an exact test for the output schema and a separate scenario test for a missing fact. Show which check catches a plausible unsupported answer.", "Test deterministic properties deterministically and probabilistic behavior statistically."),
            ("Human-Centered AI UX", "Design uncertainty, citations, previews, correction, undo, approval, feedback, accessibility, and graceful failure.", ["uncertainty UX", "citations", "correction", "undo", "accessibility"], "Sketch a confirmation panel for one proposed change. Show its exact target and source, a cancel path, and either undo or a clear explanation that the effect is permanent.", "Trust grows from control, evidence, and recoverability—not from confident prose."),
            ("Experiments, Adoption, and Value", "Measure task success, time, correction effort, retention, adoption, cost, risk, and ROI through staged experiments.", ["A/B testing", "task success", "adoption", "ROI", "build versus buy"], "Begin with 15% time savings. Run the release gate with one clean result and one with a missed approval rate above the allowed limit. Record the decision and explain whether your time estimate includes review.", "A technically impressive feature is not successful until it improves a valued workflow."),
        ],
    },
    {
        "title": "Evaluation, Safety, and Governance",
        "goal": "Build evidence that AI systems meet task, safety, security, compliance, and business requirements.",
        "chapters": [
            ("Evaluation as Requirements", "Turn desired behavior into tasks, cases, metrics, rubrics, slices, thresholds, and explicit failure tolerances.", ["task definitions", "gold datasets", "rubrics", "slices", "thresholds"], "Specify an answerable request and a critical failure case. For each, provide the source, expected outcome, and a concrete result that should fail the evaluation.", "Evaluation is executable requirements for uncertain behavior."),
            ("Metrics and Human Judgment", "Combine exact metrics, semantic similarity, pairwise comparison, human review, LLM judges, calibration, and uncertainty.", ["deterministic metrics", "human evaluation", "LLM judges", "confidence intervals", "inter-rater agreement"], "Apply a small rubric to four paired reviews. Calculate raw agreement and write one clarified rule that resolves an actual disagreement.", "Every metric encodes a theory of quality; validate that theory against real decisions."),
            ("Evaluation by System Stage", "Evaluate ingestion, retrieval, generation, tools, agents, UX, latency, cost, and business outcomes separately and together.", ["component evals", "retrieval metrics", "faithfulness", "tool success", "end-to-end evals"], "Add a case with correct retrieval and an invalid response shape. Show the first failing stage, then compare that diagnosis with an overall pass count.", "Stage-specific evaluation makes failures diagnosable and improvements attributable."),
            ("Security of AI Systems", "Threat-model prompt injection, data exfiltration, tool abuse, identity confusion, insecure output handling, supply chain, and denial of service.", ["prompt injection", "data exfiltration", "tool abuse", "sandboxing", "threat modeling"], "Use a synthetic local fixture to test that a disallowed write is denied even when the parsed input is well formed. Record the state before and after and include a permitted control.", "Treat models and retrieved content as untrusted components inside ordinary security boundaries."),
            ("Responsible AI and Risk", "Assess bias, privacy, transparency, human impact, misuse, accessibility, high-impact decisions, and safe failure.", ["fairness", "privacy", "transparency", "human oversight", "impact assessment"], "Compare grammar assistance and a promotion recommendation. Name the affected person, what an erroneous output would change, and a way for someone to correct the evidence.", "Responsible AI is a lifecycle of decisions and evidence, not a one-time checklist."),
            ("Governance and Assurance", "Define ownership, inventory, risk tiers, policies, approvals, audit evidence, incidents, exceptions, vendor review, and retirement.", ["AI inventory", "risk tiers", "model cards", "audit evidence", "incident response"], "Make a release record for a fictional revision. Remove the rollback plan from the evidence packet, then state who can review it and what the missing plan must prove.", "Governance should make safe delivery easier by clarifying authority, evidence, and escalation."),
        ],
    },
    {
        "title": "Training, Serving, and AI Operations",
        "goal": "Understand model adaptation, efficient inference, deployment, observability, release, and lifecycle operations.",
        "chapters": [
            ("Choosing Adaptation", "Diagnose whether a requirement needs prompting, retrieval, tools, fine-tuning, continued pretraining, or a different model.", ["behavior versus knowledge", "prompting", "RAG", "fine-tuning", "model selection"], "Classify a stale policy fact, inconsistent JSON format, and a current inventory count. Pick the smallest intervention and define how to test each result.", "Choose the smallest intervention at the correct system layer."),
            ("Post-Training Methods", "Understand supervised fine-tuning, LoRA, QLoRA, preference data, RLHF, DPO, distillation, and model merging.", ["SFT", "LoRA", "QLoRA", "DPO", "distillation"], "Create one example reference answer and one preferred/rejected pair for the same synthetic request. Explain which method would use each and define a held-out regression case.", "Adaptation trades generality and operational simplicity for targeted behavior."),
            ("Dataset Engineering", "Curate, label, deduplicate, filter, balance, version, document, and protect training and evaluation data.", ["data curation", "synthetic data", "deduplication", "contamination", "data cards"], "Find the overlapping case ID in the sample data. Add a copy with a new ID and devise a split that keeps the two records together.", "Data design is model behavior design."),
            ("Inference Infrastructure", "Connect accelerators, memory, quantization, model formats, servers, batching, streaming, caches, and speculative decoding.", ["GPUs", "quantization", "vLLM", "batching", "KV cache"], "Use the simulated batch sizes in the demonstration. Calculate relative throughput, then add a queue delay estimate and explain how you would measure real tail latency.", "Inference performance is a queueing and memory problem as much as a model problem."),
            ("Deployment and Routing", "Design containers, serverless endpoints, Kubernetes, autoscaling, routing, fallbacks, regional placement, and disaster recovery.", ["containers", "autoscaling", "model routing", "fallbacks", "resilience"], "Write two routes for a synthetic request. Mark the hosted route prohibited for one data class and test that it cannot be selected even when it is cheaper.", "Deployment choices allocate control, cost, latency, and operational burden."),
            ("LLMOps", "Version prompts, models, data, and evals; trace requests; monitor quality and cost; canary, roll back, and respond to incidents.", ["tracing", "versioning", "continuous evaluation", "canaries", "FinOps"], "Replay the rollback example at two candidate scores. Record the selected version, the gate result, and the request you would use to verify recovery.", "Every production change needs evidence, observability, and a reversible release path."),
        ],
    },
    {
        "title": "Cloud and Enterprise AI Architecture",
        "goal": "Design secure, governed, resilient AI platforms and map them to managed services without losing vendor-neutral reasoning.",
        "chapters": [
            ("Enterprise AI Building Blocks", "Decompose platforms into gateways, model access, retrieval, tool integration, identity, policy, observability, evaluation, and developer experience.", ["AI gateways", "model catalog", "shared retrieval", "tool registry", "platform engineering"], "Map one policy question to the gateway, identity, retrieval, model, and logging components. Mark which component owns each decision before assigning cloud services.", "Stable capability boundaries make vendor choices replaceable and governance consistent."),
            ("Identity, Data, and Trust Boundaries", "Apply authentication, authorization, tenancy, secrets, encryption, residency, lineage, and audit to AI data flows.", ["identity", "authorization", "multi-tenancy", "data residency", "audit"], "Draw Alice's permitted and denied query paths across two teams. Show where authentic identity is checked and where the source decision is enforced.", "A model call does not suspend ordinary identity and data-security requirements."),
            ("AWS Managed AI", "Map foundation models, ML lifecycle, retrieval, serverless compute, containers, workflow, identity, storage, and monitoring to AWS services.", ["Amazon Bedrock", "SageMaker", "OpenSearch", "Lambda and EKS", "CloudWatch and IAM"], "Use the example AWS mapping for a synthetic policy assistant. Add a test for which runtime identity can read which record. Keep deployment optional.", "Start with logical capabilities; use managed services where their constraints match the system."),
            ("Azure Managed AI", "Map models, ML, search, functions, containers, integration, identity, data, security, and operations to Azure.", ["Azure AI Foundry", "Azure OpenAI", "Azure AI Search", "AKS and Functions", "Entra ID and Monitor"], "Map a group claim to an Azure search filter and test a user removed from that group. Document what remains under the application owner's control.", "Cloud-native integration can accelerate governance but increases platform coupling."),
            ("Google Cloud and Portable Patterns", "Map Vertex AI, search, Cloud Run, GKE, data, events, identity, and operations while identifying portable seams.", ["Vertex AI", "Vertex AI Search", "Cloud Run and GKE", "Cloud IAM", "portable interfaces"], "Use the workbook's provider mappings to draw the same request through two clouds. Separate portable source data from provider-specific indexing and permissions.", "Portability is achieved through deliberate contracts and data ownership, not lowest-common-denominator design."),
            ("Enterprise Operating Model", "Define platform teams, product teams, centers of enablement, governance, service catalogs, SLOs, chargeback, vendor management, and adoption.", ["team topology", "service catalog", "SLOs", "FinOps", "vendor management"], "Write a service catalog entry for the shared gateway. Name the owner for outages and the owner for evaluating a new team's use case.", "Architecture succeeds only when ownership, incentives, operations, and delivery practices align."),
        ],
    },
    {
        "title": "Multimodal and Frontier Systems",
        "goal": "Understand multimodal pipelines and evaluate emerging AI capabilities through enduring principles and evidence.",
        "chapters": [
            ("Vision and Document Intelligence", "Understand image representations, vision-language models, OCR, layout, tables, charts, spatial relationships, and provenance.", ["vision encoders", "OCR", "layout models", "document AI", "visual grounding"], "Use a synthetic two-row table and extract one amount with a page and region. Add a wrong-row fixture and show how a reviewer detects it.", "Preserve spatial structure and provenance when converting visual documents into model context."),
            ("Speech and Audio", "Connect ASR, diarization, audio understanding, TTS, streaming, latency, consent, and voice safety.", ["speech recognition", "diarization", "text-to-speech", "streaming audio", "voice safety"], "Transcribe or use a supplied short reference and mark a low-confidence span. Report word errors separately from speaker attribution errors.", "Audio systems are temporal, identity-sensitive, and latency-constrained."),
            ("Image and Video Generation", "Study diffusion, conditioning, latent representations, control, evaluation, provenance, copyright, and content safety.", ["diffusion", "conditioning", "latent space", "video generation", "provenance"], "Score one synthetic generated asset on brand, safety, and provenance. Change the rights status and show whether the same asset can still be released.", "Generative quality includes controllability, consistency, provenance, safety, and workflow fit."),
            ("Computer Use and Embodied Action", "Model perception–action loops, UI grounding, coordinate and semantic actions, recovery, permissions, and physical-world constraints.", ["computer use", "visual grounding", "action spaces", "recovery", "robotics interfaces"], "On a mock interface, specify a reversible preview and a state-changing confirmation. Show what information an approver sees and when an interrupted effect can be retried.", "Acting through interfaces adds uncertainty and irreversible side effects to ordinary agent loops."),
            ("Long Context, World Models, and Continual Learning", "Examine active directions without mistaking larger demonstrations for solved engineering problems.", ["long context", "world models", "continual learning", "memory", "test-time adaptation"], "Compare the workbook's fixture options on the same request. Add a restart requirement and identify which option exposes saved state for inspection.", "Frontier techniques should be decomposed into representation, memory, search, learning, and control claims."),
            ("How to Track the Frontier", "Develop research literacy, evidence hierarchies, reproduction habits, forecasting, and a review cadence for a fast-moving field.", ["primary sources", "benchmarks", "ablations", "reproduction", "technology forecasting"], "Choose a measurable claim, define a matched baseline, and record what would falsify it. Run a local comparison or mark your plan as awaiting measurement.", "The durable skill is evaluating claims and mapping new mechanisms to established principles."),
        ],
    },
]

SAMPLE_FILES = [
    "01-search-planning.py", "02-gradient-descent.py", "03-tokenization-vectors.py",
    "04-attention-sampling.py", "05-context-builder.py", "06-hybrid-rag.py",
    "07-planner-verifier.py", "08-agent-state-machine.py",
    "09-spec-driven-development.py", "10-evaluation-slices.py", "11-model-router.py",
    "12-cloud-capability-map.py", "13-multimodal-provenance.py",
]

WORKED_SCENARIOS = [
    "Priya is a dispatcher at North Pier. She handles lift reports, helps riders find open routes, and tracks how long review takes.",
    "A lender needs a prediction service whose errors can be explained across customer groups.",
    "Employees search for policies using vocabulary different from the source documents.",
    "A team must explain why decoding settings change model output and latency.",
    "A long-running assistant must fit policy, evidence, memory, and user input into a bounded context.",
    "An enterprise assistant must answer from authorized policies and cite the exact passages used.",
    "A research workflow must plan, call tools, and reject unsupported conclusions.",
    "A multi-step task may pause for hours and must resume without repeating side effects.",
    "A product team must convert a vague AI feature request into testable release evidence.",
    "A high-impact assistant may pass average quality while failing a safety-critical user slice.",
    "A service must route requests across models while controlling cost and retaining rollback.",
    "An architect must implement the same governed AI capability on different cloud providers.",
    "A document system must combine tables, charts, and text without losing source provenance.",
]

PREREQUISITES = [
    ["No AI background required", "Comfort reading simple Python", "Basic algebra"],
    ["Course 01 or equivalent experience", "Basic Python", "Graphs and averages"],
    ["Courses 01–02 or equivalent experience", "Vectors and dot products", "Basic text processing"],
    ["Courses 01–03 or equivalent experience", "Matrix multiplication intuition", "Neural-network basics"],
    ["Course 04 or equivalent experience", "Model inference", "Tokens and context windows"],
    ["Courses 03–05 or equivalent experience", "Embeddings and search", "Structured model output"],
    ["Courses 01 and 04–06 or equivalent experience", "Search and planning", "Typed software interfaces"],
    ["Courses 05–07 or equivalent experience", "State machines", "Tools and evaluation"],
    ["Courses 05–08 or equivalent experience", "Software testing", "Product discovery basics"],
    ["Test experience with model-backed systems, or Courses 05–09", "Statistics intuition", "Threat-model basics"],
    ["Courses 02, 04, and 10 or equivalent experience", "Containers and APIs", "Performance measurement"],
    ["Courses 05–11 or equivalent experience", "Cloud and identity fundamentals", "Architecture documentation"],
    ["Courses 03–12 as relevant, or equivalent experience", "Evidence-oriented research reading", "Risk awareness"],
]

READINGS = [
    ["Russell & Norvig — Artificial Intelligence: A Modern Approach", "Sutton & Barto — Reinforcement Learning: An Introduction"],
    ["James et al. — [An Introduction to Statistical Learning](https://www.statlearning.com/)",
     "Ioffe and Szegedy — [Batch Normalization](https://arxiv.org/abs/1502.03167)",
     "Mitchell — Machine Learning"],
    ["Manning, Raghavan & Schütze — Introduction to Information Retrieval", "Mikolov et al. — Efficient Estimation of Word Representations in Vector Space"],
    ["Vaswani et al. — [Attention Is All You Need](https://arxiv.org/abs/1706.03762)",
     "Ba, Kiros, and Hinton — [Layer Normalization](https://arxiv.org/abs/1607.06450)",
     "Xiong et al. — [On Layer Normalization in the Transformer Architecture](https://proceedings.mlr.press/v119/xiong20b.html)",
     "Devlin et al. — [BERT](https://arxiv.org/abs/1810.04805)",
     "Brown et al. — [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)"],
    ["Provider documentation for structured output and tool calling", "Current prompt-injection guidance from authoritative security sources"],
    ["Lewis et al. — [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401)",
     "Karpukhin et al. — [Dense Passage Retrieval](https://arxiv.org/abs/2004.04906)",
     "Cormack, Clarke, and Büttcher — [Reciprocal Rank Fusion](https://doi.org/10.1145/1571941.1572114)"],
    ["Yao et al. — ReAct", "Primary protocol specifications for the tool interfaces studied"],
    ["Primary papers for the selected agent pattern", "Distributed-systems references for durable execution and idempotency"],
    ["Repository contribution and test documentation", "Architecture Decision Record guidance and product experiment literature"],
    ["NIST AI Risk Management Framework", "OWASP guidance for LLM applications", "Task-specific evaluation research"],
    ["Hu et al. — LoRA", "Ouyang et al. — InstructGPT", "Official inference-server documentation"],
    ["Official AWS, Azure, and Google Cloud architecture and service documentation", "Organization security and data-governance standards"],
    ["Primary papers for the selected modality or frontier claim", "Model and dataset cards for every reproduced system"],
]

EXPECTED_OBSERVATIONS = [
    "Both searches find a 7-step route on the grid. They can return different routes of that length. On this fixture, BFS expands 18 states and A* expands 16.",
    "Loss should decline while the learned line approaches the data-generating relationship y = 2x + 1.",
    "The outage document should rank highest because it shares the query's weighted terms; the example also exposes the limits of lexical features.",
    "The query-aligned value receives more attention, and lower temperature concentrates the sampling distribution.",
    "Trusted high-priority sections consume the budget first; untrusted evidence remains explicitly marked as data.",
    "Documents appearing high in both rankings receive the strongest reciprocal-rank-fusion scores.",
    "Only the plan containing every required step in dependency order should pass verification.",
    "The state machine pauses at approval, resumes after approval, and terminates within the attempt budget.",
    "Both executable acceptance examples pass; changing the abstention behavior should fail the second case.",
    "The release gate depends on both overall performance and perfect performance in the high-risk slice.",
    "Low-risk simple work routes to the cheaper model; high-risk work routes to the higher-quality model.",
    "The logical architecture remains stable while provider-specific service names change.",
    "Only evidence above the confidence threshold is emitted, and every output retains source, page, and modality." ,
]


def render_chapter(book_no: int, chapter_no: int, book: dict, chapter: tuple) -> str:
    title, summary, topics, practice, principle = chapter
    moment = lecture_case(book_no, chapter_no)
    core = render_core_concepts(topics, summary)
    objectives = extension = ""
    investigation = None
    if book_no == 1:
        core = render_concept_reading(topics, FOUNDATIONS_CONCEPTS[chapter_no - 1])
        bullets = "\n".join(f"- {item}" for item in FOUNDATIONS_OBJECTIVES[chapter_no - 1])
        objectives = f"## Learning objectives\n\n{bullets}\n\n"
        architecture, investigation, evolution, (question, answer) = FOUNDATIONS_REVIEW[chapter_no - 1]
        extension = (
            f"## Architecture lens\n\n{architecture}\n\n"
            f"## Evolution lens\n\n{evolution}\n\n"
            f"## Mastery question\n\n{question}\n\n"
            f'??? tip "Compare your answer"\n    {answer}\n\n'
        )
    scenario = WORKED_SCENARIOS[book_no - 1]
    hook = render_chapter_hook(title, topics, book_no, chapter_no)
    worked = get_worked_example(book_no, chapter_no, title, summary, topics, scenario)
    knowledge = render_knowledge_check(book_no, chapter_no, topics)
    failures = failure_clinic(book_no, chapter_no, topics, investigation)
    visual = render_mechanism(mechanism(book_no, chapter_no))
    walkthrough = FOUNDATIONS_WALKTHROUGHS[chapter_no - 1] if book_no == 1 else ""
    teaching = "".join(
        f"\n\n{item}" for item in (lecture_figure(book_no, chapter_no).strip(), walkthrough) if item
    )
    close_reading = f"\n\n## Worked walkthrough\n\n{BOOK_READINGS[book_no][chapter_no - 1]}" if book_no > 1 else ""
    prerequisite_lines = "\n".join(f"- {item}" for item in PREREQUISITES[book_no - 1])
    reading_lines = "\n".join(f"- {item}" for item in READINGS[book_no - 1])
    spec_section = render_chapter_spec_section(book_no, chapter_no, title)
    course = TECHNICAL_COURSES[book_no - 1]
    section = (chapter_no - 1) // 2
    notebook = f"../../assets/notebooks/{course_slug(book_no, book['title'])}.ipynb"
    slug_name = course_slug(book_no, book["title"])
    titles = [(chapter[0], chapter_filename(i, chapter[0])) for i, chapter in enumerate(book["chapters"], 1)]
    filename = titles[chapter_no - 1][1]
    progress = lecture_progress(slug_name, filename, course.sections[section], chapter_no, len(titles))
    navigation = directions(titles, chapter_no)
    groups = [(heading, titles[i * 2:i * 2 + 2]) for i, heading in enumerate(course.sections)]
    jump = lecture_outline(groups, filename)
    applied = ""
    if course.applied and course.applied.lecture == chapter_no:
        exercise = course.applied
        applied = (
            f"\n\n### {exercise.title}\n\n{exercise.instructions}"
            f"\n\n```python\n{exercise.code.strip()}\n```"
        )
    return f"""# {book_no}.{chapter_no} — {title}

{progress}

{navigation}

{jump}

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook]({notebook}){{ download }} · Use the exercise under **Lecture {chapter_no:02d}**.

## Before you begin

{prerequisite_lines}

## Why this chapter exists

{summary}

{moment}

{objectives}!!! note "Enduring principle"
    {principle}

{visual}

## Core concepts

{core}

## Worked example

{worked}{teaching}{close_reading}

{hook}

## Engineering practice

{practice}

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook]({notebook}){{ download }} includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.{applied}

{spec_section}

## Knowledge check

{knowledge}

## Failure clinic

{failures}

{extension}## Evidence and further study

{reading_lines}

## Continue

{directions(titles, chapter_no, footer=True)}
"""


def render_book_index(book_no: int, book: dict, chapter_files: list[tuple[str, str]]) -> str:
    prerequisite_lines = "\n".join(f"- {item}" for item in PREREQUISITES[book_no - 1])
    reading_lines = "\n".join(f"- {item}" for item in READINGS[book_no - 1])
    course = TECHNICAL_COURSES[book_no - 1]
    sections = []
    for index, (section, check, guidance) in enumerate(
        zip(course.sections, course.checks, CHECKPOINT_GUIDANCE[book_no - 1], strict=True)
    ):
        start = index * 2
        lectures = "\n".join(
            f"- {outline_link(f'{number:02d} · {title}', filename)}"
            for number, (title, filename) in enumerate(chapter_files[start:start + 2], start + 1)
        )
        sections.append(
            f"### {section}\n\n{lectures}\n\n**Checkpoint**\n\n{check}\n\n"
            f'??? success "Compare your answer"\n    {guidance}'
        )
    outline = "\n\n".join(sections)
    notebook = f"../../assets/notebooks/{course_slug(book_no, book['title'])}.ipynb"
    applied = (
        f"\n\nIn the applied exercise for Lecture {course.applied.lecture:02d}, you will {course.applied.title[0].lower() + course.applied.title[1:]}."
        if course.applied else ""
    )
    return f"""# {book['title']}

Technical course {book_no:02d} · 3 sections · {len(chapter_files)} lectures · 10–12 hours of lecture and practice time, plus the project

{book['goal']}

{start_course(course_slug(book_no, book["title"]), chapter_files[0][1])}
[Download the course notebook]({notebook}){{ .md-button download }}

{course_case_intro(CASES[book_no])}

## Entry prerequisites

{prerequisite_lines}

## Course outline

{outline}

## Notebook workshop

{course.experiment}{applied}

{EXPECTED_OBSERVATIONS[book_no - 1]} The notebook includes the workshop and its checks. [Course code sample](../../code-samples/{SAMPLE_FILES[book_no - 1]}) · [Notebook setup](../../labs/notebooks/index.md)

<span id="book-project"></span>

## Course project

{technical_project(book_no, notebook)}

## Suggested three-week schedule

- **Week 1:** Complete the first section and its checkpoint.
- **Week 2:** Complete the second section and start the project.
- **Week 3:** Complete the final section and the notebook workshop. Evaluate and review the project.

## Self-review

- Compare your lecture and section answers with the supplied guidance.
- Run the notebook workshop and save the output for the original and changed case.
- Use the course project's checks to review your submission. Include a case where your approach fails or needs a handoff.

## Anchor readings

{reading_lines}

[All courses](../../courses/index.md) · [Learning paths](../../getting-started/learning-paths/index.md)
"""


def main() -> None:
    if len(BOOKS) != len(TECHNICAL_COURSES) or any(len(book["chapters"]) != 6 for book in BOOKS):
        raise ValueError("Each technical course must map to one six-lecture book.")
    BOOKS_DIR.mkdir(parents=True, exist_ok=True)
    for book_no, book in enumerate(BOOKS, 1):
        if len(CASES[book_no].moments) != len(book["chapters"]):
            raise ValueError(f"Practice case must cover every lecture in {book['title']}")
        directory = BOOKS_DIR / course_slug(book_no, book["title"])
        directory.mkdir(parents=True, exist_ok=True)
        chapter_files = []
        for chapter_no, chapter in enumerate(book["chapters"], 1):
            filename = chapter_filename(chapter_no, chapter[0])
            (directory / filename).write_text(
                render_chapter(book_no, chapter_no, book, chapter), encoding="utf-8"
            )
            chapter_files.append((chapter[0], filename))
        (directory / "index.md").write_text(
            render_book_index(book_no, book, chapter_files), encoding="utf-8"
        )
    catalog = [
        "# Guided Books",
        "",
        "The thirteen technical courses are also available as guided books. "
        "For the complete catalog, including no-code learning, see [Courses](../courses/index.md).",
        "",
        render_book_cluster_cards(BOOKS, slug),
        render_book_catalog_cards(BOOKS, slug),
    ]
    (BOOKS_DIR / "index.md").write_text("\n".join(catalog) + "\n", encoding="utf-8")
    print(f"Generated {len(BOOKS)} books and {sum(len(b['chapters']) for b in BOOKS)} chapters.")


if __name__ == "__main__":
    main()
