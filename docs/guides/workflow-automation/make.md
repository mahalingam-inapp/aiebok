# Make intake workflow

Create a disabled scenario. Use sample data for `id`, `category`, and `urgency`, for example with a **Tools → Set multiple variables** module. Use **Run once** and change those values between tests. Keep the scheduled scenario off.

## Route and inspect the fixture

1. Add a **Router**. Make one valid route accepting the allowed categories and urgency values. Use a fallback route for invalid items and end it with a reject disposition.
2. On the valid route, check the request ID in a sandbox data store. Route existing keys to duplicate. For unseen keys, choose review for urgent and draft for routine. Store the ID only when a valid event has been processed in the sandbox.
3. Put the outcome in a variable or sandbox record. Inspect each module's bundles after a run. Use the [shared fixture](index.md#acceptance-contract) to test that corrected can follow malformed and replay cannot produce a second draft.
4. Keep filter conditions mutually exclusive. A bundle can match more than one ordinary route. Review error handling and destination idempotency before putting a real write behind a route.

[Make Router](https://help.make.com/router) · [Make data stores](https://help.make.com/data-stores)
