"""Lecture-specific mechanism maps, in curriculum order."""

from html import escape


BOOK_MAPS = (
    (
        "Incident report | Represent symptoms | Decide severity | Route to an owner",
        "Incident wording | Rule match or learned features | Compare routes on ambiguous cases",
        "Entrance | Remove the locked gate | Expand by lowest known cost | Return the fastest allowed route",
        "Two vectors | Normalize dot product | Compare similarity | Convert scores to weights",
        "Labeled examples | Fit on training rows | Freeze the model | Score a held-out group",
        "Estimated risk | Compare action and error costs | Act, wait, or request review",
    ),
    (
        "Workflow outcome | Define the target and split | Score a simple baseline",
        "Features and labels | Predict probabilities | Update weights | Score held-out predictions",
        "Unlabeled examples | Build representations | Group nearby samples | Inspect group stability",
        "Input batch | Forward activations | Compute loss | Update weights with gradients",
        "Predictions and labels | Count errors by slice | Inspect examples | Choose a fix",
        "Versioned data and model | Validate and deploy | Observe drift | Roll back or retrain",
    ),
    (
        "Ambiguous phrase | Use the surrounding context | Compare plausible interpretations",
        "Raw document | Normalize and deduplicate | Split by source | Record lineage",
        "Text | Apply vocabulary rules | Produce token IDs | Count against the budget",
        "Documents | Compare term weights and learned vectors | Rank matches",
        "Query vector | Compare against indexed vectors | Retrieve top k | Measure recall",
        "Versioned embedding model | Encode documents and queries consistently | Switch indexes after validation",
    ),
    (
        "Input sequence | Update state one step at a time | Use retained context for prediction",
        "Query and keys | Scale dot products | Apply mask and softmax | Weight the values",
        "Incoming residual stream | Normalize, compute attention, and add update | Normalize, compute feed-forward update, and add again",
        "Training corpus | Build prediction targets | Update model | Check clean held-out data",
        "Token logits | Apply decoding settings | Select next token | Stop or extend the sequence",
        "Task workload | Compare model families on paired cases | Choose within quality and cost limits",
    ),
    (
        "Task brief | Define required behavior and examples | Check outputs against the brief",
        "Model output | Parse the structure | Validate fields and rules | Accept or fall back",
        "System instructions and evidence | Allocate context by priority | Include complete supported passages",
        "Current turn and stored history | Select relevant memory | Update within retention policy",
        "Trusted instructions and untrusted content | Preserve provenance | Validate output and allowed action",
        "Prompt revision | Replay fixed cases | Compare metrics | Promote or restore",
    ),
    (
        "Question | Look up external evidence | Answer with a source or abstain",
        "Source revision | Parse and chunk | Attach provenance and scope | Publish the index",
        "Scoped candidates and query | Apply relevance ranking | Measure recall at k",
        "Several candidate lists | Fuse and rerank | Pack the strongest complete passages",
        "Claim and retrieved passages | Check source ID and support | Answer or abstain",
        "Trusted identity and current policy | Enforce scope at query time | Trace access and retrieval",
    ),
    (
        "Initial state and goal | Search an allowed space | Return a path or stop at budget",
        "Goal and dependencies | Order executable steps | Review preconditions before acting",
        "Proposed answer or plan | Verify constraints independently | Accept, revise, or abstain",
        "Proposed tool call | Check capability and arguments | Execute only the scoped action",
        "Client and MCP server | Discover schema | Validate invocation | Inspect structured result",
        "Task and budget | Choose reasoning effort | Compare marginal quality and spend",
    ),
    (
        "Bounded request | Compare fixed steps and replanning | Choose the simplest adequate control",
        "State and goal | Select an allowed action | Observe result | Continue or stop",
        "Interrupted step | Load checkpoint | Check completed effects | Resume safely",
        "Complex work | Choose planner, executor, or reviewer roles | Validate handoffs",
        "Shared objective | Delegate scoped tasks | Reconcile evidence | Commit through one owner",
        "Long-running task | Persist progress | Enforce limits and retries | Escalate the exception",
    ),
    (
        "User workflow and friction | Define measurable improvement | Test a scoped pilot",
        "Expected behavior and boundary cases | Write acceptance tests | Compare candidate changes",
        "Repository and change brief | Propose a bounded patch | Run checks and review the diff",
        "Versioned cases | Test stages and user outcomes | Gate on critical failures",
        "Uncertain output | Show evidence and a next action | Capture correction or handoff",
        "Eligible cohort | Observe verified use and effort | Decide whether to expand",
    ),
    (
        "Requirement | Define expected output and failure slices | Freeze acceptance cases",
        "Response and rubric | Collect scores and reviewer labels | Measure agreement",
        "Retrieval, generation and validation | Score each stage | Locate the first failure",
        "Untrusted request or evidence | Enforce trusted boundaries | Record denied or minimized output",
        "Affected groups and outcomes | Compare risks by slice | Assign mitigation ownership",
        "Versioned changes and controls | Collect auditable evidence | Approve or hold",
    ),
    (
        "Current task-quality gap | Compare prompting, retrieval and tuning | Choose the measurable change",
        "Base model and behavior data | Optimize an adaptation objective | Check held-out regressions",
        "Raw records | Validate lineage and split by group | Publish versioned dataset",
        "Incoming requests | Separate prefill and decode | Measure cache, queueing and throughput",
        "Request and service limits | Route to an eligible backend | Validate response or fall back",
        "Model and prompt versions | Monitor traces and slices | Roll back on a failed gate",
    ),
    (
        "Business workflow | Identify capability boundaries | Assign model, data and operations owners",
        "Caller identity | Verify policy | Fetch only authorized evidence | Record access decision",
        "AWS workload | Scope a workload IAM role | Connect Bedrock and approved evidence | Verify telemetry and recovery",
        "Azure workload | Scope a managed identity | Connect the model endpoint and Search | Verify telemetry and recovery",
        "Google Cloud workload | Scope a service account | Connect Vertex AI and approved evidence | Preserve the application contract",
        "Team proposal | Review data and authority | Operate a measured pilot",
    ),
    (
        "Document image | Extract fields and locations | Validate schema and field evidence",
        "Audio segment | Transcribe and align | Inspect quality by speaker or condition",
        "Media brief | Generate a candidate | Review constraints, rights and provenance",
        "Observed state | Propose an interface action | Validate against allowed scope | Verify outcome",
        "History or environment state | Estimate a next state | Test recall, prediction or retention",
        "Technology claim | Identify measurement conditions | Reproduce a useful slice before adoption",
    ),
)

