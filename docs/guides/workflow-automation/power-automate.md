# Power Automate intake workflow

Create an instant cloud flow with **Manually trigger a flow**. Add text inputs for request ID, category, and urgency. Use the [shared fixtures](index.md#acceptance-contract) to check the flow from the run details.

## Map the branches

1. Add a **Condition** for a nonempty valid ID, one of the allowed categories, and an allowed urgency. In the false branch, use **Compose** with `reject`.
2. In the true branch, look for a previously accepted ID in an isolated list or table. On a match, use Compose with `duplicate`. Otherwise choose review or draft with a second Condition and then record the ID. A paper ledger also works for testing the branch logic without a connector.
3. Inspect the trigger input and Compose outcome for each case. Allow a corrected event to follow an invalid one without consuming its ID. Record any connector writes separately from the intended disposition.
4. If you add **Start and wait for an approval**, give one sandbox reviewer the minimized request and exact revision. Define how timeout or rejection reaches the manual queue. Leave notifications and production writes out of the exercise.

[Create a cloud flow](https://learn.microsoft.com/en-us/power-automate/getting-started) · [Approvals](https://learn.microsoft.com/en-us/power-automate/get-started-approvals)
