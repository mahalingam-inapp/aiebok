"""Courses for the shared intake workflow across visual tools and coding agents."""

from course_types import Course, Lecture


VISUAL_WORKFLOW_COURSE = Course(
    "visual-workflow-automation", "Visual Workflow Automation",
    "Build and test a bounded intake workflow in n8n or Zapier and learn how to translate it to Make or Power Automate.",
    "No programming required. Use the supplied synthetic cases. A sandbox account or local installation is optional.",
    "Deliver a disabled-by-default intake workflow, or a paper walkthrough of the same steps, with results for valid, repeated, malformed, and review-required requests.",
    "Show where each case goes, what is recorded, and who approves changes. Compare the behavior with the published acceptance cases.",
    (
        ("Design and build the workflow", (
            Lecture("Define a workflow before choosing a tool",
                    "Write a trigger, data contract, route, and acceptance case for a bounded task.",
                    "A trigger describes when work begins. A contract specifies required inputs and allowed values. Branches decide what happens after validation. Keep a model suggestion as optional data and check it against the contract before it can affect a route. Begin with deterministic logic so outputs are easy to review.",
                    "HarborLink receives a request ID, category, and urgency. Routine access and fare requests go to a draft queue. Urgent requests go to human review. Unknown categories and malformed values are rejected.",
                    "Predict the result when a category is absent and when an otherwise valid request is urgent.",
                    "A missing category fails validation. A valid urgent request waits for review. A draft is an internal record ready for inspection."),
            Lecture("Build and replay a visual workflow in n8n",
                    "Run a synthetic fixture through a manual trigger, a transformation, and inspectable branches.",
                    "Start an n8n workflow with Manual Trigger during development. A Code or Edit Fields node prepares records. A Switch or IF node branches on explicit values. The execution view lets you inspect the item shape at each step. A mock output node is enough to test routing before connecting a real service.",
                    "The provided n8n example uses a manual trigger and classifies each bundled fixture in one Code node. The final output contains draft, review, reject, and duplicate dispositions for inspection.",
                    "Import the workflow or follow its fixture outcomes by hand. Change one urgency value and predict the new disposition before running it again.",
                    "A routine allowed request becomes review when it changes to urgent. In the import, repeated IDs are detected within a single execution."),
        )),
        ("Translate and operate the workflow", (
            Lecture("Translate the same workflow to Zapier, Make, and Power Automate",
                    "Map one acceptance contract to platform triggers, filters, branches, and test outputs.",
                    "Use a sandbox record as the trigger. Filter or route using exact values. A Zapier Filter can terminate a run, and Paths can separate routes. Make uses a Router with route filters. Power Automate uses Conditions or Switch and can add a separate approval step. Compare connector behavior, draft testing, run history, deduplication and what a test action writes.",
                    "Replay the urgent fixture in each design. It reaches review in all four tools even though one uses a router, another uses a path, and the third uses a condition.",
                    "Choose one platform and map the five acceptance cases to actions. For each route, name where you would inspect the run evidence.",
                    "The cases must agree with the same contract. If a filter ends execution, you need a separate way to see or record why it ended."),
            Lecture("Approve effects and recover from failed runs",
                    "Distinguish replay, duplicate delivery, approval, and operator recovery.",
                    "Connectors can retry or redeliver events. A check followed by a separate write can race with another run. A durable unique request ID or destination idempotency contract is needed if an effect must occur once. Keep reviewer decisions tied to a version or revision. Use error handling and a manual queue when the destination is unavailable.",
                    "Two deliveries arrive for the same rider request. The sandbox demonstrates a duplicate outcome within a batch. A production handoff would use persistent uniqueness and record the actual write result.",
                    "Describe what would happen if a write succeeded and the acknowledgement was lost. Name who handles an unresolved retry.",
                    "Recover by checking the durable result or reusing the destination's idempotency key. Keep manual ownership when the destination cannot confirm the result."),
        )),
    ),
    resources=(("Guides for n8n, Zapier, Make, and Power Automate", "../../guides/workflow-automation/index.md"),
               ("Shared intake fixtures and n8n import", "../../guides/workflow-automation/n8n.md")),
)


