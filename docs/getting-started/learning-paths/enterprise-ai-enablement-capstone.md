# Enterprise AI Enablement Capstone

HarborLink's support team wants an internal policy assistant. Its platform team can provide a model gateway, approved sources, and tracing. A second team has different permissions and reviewers. Show how one team can adopt the service without exposing the other's information or increasing manual review beyond its capacity.

## Build and review

1. **Intake.** Describe the existing workflow, eligible use, expected benefit, data classification, and accountable owner. Define a manual route and one proposal that should stay in review.
2. **Shared platform.** Draw identity, model gateway, evidence access, and receiving telemetry project. Name who owns each boundary. Walk through an approved request, a restricted source, and an unapproved model.
3. **Trace and evaluate.** Use the local workbook or the optional LangSmith integration with synthetic data. Show a parent run and the stage that caused one failure. Compare two revisions using the same dataset and evaluator. A failed or missing critical slice must block promotion.
4. **Adoption and operations.** Plan a bounded rollout, reviewer capacity, support ownership, cost per verified task, and a manual or version rollback. Turn one reviewed issue into a minimized regression case.

## Submit

- A one-page intake and rollout decision
- The boundary diagram and a minimized trace export
- A versioned dataset, experiment comparison, and release gate outcome
- A support and adoption plan with a stop rule and an accountable owner

The work passes when a reviewer can reproduce the comparison, identify the denied data route, and name who restores the stable version. The LangSmith integration is optional. [Return to the learning path](enterprise-ai-enablement.md)