COURSE_MAPS = {
    "visual-workflow-automation": (
        "Synthetic event | Validate the contract | Choose reject, review, draft, or duplicate",
        "Manual trigger | Run the ordered fixtures | Inspect n8n node outputs",
        "Shared fixture | Map fields and filters | Compare dispositions across tools",
        "Repeated or failed run | Check durable state | Confirm one effect or hand off",
    ),
    "coding-agent-delivery": (
        "Reported behavior | Freeze acceptance cases | Write a bounded change brief",
        "Repository rules and skill | Validate the fixture locally | Report exact results",
        "Candidate revision | Review malformed and replay cases independently | Integrate one change",
        "Candidate and frozen results | Verify each disposition | Hold or approve that revision",
    ),
    "ai-literacy": (
        "Confirmed event | Identify rule, prediction or generation | Verify what would be published",
        "Fluent claim | Find the authoritative record | Keep only supported statements",
        "Candidate tasks | Compare consequence and reversibility | Select a reviewed pilot",
        "Sensitive request | Keep only authorized task data | Ask a person if unsure",
    ),
    "using-ai-at-work": (
        "Informal request | Specify audience, sources and acceptance | Check the draft",
        "Draft and notes | Check each material claim | Correct omissions and unsupported details",
        "Conflicting dates | Send both sources to the owner | Wait for a decision",
        "Comparable tasks | Count drafting, checking and repair | Compare total effort and quality",
    ),
    "ai-product-decisions": (
        "Broad proposal | Name the user and bottleneck | Define one measurable improvement",
        "User need | Try rules or search | Add generation only if the test requires it",
        "Pilot results | Separate benefits and critical failures | Apply both gates",
        "Pilot evidence and ownership | Review risks | Ship, revise or stop",
    ),
    "managing-ai-delivery": (
        "Combined results | Break down by workload | Find the group causing failures",
        "Data, model and process changes | Name a decision owner per boundary | Escalate exceptions",
        "Reviewed candidate | Launch to one cohort | Pause or restore the stable route",
        "Incident evidence | Establish the failure and repair | Replay the recovery test",
    ),
    "evaluating-ai-in-practice": (
        "Real workload | Pick routine, uncertain and unsupported cases | Write expected outcomes",
        "Output and sources | Score each claim or omission | Record the evidence",
        "Two workflows | Count elapsed work and corrections | Compare total review burden",
        "Evidence by case | Agree on allowed scope | Record decision and revisit trigger",
    ),
    "model-selection-for-leaders": (
        "Deployment scope | Define workload and critical failures | Freeze requirements",
        "Two vendor outputs for each case | Compare differences and reviewer uncertainty | Identify decisive failures",
        "Service and review costs | Divide by verified completions | Compare operational burden",
        "Candidate and test versions | Agree on the approved scope | Set repeat and stop conditions",
    ),
    "model-backed-applications": (
        "Provider reply | Parse and validate typed fields | Return result or classified fallback",
        "Query and audience | Filter allowed passages before ranking | Return scoped citation IDs",
        "Frozen cases | Score retrieval and grounding separately | Locate invalid responses",
        "Local baseline and endpoint adapter | Replay the same cases | Compare quality and timing",
    ),
    "supervised-coding-harness": (
        "Change brief | Freeze old and new expected behavior | Reproduce a failed acceptance case",
        "Typed proposal | Check allowed action | Run acceptance fixtures | Report failures",
        "Approved revision | Compare with current revision | Apply once, wait, or reject",
        "Proposal and check events | Reconstruct the decision | Hand off exact evidence",
    ),
    "model-selection-and-adaptation": (
        "Related records | Group before splitting | Record source and split revisions",
        "Training rows | Fit baseline | Evaluate with held-out groups",
        "Predictions and confidence | Vary abstention threshold | Compare error and coverage",
        "Artifact and eval checks | Record version | Hold or promote against frozen results",
    ),
    "operating-ai-services": (
        "Request | Validate the service contract | Route by revision | Return the versioned reply",
        "Provider failure | Use stable fallback | Store a classified trace",
        "Traffic cohort | Compare stable and canary results | Apply release and recovery gates",
        "Rollback request | Restore stable revision | Verify a known request and hand off",
    ),
    "customer-pilot-engineering": (
        "Customer workflow | Name the accepted outcome | Write a testable pilot brief",
        "Customer record | Validate required fields | Transform to the pilot contract",
        "Shadow traffic | Replay representative cases | Attribute contract and service failures",
        "Pilot scorecard | Assign stop and recovery owners | Demonstrate the fallback",
    ),
    "llm-evaluation-benchmarks": (
        "Task workload | Freeze representative cases | Version expectations and slices",
        "Response and rubric | Collect independent labels | Resolve and report disagreements",
        "Same cases for each candidate | Compare paired outcomes and costs | Inspect changed rows",
        "Critical checks and aggregate score | Apply release gate | Write selection evidence",
    ),
    "retrieval-system-engineering": (
        "Document revision | Chunk source | Attach provenance and effective dates",
        "Question and chunks | Score lexical and dense relevance | Compare retrieved evidence",
        "Lexical and dense rank lists | Fuse shared and unmatched hits | Diagnose what was missed",
        "Draft citation | Check source, audience and date | Accept or abstain",
    ),
    "durable-agent-tool-runtime": (
        "MCP connection | Discover tool schema | Call the local fixture | Validate result",
        "Proposed tool and arguments | Check actor scope and schema | Deny or allow",
        "Waiting approval | Persist reviewed checkpoint | Reload and validate the revision",
        "Retried action | Look up execution key | Return prior result or record one effect",
    ),
    "llm-adaptation-inference": (
        "Prompt and known target | Score continuation predictions | Compare frozen and retrieval baselines",
        "Frozen weights and examples | Train low-rank change | Measure held-out error",
        "Adapter weights | Quantize and restore values | Compare payload and quality",
        "Open-weight checkpoint | Record model and settings | Replay the same evaluation contract",
    ),
    "ai-reliability-release": (
        "Service objective and events | Count eligible successes | Compute budget burn",
        "Failed request trace | Check each stage border | Identify the faulty dependency",
        "Canary and stable cohorts | Compare critical checks and error rates | Protect stable traffic",
        "Restored revision | Run a smoke case | Record recovery evidence and follow-up",
    ),
    "sparse-model-architectures": (
        "Token and router logits | Select top k experts | Normalize weights | Combine expert outputs",
        "Batch expert preferences | Apply expert capacity | Count overflow and changed assignments",
        "Token and expert devices | Count remote sends and returns | Identify the busiest rank",
        "Sequence length and layer types | Count KV growth and recurrent state | Compare workload fit",
    ),
    "reasoning-efficient-inference": (
        "Question | Try cheap candidate | Escalate failed verification | Record both attempts",
        "Candidate routes and closed stations | Check feasibility and cost | Select a valid result",
        "Draft tokens | Verify against target up to mismatch | Continue from corrected prefix",
        "Warm and cold traffic | Compute p95 per cohort | Hold on the failing slice",
    ),
    "decision-models-and-policies": (
        "Estimated probability and outcome costs | Compare act, wait and review | Pick lowest expected cost",
        "Tasks and capacity | Enumerate feasible sets | Select largest total benefit",
        "Logged actions, propensities and rewards | Check support | Estimate value and effective sample size",
        "Current state and horizon | Include later outcomes | Compare immediate and planned actions",
    ),
    "enterprise-ai-operating-model": (
        "Proposal and baseline | Verify ownership, data and manual route | Admit or return for review",
        "Trusted team, endpoint and source | Check endpoint and evidence separately | Export controlled outcome",
        "Candidate and approval revision | Check overall and critical results | Hold or allow reviewed rollout",
        "Cohort usage, spend and review time | Calculate cost per verified task | Decide whether to expand",
    ),
    "langsmith-observability-and-evals": (
        "Request and nested stages | Record approved trace fields | Diagnose the failing run",
        "Fixture and reference output | Check required fields and values | Record evaluator result",
        "Frozen dataset and release versions | Compare paired experiments | Hold on critical failure",
        "Sampled production event | Confirm with reviewer | Promote a minimized fixture",
    ),
}