CODING_DELIVERY_COURSE = Course(
    "coding-agent-delivery", "Coding Agent Delivery Practicum",
    "Use Codex, Cursor, OpenCode, or Claude Code to implement and review the same workflow contract.",
    "Comfort reading Python and using Git. Take Visual Workflow Automation first if the intake case is new.",
    "Submit a spec, a small reviewed implementation or patch, a reusable verification skill, and a recorded acceptance check.",
    "Show the baseline and the changed case, the reviewed revision, and an isolated workflow for any parallel reviewers. The tests must cover a malformed event and a duplicate.",
    (
        ("Specify and review a bounded change", (
            Lecture("Turn acceptance cases into an agent implementation brief",
                    "Give an agent a narrow change with observable expected behavior and permitted scope.",
                    "Name the files, public interface, stable behavior, and a case that exposes the gap. Keep the expected outputs separate from the proposed patch. Run the baseline first and retain its output so the reviewer can distinguish a newly fixed failure from an existing one.",
                    "The baseline assumes every request goes into the draft queue. An urgent access request should go to review. That difference is a reproducible counterexample.",
                    "Run the baseline against the cases. Write a short brief that preserves routine routing and adds urgent review.",
                    "The routine case passes and the urgent case fails in the baseline. The brief should name both without specifying the implementation."),
            Lecture("Use instructions, skills, and scoped tools",
                    "Separate durable repository instructions, reusable checks, and per-task permissions.",
                    "Repository instructions define working boundaries. A skill packages a repeatable procedure with a trigger and expected output. Tool capabilities and runtime permissions determine what an agent can actually read or change. Explicitly keep publishing and real connectors outside the local implementation exercise.",
                    "A patch routes allowed categories and validates urgency. A verification skill runs the same contract regardless of which coding agent wrote the function.",
                    "Run the implementation on the original cases and try a non-string category or an unrecognized urgency value.",
                    "Routine and urgent cases go to the expected queues. The malformed request is rejected before its value reaches routing."),
        )),
        ("Coordinate work and verify delivery", (
            Lecture("Delegate independent reviews and integrate one tested change",
                    "Use read-only review roles or separate worktrees with a common acceptance contract.",
                    "Give reviewers independent questions and the same revision. Ask for reproducible evidence, not alternative copies of the patch. The integrator resolves disagreements and validates a common change. When multiple writers are needed, isolate their work and coordinate the files and interfaces first.",
                    "One reviewer looks for invalid input handling. Another replays a request ID with a changed payload. The integrator adds replay protection and records both checks.",
                    "Replay a valid request twice, then repeat a malformed request with the same ID. Explain when an ID should be recorded.",
                    "In this batch design, a valid request reserves its ID. Malformed events fail first so they cannot consume an ID. Persistent destinations need an atomic reservation or idempotent write."),
            Lecture("Compare traces, regression evidence, and rollback",
                    "Produce a release record tied to a fixed revision, a test report, and an operator decision.",
                    "Compare the same frozen cases across candidate implementations. Keep request-level outcomes and summarize critical failures separately. Bind review to the actual revision and route real publishing through the normal release process. The operator should know which stable build or workflow definition to restore.",
                    "The candidate matches all four outcomes. A deliberately wrong implementation leaks a duplicate into the draft queue and fails the critical release check.",
                    "Run the gate with and without the duplicate result. Write the reviewer handoff using the observed outcome.",
                    "Hold on any missing or unexpected disposition. Record the exact candidate revision, first failure, and the next accountable owner."),
        )),
    ),
    workbook=True,
    resources=(("Codex, Cursor, OpenCode and Claude Code guides", "../../guides/coding-agents/index.md"),
               ("Visual workflow tools", "../../guides/workflow-automation/index.md")),
)
