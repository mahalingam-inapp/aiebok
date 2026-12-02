"""Project briefs tied to the course cases and downloadable workbooks."""


# Starting inputs, deliverable, and a check the learner can apply.
TECHNICAL_PROJECTS = (
    ("Use the North Pier examples in Lectures 1–6. Keep three paired cases: a report and its correction, the station with Gate open and locked, and the queue sizes used for fitting and testing.",
     "Prepare a short dispatcher handoff. Include the report routes, a station route with its travel time, estimated review times, and a note about which decisions still require a person.",
     "Identify the correction that fools the keyword rule. Reproduce the 6- and 10-minute station routes, show held-out errors for both review-time predictors, and name a real observation that would change your recommendation."),
    ("Use the workbook line and training-label mean as predictors. Reserve the existing point (4, 9) and add two later observations, recording their values before fitting.",
     "Submit the fixture, both sets of predictions, absolute error by observation, and an example of a signal to monitor after deployment.",
     "The held-out points never enter fitting. Report the error of both predictors on all held-out points and explain how a schema failure would be noticed before labels arrive."),
    ("Use the workbook policy snippets, the direct password query, and the query 'credentials forgotten'. Add a dated decoy policy with overlapping keywords.",
     "Submit an indexing and search notebook with a lexical baseline and a second ranking rule. A synonym dictionary is sufficient as a first comparison. Include a table with the expected and actual top result for each query.",
     "The password policy should remain first for its exact terms. Show how the lexical baseline behaves when there is no overlap and how the second rule handles that case and the decoy."),
    ("Use the attention and decoding cells. Start with two values 2 and 8 and weights 0.25 and 0.75. Use the workbook's fixed logits for decoding.",
     "Submit a trace of one weighted sum with and without a mask, a temperature comparison, and a one-page memo for choosing a model on a stated task.",
     "Show 6.5 before masking and 2 after masking the second value. The colder distribution should assign more mass to the top logit. Distinguish those measured fixture results from task quality still to be evaluated."),
    ("Use the workshop's system instruction, user request, evidence, and history. Add a case with no usable evidence and one with insufficient room for required sections.",
     "Build a local packing and validation demonstration. Log which sections survive at two budgets and show a valid output or an explicit error for each case.",
     "Required sections survive whenever they fit. When they cannot fit, show a controlled failure. Verify the output contract independently of factual support."),
    ("Start with the authorized travel and payroll passages in Lecture 5. Add a superseded travel passage and a question with no matching evidence.",
     "Submit a small policy answerer and a table recording query, role, returned source IDs, answer text, and verification result.",
     "An employee can get the current travel answer but cannot see payroll text. Unknown requests abstain. A source pointing to the wrong version or supporting a different claim fails separately from retrieval."),
    ("Use the workbook planner and verifier. Provide two dated snippets, one missing-source case, and one plan with steps out of order.",
     "Submit a bounded research workflow that records its plan, tool results, evidence IDs, and final verified answer or unresolved status.",
     "The valid plan completes, the misordered plan is rejected, and the missing-source case ends within the declared call budget without an unsupported answer."),
    ("Start with the local onboarding workflow. Use a successful request, a request awaiting approval, and a simulated interruption after a write.",
     "Submit a state table and a runnable or simulated replay showing persisted state, the approval decision, and the destination's record count.",
     "The paused request does not write. Restart after the simulated interruption and demonstrate one final record and a traceable termination reason."),
    ("Use the acceptance examples in the workshop and pick one routine and one missing-evidence request for a policy assistant.",
     "Submit a small patch or mock implementation, an acceptance spec, its test results, and two sentences a user sees when the assistant must hand off.",
     "The ordinary case still passes. The missing-evidence case fails against a permissive baseline and passes against your candidate without a write or an invented answer."),
    ("Use the workbook's release examples. Create a routine answer case, a missing-evidence case, and a critical case involving restricted evidence.",
     "Submit the cases and labels, an evaluator that reports retrieval and final-answer outcomes, and a one-page release decision with an owner and recovery conditions.",
     "A candidate that passes routine cases but fails the critical case stays on hold. Identify the stage that failed and show the decision under a corrected candidate."),
    ("Use the workbook's local routing demonstration. Create one request needing a current policy, one needing consistent output shape, and one that cannot use the hosted route.",
     "Submit the smallest suitable intervention per case and a local replay of normal routing, a hold or fallback, and rollback. Use fixture scores and label them as such.",
     "Preserve the same request and measurement for the baseline and candidate. A route that violates a data requirement is excluded before cost comparison. Replay at least one request after rollback."),
    ("Use a two-team policy assistant. Sketch the same model, search, identity, and logging components before mapping them to two providers covered in the course.",
     "Submit an architecture diagram, a provider mapping, and evidence from a paper or local replay of one allowed read, a cross-team read, and a provider outage.",
     "Show the trusted source of identity, where document authorization is enforced, who owns recovery, and how the restricted document remains unavailable during fallback."),
    ("Use the workbook's sample fields and confidence checks. Add a table value from the wrong row and a low-confidence transcript span.",
     "Submit an evidence table for document and audio outputs, a review gate, and a small evaluation of one claim using a baseline and a controlled change.",
     "Each accepted field has a page or time locator. An incorrectly sourced value and an ambiguous span go to review. State which conclusions come from fixtures and which still need a real benchmark."),
)

