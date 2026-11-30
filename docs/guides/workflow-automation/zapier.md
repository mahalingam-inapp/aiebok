# Zapier intake workflow

Create a sandbox intake table with text fields for `request_id`, `category`, and `urgency`. Add the fixtures manually, and use the Zapier Tables **New Record** trigger to retrieve test samples. Keep the Zap in draft. Test actions can write records, so point any write action at a dedicated sandbox table. [Zapier Tables quick start](https://help.zapier.com/hc/en-us/articles/29712888250509-Zapier-Tables-quick-start-guide) · [Trigger testing](https://help.zapier.com/hc/en-us/articles/8496244568589-How-Zap-triggers-work)

## Configure and inspect

1. Add **Paths** that discriminate valid shapes from invalid shapes. For the supplied fixture, validity means an ID is present, category matches one of the two allowed values, and urgency matches one of the two allowed values. The malformed branch records a reject result and skips the seen-ID check. If input can contain whitespace, normalize or reject it before checking IDs.
2. For a valid input, look for its request ID in a sandbox ledger. A match routes to duplicate. For no match, choose review for urgent or draft for routine, and record that ID in the ledger. Use an action that can continue when a search finds no row. Keep branches mutually exclusive.
3. Select the five sample records sequentially and test the matching actions. Inspect the ledger after the malformed and corrected records. Confirm that the replay does not create another draft. If your plan does not include Paths, lay out the four outcomes on paper and test the corresponding conditions against the same samples.
4. Decide what should be atomic before connecting production data. A pair of Zapier actions that search and then create may pass all sequential tests and still race under parallel delivery.

A Filter can stop a workflow. Preserve a separate record if the exercise calls for an explicit reject disposition. Use draft-step test results during setup and use run history for actual sandbox runs. [Zapier Paths](https://help.zapier.com/hc/en-us/articles/8496288555917-Add-branching-logic-to-Zap-workflows-with-Paths) · [Zapier Filters](https://help.zapier.com/hc/en-us/articles/8496276332557-Add-conditions-to-Zap-workflows-with-filters)