def mechanism(course, number):
    maps = BOOK_MAPS[course - 1] if isinstance(course, int) else COURSE_MAPS[course]
    return tuple(maps[number - 1].split(" | "))


def render_mechanism(stages):
    """An ordered outline with a reading order that works without JavaScript."""
    items = "".join(f"<li>{escape(stage)}</li>" for stage in stages)
    return (
        "## Follow the mechanism\n\n"
        f'<ol class="lecture-flow" aria-label="Steps of the mechanism">{items}</ol>'
    )


DEMONSTRATION_NOTES = {
    (1, 4): "The printed cosines for A, B, and C are approximately 0.894, 0.447, and 1. The zero vector returns no similarity.",
    (1, 6): "These are observed costs on four labeled examples. An expected cost for a future request would require calibrated outcome probabilities and explicit action costs.",
    (2, 5): "Precision divides correct positives by predicted positives. Recall divides the same correct positives by actual positives. Group B is included in the overall totals.",
    (2, 6): "The first request passes the required-field check and the second is held. A release rollback needs evidence of a broader regression, such as a rise in invalid features after a rollout.",
    (3, 2): "The two representations of café become equal under NFC. The zero-width separator in the third string survives, so normalization is one step of a text policy.",
    (3, 4): "The allowance document wins because it repeats equipment and contains the rarer query term allowance. The demonstration compares lexical weights. An embedding baseline would be tested on paraphrases using the same labels.",
    (3, 6): "Version v1 wins the English case and v2 wins the French case. The tiny fixture shows why the same version must be scored on every cohort and why a one-case result cannot establish production gains.",
    (4, 2): "The last key would match the query but its weight is zero after masking. The value 99 makes a masking error visible in the final weighted output.",
    (4, 3): "The block preserves shape. Changing the final row changes its own output while every earlier row remains equal. The example omits learned projections and trains no weights.",
    (4, 5): "Temperature changes probabilities before drawing a token. Equal logits remain equal after applying any positive temperature.",
    (5, 2): "The validator rejects a numeric string, a boolean, a non-finite value, and an extra field. Parsing JSON and enforcing a contract are separate steps.",
    (5, 3): "The required fields take 90 units. The long passage is skipped and the 10-unit passage fits. If the required fields cannot fit together, the packer returns an explicit failure.",
    (5, 5): "Storing instructions and evidence under different fields retains provenance. The allowlist is a separate action gate. Labeling evidence does not authorize a proposed action.",
    (6, 3): "The correct document ranks first in the fixture. The score is word overlap. When testing a stronger ranker, change the ranker while holding this relevant-document label fixed.",
    (6, 5): "The changed value and changed unit both fail. The fixture checks one structured policy field. It does not verify an unrestricted paraphrase.",
    (7, 2): "A plan with all steps in the wrong order fails. A partial plan also fails the full-plan contract. Both conditions matter for later execution.",
    (7, 4): "A non-string stays a non-string until validation rejects it. Converting it to a string before the check would hide the invalid input.",
    (7, 6): "The option set can be empty. A budgeted selector then returns no route, which a deployed system should handle through a documented fallback.",
    (8, 5): "Reports on different source fields can disagree numerically without a conflict. The fixture flags only distinct values for the same source and field.",
    (10, 3): "Look for the first failed check within each request. A low average score at one stage does not establish that it caused a different request's failure.",
}