PROJECT_INPUTS = {
    "model-backed-applications": "Use the workbook's policy records. Replay a supported question, a paraphrase, a question with no evidence, and a restricted request. Record which source IDs reached the assistant and show the expected answer or abstention beside the actual result.",
    "supervised-coding-harness": "Start with the formatter fixture and proposed patch in the workbook. Run the baseline, then stage a valid proposal and a proposal that breaks the existing format. Show which revision is approved and whether replay changes the final output.",
    "model-selection-and-adaptation": "Use the synthetic service requests in the workbook. Freeze the split before training and include a missed case from the high-cost cohort. Record false alarms and misses at two thresholds and save enough configuration to reproduce both.",
    "operating-ai-services": "Start with the workbook's local service and route fixtures. Run one ordinary request and one that triggers a fallback. Record the revisions, output, and operator action. Label simulated canary values separately from measurements of your own service.",
    "customer-pilot-engineering": "Use the facilities intake case and local adapter. Replay one valid request, its duplicate, and one malformed request. Show where the manual workflow takes over and what the customer can verify from the retained evidence.",
    "llm-evaluation-benchmarks": "Freeze the workbook questions, rubric, and expected evidence before scoring the candidates. Include one critical case and one uncertain label. Record where the decision changes when a critical outcome is removed or fails.",
    "retrieval-system-engineering": "Use the policy fixture and its version identifiers. Replay an exact query, a paraphrase, a superseded source, and a question with no usable passage. Record separate ranking results and the final cited passage or abstention.",
    "durable-agent-tool-runtime": "Use the synthetic agenda fixture and local tool contract. Replay a valid request, an invalid value, and an interruption after approval. Count final records after restart and identify the event that proves which approval was used.",
    "llm-adaptation-inference": "Run the included local fixtures with the same held-out cases across candidates. Record errors before and after the serving change and distinguish measured local outcomes from conclusions that would need a real checkpoint.",
    "ai-reliability-release": "Start with the workbook's dependency failure. Capture the first failing stage, the exact revision rolled back, and the result of replaying the same request after recovery. Include any work still waiting for a human.",
    "sparse-model-architectures": "Use the workbook's expert assignments. Compare a balanced batch with a skewed batch under the same capacity. Record served and overflow assignments and report weight residency separately from active computation.",
    "reasoning-efficient-inference": "Reuse the same easy and hard cases for the single-pass, expensive, and cascade routes. Count both attempts for escalated requests. Show a verifier rejection that ends in a bounded fallback.",
    "decision-models-and-policies": "Use the workbook's service queue, costs, capacity, and logged choices. Check a boundary where the mandatory work will not fit and a logged context with missing action support. Report those outcomes separately from average reward.",
    "enterprise-ai-operating-model": "Use the department intake cases in the workbook. Walk one proposal through approval and return one to its owner. Name the specific missing evidence and who can authorize resubmission. Use the workbook's time and cost model to show how you would measure a pilot.",
    "langsmith-observability-and-evals": "Use the local trace and dataset fixtures before trying a hosted project. Replay a wrong source, a correct abstention, and an unreviewed feedback item. Show which fields reach the trace and which case blocks release.",
    "coding-agent-delivery": "Start from the workbook's event route and acceptance cases. Gather results for a routine request, an urgent request, a duplicate, and a malformed input. Tie the review record to the exact patch that passed.",
    "ai-literacy": "Use the North Wing notice or a similarly low-risk task. Write down three confirmed facts and one unknown, make a short draft or sketch it by hand, and check which parts need a person before anyone acts.",
    "using-ai-at-work": "Use the workshop move from the lectures. The room is confirmed and the entrance is pending. Submit the brief, initial draft, checked draft, and the message you would send the facilities owner.",
    "ai-product-decisions": "Use the benefits-form case or name a repeated workflow of your own. Record how users complete it today, propose a limited change, then write the decision you would make if a guardrail failed despite time savings.",
    "managing-ai-delivery": "Use the meeting-summary pilot. Write a launch note and simulate a summary being shared with the wrong audience. Record who pauses the pilot, what manual process resumes, and what evidence permits a restart.",
    "evaluating-ai-in-practice": "Use the facilities notice exercise and fill the supplied scorecard. Show the source evidence, candidate result, total time including review, and the effect of each mistake. A paper simulation is sufficient.",
    "model-selection-for-leaders": "Use the supplied candidate table as the dataset. Show the critical and latency gates before comparing spend per correct task. Use the course's stated thresholds and name one result that would reverse your choice.",
    "visual-workflow-automation": "Use the five fixture events in the workflow guide. Import the disabled workflow or complete the same steps on paper. Record the accepted, rejected, duplicate, and review outcomes before connecting any live destination.",
}


def technical_project(book_number, notebook):
    start, deliverable, check = TECHNICAL_PROJECTS[book_number - 1]
    return f"""### Start here

{start} [Download the course notebook]({notebook}){{ download }}.

### What to submit

{deliverable}

### How to check your work

{check}"""
