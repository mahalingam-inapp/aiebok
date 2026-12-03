"""Worked readings for the technical courses, in lecture order."""

BOOK_READINGS = {
    2: (
        """### Predict from an intake snapshot

A repair coordinator wants to route each new request to the routine or urgent queue. One row represents one request at intake. The label is the priority a dispatcher confirms after checking the details. The channel and the initial description are available immediately. The closing team, final cost, and later corrections arrive after the decision and belong in the outcome record.

Suppose four of six requests in a small validation set are routine. Always predicting routine scores 4/6, about 67%. Treat that as a check on arithmetic, not a deployment target. To compare a model fairly, fit the majority rule on the training data and evaluate both approaches on the same later requests. A model with similar overall accuracy might still help if it catches urgent cases the baseline invariably misses.

Split by the time and entity that match deployment. If an initial tenant call and a mobile follow-up describe the same leak, put both on the same side of the split. Before fitting, inspect the earliest timestamp for every candidate feature. Leakage can make scores look excellent while the deployed service receives an empty column at the moment of prediction.""",
        """### Follow one weight update before fitting a classifier

Start with a bias and one feature weight, both zero. For the first fixture row [1, 0.5] and label 0, the score is zero and the sigmoid turns it into 0.5. The gradient of binary cross-entropy with respect to the score is p − y, which is 0.5 here. Multiply by each input coordinate to get gradients 0.5 and 0.25. At learning rate 0.3, one update makes the weights −0.15 and −0.075.

The next example sees the changed weights. This is an online update within the training loop, so the row order affects the intermediate path. The fitted score is still separate from the decision threshold. If missing an urgent request costs more than sending a routine one to review, change the downstream threshold and compare both errors on fixed validation cases.

In the extension, add an L2 penalty to the feature weight by adding a term proportional to the weight to its gradient. Keep the bias unpenalized and the split fixed. Strong regularization can shrink useful weights too, so a smaller norm is evidence that the term acted, not evidence of a better classifier.""",
        """### Decide whether a cluster represents work or formatting

Use two messages: salary direct deposit batch and card swipe retail purchase. The fixture turns each into a weighted term vector. No coordinate is nonzero in both, so their dot product is zero. That is a statement about the chosen representation. It does not tell a coordinator that the groups deserve different queues.

Now add a common footer, submitted through the mobile form. A term appearing in every document gets zero inverse-document-frequency weight with the particular formula log(N/df) used here. A footer that occurs only on mobile requests can still dominate if its terms are otherwise rare. Compare the clusters before and after removal while holding the underlying requests fixed. Ask a dispatcher to label a small sample independently and compare the proposed grouping with those labels.

Dimensionality reduction gives a lower-dimensional view. An autoencoder learns to compress and reconstruct inputs, and a self-supervised objective derives a training signal from the inputs themselves. Neither objective establishes that the resulting structure preserves the urgency or destination the workflow needs. Use downstream labels to test that separate claim.""",
        """### Trace the error backward through one hidden unit

In the fixture, the input is 1.5. The first weight is 0.8 and the bias is −0.2, giving a preactivation of 1.0. ReLU leaves it at 1.0. The output weight 1.2 and bias 0.1 produce 1.3 against target 1.0. With squared loss the slope at the output is 2 × (1.3 − 1.0) = 0.6.

For the output weight, multiply that slope by the hidden value, also 1.0, giving 0.6. For the first weight, pass the slope through the output weight, the ReLU derivative, and the input. The result is 0.6 × 1.2 × 1 × 1.5 = 1.08. If the hidden preactivation were negative, the ReLU derivative there would be zero and this path would contribute no gradient.

Batch normalization is an additional operation, absent from this tiny fixture. A conventional batch-normalized network uses batch statistics during training and running estimates during inference. It would be a separate change to the experiment. To isolate its effect, compare loss curves on the same split and rerun both systems under the inference settings they will use.""",
        """### Derive both denominators from the confusion matrix

Group B has 5 true positives, 12 false positives, 6 false negatives, and 20 true negatives. If you staff review based on positive predictions, 17 cases arrive and 5 are correct. Precision is 5/17, about 29%. If you ask how many truly urgent cases were found, there were 11 and 5 were found. Recall is 5/11, about 45%. The denominators answer different operational questions.

In the practice variant, two missed cases are recovered and three routine cases are newly flagged. Group B becomes 7 true positives, 15 false positives, 4 false negatives, and 17 true negatives. Its recall rises to 7/11 and its precision to 7/22 on this particular example. The positive queue grows from 17 to 22. Updating the overall counts as well gives recall 42/48 and precision 42/60.

A real threshold experiment needs the original scores. This arithmetic only shows how moving counts changes workload and error rates. Keep the threshold-selection set separate from the final test, report group sizes, and communicate uncertainty when a handful of cases can move a percentage by many points.""",
        """### Localize a release failure before moving the model

One intake record contains income 42,000 and debt 1,200. Another arrives with income missing. The required-field check accepts the first and holds the second. Compare the number of held requests on each version of the ingestion pipeline. If valid records suddenly become incomplete only after a parser rollout, inspect changes to that parser before retraining the model.

Use two clocks. The null-rate metric arrives as soon as the features are processed. The label may arrive days later when the case closes. An early alarm can justify a hold, but evaluating a change in prediction quality needs the delayed labels. Likewise, a shift in which channels customers use is a change in inputs and may occur without a change in the relation between inputs and outcomes.

Record the compatible versions of the parser, feature schema, and model in the release record. If you restore a model that expects an old schema while the new parser stays active, the original defect can remain. Replay a complete request and a missing-field case after restoring the compatible versions.""",
    ),
    3: (
        """### Follow the user's question from words to an intent

A new employee asks whether they can roll PTO. The system has to expand the acronym and infer what roll refers to. One plausible intent is carrying unused leave into the next year. If people also use roll for cashing out leave at this company, the query cannot tell which action the user intends.

Start with a literal policy-ID query as a control. An exact lexical match may be ideal for that case. Add a paraphrase with the same intended policy and a short ambiguous question with two reasonable targets. For the paraphrase, judge whether the same authoritative source is retrieved. For the ambiguous question, judge whether the answer asks the necessary clarification before giving instructions.

Syntax concerns how the words are assembled. Semantics concerns their conventional meanings, and pragmatics concerns what the speaker is trying to accomplish in context. The same words can take a different reference in a later turn. A useful representation can include the relevant prior topic or user choice, while retaining an explicit unknown when the context does not resolve it.""",
        """### Normalize a copy and keep the evidence

The character é can be stored as one code point or as e followed by a combining accent. Both can look identical in the interface. The two café strings in the code have different original lengths and become equal under NFC. That is canonical equivalence: there is a well-defined transformation preserving their Unicode meaning.

The third input contains a zero-width character inside PTO. NFC leaves it in place because canonical composition does not remove format characters. A team might deliberately remove certain invisible characters for searching machine-generated policy IDs, but some scripts use such characters meaningfully. Make that a documented transformation with test cases rather than applying it to all text.

Keep the input record and an indexed copy with the normalization version, language, and source locator. After a transformation change, rerun a set of known identifiers and multilingual terms and compare ranks. If an exact reference stopped matching, inspect the serialized text and token sequence before changing the embedding model.""",
        """### Count one merge, then ask what changes downstream

The toy corpus contains XR-9000 twice. In each occurrence, the run of three zeros contributes two adjacent 00 pairs, so the count is four. The code ranks pair candidates from these counts. A full byte-pair encoder would choose a pair, replace nonoverlapping occurrences by a new symbol, and repeat the count over the updated sequences. Counting overlapping pairs and applying nonoverlapping replacements are distinct steps.

The learned vocabulary is only part of a deployed tokenizer. Its normalization, pre-tokenization, special symbols, and tie handling affect the resulting sequence. The fixture's six whitespace units are a useful baseline, but they do not say how many tokens a production model charges for the same string. Try the tokenizer actually paired with that model when you estimate capacity.

Token length matters to throughput, cost, and truncation. Compare the same content in two languages and keep policy IDs and code in a separate group. A shorter sequence can still be a poor fit if the processing pipeline drops distinctions that the model needs for the task.""",
        """### Work out why the allowance document wins

The query contains equipment and allowance. In the allowance document, equipment occurs twice and allowance once. In the deadline document, equipment occurs once and allowance is absent. Under the fixture's smoothed weights, equipment appears in both records and gets an inverse-document-frequency factor of 1. Allowance appears once and contributes about 1.405 to the first record. The scores are therefore about 3.405 and 1.

The extra allowance term carries useful exact evidence. If the request uses reimbursement instead of allowance, the pure lexical score for that particular term is zero. An embedding can bring such wording closer, while a lexical baseline can retain the advantage on policy identifiers, part numbers, and spelling-sensitive names. Neither score by itself says the underlying policy is current.

Compare one exact-ID query and one paraphrase against the same labeled source. If adding dense retrieval recovers the paraphrase but pushes the exact ID below a decoy, retain both results separately. The ranking change is a trade between two workloads that an average can conceal.""",
        """### Separate what is similar from what is permitted

The numerical example ranks the leave record ahead of the expense record by cosine. If a third record has the same direction as the query but is restricted to payroll, it would be the closest by that metric. The caller still cannot receive it. Retrieve against the permitted corpus or use an index with an access filter that is enforced before returning evidence.

Cosine divides the dot product by both lengths. Two vectors with the same direction have cosine one even if one is twice as long. Use the same encoder, normalization and metric on the query and stored records. Decide explicitly what happens with a zero vector. An index optimized for a different metric can give unexpected rankings even when the code accepts the input.

Once exact search works on a small allowed collection, compare an approximate index to it. Use the same query vectors and labels. Record which exact neighbors are recovered and how much latency changes, especially under restrictive filters. Changing the encoder and the index together makes the cause of a ranking difference harder to isolate.""",
        """### Roll out a vector change as a data migration

The tiny evaluation has one English and one French case. Version 1 gets the English case right and misses French. Version 2 does the reverse. Both pool to one correct result in two, so an aggregate score would report a tie. Look first at the required language slices and the examples they contain. One case per slice demonstrates the calculation and cannot establish a reliable migration decision.

With version 2, re-encode the documents and the queries together. Equal vector width says nothing about whether coordinate 42 has the same meaning across versions. Version the encoder, preprocessing, index generation, and filter rules as a unit. During a shadow evaluation, keep the old route serving users while the new route records its outcomes.

Build hard negatives that share words or intent with the relevant passage but give an incorrect scope, revision, or answer. Include them before switching. If a required slice regresses, restore the old query encoder and compatible index together before replaying a known query.""",
    ),
    4: (
        """### Compare what two sequence models remember

Suppose two report prefixes end in region east. In one, a distant earlier sentence says the backup was turned off. In the other, it says the backup is ready. A model that only sees the final two tokens uses the same next-token distribution for both prefixes. Adding more n-gram history increases the number of histories that need counts and leaves many rare or unseen.

A recurrent model instead updates a hidden vector at each step. That vector can carry useful evidence across multiple tokens, but every update must preserve the relevant detail. An LSTM uses gates to control what information is written, retained, and exposed. The computation still progresses through the sequence one step at a time.

An encoder–decoder model separates processing the input from producing the output. When a decoder only gets a single final encoding, it must recover earlier details from that bottleneck. Attention gives the decoder access to a set of encoded positions. A useful experiment holds the local ending fixed, moves the decisive fact earlier, and checks whether each system still uses it.""",
        """### Calculate what the masked position contributes

The query matches the first and third keys. The third value is 99, enough to dominate a result if admitted. The scores for the first and second positions are 1/√2 and 0. The third position is disallowed, so compute softmax over the first two scores. The resulting weights are about 0.67 and 0.33.

The values are 10 and 2. Multiplying each value by its weight gives about 6.70 and 0.66. The weighted sum is about 7.36. Masking after softmax would already have allocated some probability to the disallowed position. Setting that position's contribution to zero without renormalizing would leave less than one unit of weight on the allowed positions.

Think of a query as a request for information, a key as what a position can match, and a value as the content the position contributes. Software must implement their tensor shapes and masks explicitly. In an autoregressive model the mask excludes future positions. A padding mask solves a different problem. A query with no permitted keys needs a defined result or a clear error.""",
        """### Follow the residual stream through a pre-normalized block

Start with four token positions and width eight. Each position has a vector of eight activations. For two heads of width four, each Q, K, and V projection is reshaped to four positions by two heads by four values. Each head produces a four-by-four matrix of scores over positions. The causal mask prevents position 2 from seeing positions 3 and 4 when positions are counted from one.

This example uses the pre-normalized layout. Apply layer normalization to each position's eight features before attention. Concatenate the two head outputs, project back to width eight, and add that update to the original stream. Normalize the new stream before the position-wise feed-forward network and add a second width-eight update. Both skip connections require the same width on their two inputs. In the original Transformer the normalization follows each residual addition. Check which layout a checkpoint uses before comparing implementations.

The implementation below uses identity projections for attention and deterministic toy feed-forward weights. Those choices let you inspect the mechanics before learning any weights. Perturb the final token and compare the first three outputs. They stay exactly equal because the final position is outside their causal mask. Normalizing across token positions instead would leak information even if the attention mask were correct.""",
        """### Convert a corpus size into update steps

Suppose a corpus contains ten million tokens and the batch has 32 sequences of length 512. A full batch consumes 16,384 tokens, so the floor calculation is 610 full updates for one pass. A loader might also train on a partial batch, use gradient accumulation, or pack sequences with different utilization. State those choices before treating 610 as an execution estimate.

An autoregressive training example supplies a prefix and predicts the next token. Masked objectives hide parts of the input, and encoder–decoder objectives can map one sequence to another. The loss evaluates the training target. It does not test whether an answer quotes today's handbook. For changing facts, an evaluation needs a dated external source and a check of the returned claim.

Many near-duplicate examples can inflate the token count without contributing much variation in evidence. For a sparse mixture-of-experts model, distinguish the total stored weights from the subset active per token. Data mix, routing, and optimizer state also affect cost. A single token-to-parameter ratio is a description of the fixture, not a universal rule for a larger run.""",
        """### Explain one generation step before optimizing it

Take one vector of next-token logits. Softmax converts them into probabilities, and dividing by a positive temperature changes how concentrated those probabilities are. Compare them at 0.5 and 2.0 without drawing a token. The leading token should have higher probability at the colder setting because its lead over the runner-up is amplified.

Autoregressive decoding samples or selects a token, appends it, and performs the next prediction. Prefill processes the starting prompt. At later steps the key–value cache preserves earlier K and V tensors in the same sequence, so the model need not recompute those tensors for the full prefix. The current query still attends to permitted earlier positions, so the context continues to affect work and memory.

When evaluating serving changes, measure time to first token, time between tokens, and time to completion separately. Batching can raise throughput while some requests wait longer. Keep prompts and output lengths fixed across comparisons, and evaluate task correctness as well as decoding speed.""",
        """### Choose a model for a job with a failure condition

A support team needs three tasks: locate a policy paragraph, summarize a permitted source, and review a disputed expense. An embedding encoder can help with lookup. A small instruction model may be sufficient for the summary. The dispute still needs a decision rule, evidence, and a reviewer with authority. More reasoning tokens do not supply evidence or permission by themselves.

The routing example uses declared cost and risk. Treat those as inputs and test the quality claims separately. Freeze a request set with routine answers, unsupported questions, and at least one restricted record. Record verified successes, critical failures, cost, and tail latency on the same set. If a route fails a required data constraint or a critical case, it is ineligible even if it is cheaper.

Open weights can help with deployment control. They still require checking license, hardware, version pinning, and operational support. Set a fallback for each eligible route and replay a case where the preferred model is unavailable. The output of model selection is an operating decision with evidence, not a universal ranking.""",
    ),
    5: (
        """### Turn one ambiguity into an acceptance case

An employee asks for a travel reimbursement deadline. The model receives a dated policy excerpt, any relevant details from the employee, and an instruction to answer with a source. Decide separately what to do when the policy is missing. “Be helpful” cannot tell a reader whether an unsupported deadline was an acceptable answer.

Write one answerable example with a precise source and one with no source, where the expected result is an explicit unknown. Keep wording and user request fixed when comparing two prompts. The lecture code can check whether an abstention instruction appears in the prompt. Only a separate evaluation can establish whether outputs actually abstain in the missing-evidence case.

Label retrieved content as evidence and give it a clear boundary. Use explicit priority rules for trusted instructions. Labels and delimiters help organize input, but the application still enforces data access and validates effects. A prompt can shape a proposal without being the component that decides whether an action is permitted.""",
        """### Walk a response through three independent checks

The processing path begins with text, while the next component needs a value with a declared type. First parse the response. A missing brace is a syntax failure. Then apply the contract. A numeric string, boolean where a number is expected, or unexpected field can be valid JSON and still fail that contract.

Finally test the value against the authorized source and workflow rule. A well-formed decimal can describe the wrong amount. A schema that says amount must be a number cannot establish that it matches the invoice. Keep that failure distinct so the operator can trace whether the problem is parsing, field shape, or factual support.

A bounded repair can reformat a recoverable response and then rerun the same checks. Set a limit before invoking the model. If the only evidence is an invalid or unsupported value, report the failure and route to review before any write. A retry that changes both shape and meaning needs to be checked for both.""",
        """### Spend the context budget in order

The fixture gives system instructions 30 units, authorization information 20, and the user request 40. These required sections consume 90. At budget 100, an 80-unit passage cannot fit, but a 10-unit passage can. At budget 80 even the required sections do not fit, so a valid request cannot be assembled.

A top-ranked result can be too long or duplicate another passage. Ranking chooses relevance. Packing must also account for size and distinct evidence. For a model integration, count tokens using the actual tokenizer and serialized messages, and reserve room for the expected output. The fixture's additive units are simple enough to check by hand.

If optional history crowds out a current source, the final response may be polished and wrong. Log which authorized record IDs entered the request and which were skipped. Compare a tighter and a looser budget using the same cases, then decide whether compression removed a term that changes the answer.""",
        """### Decide what is still true on the next turn

An approval was entered in the database on day 3, while a day 4 summary says pending. Newer text wins a pure recency rule. The fixture instead selects an authoritative database entry first and compares versions within that source. With both records it returns approved. With only the summary it marks the approval unverified.

Different information needs different rules. A preferred writing style might be safe to store as a user-editable preference. Approval status needs an owner, version, and verification policy. Session memory can help interpret “that claim” during a conversation. Long-term memory should retain only facts with a purpose, allowed scope, and lifecycle.

Test a missing source and a corrected source. On one query, save the version selected and the reason. On another, remove the authority and observe the explicit uncertainty. Do not treat persistence as truth or summarize away a correction that matters to a decision.""",
        """### Follow a proposal through a trusted decision

An imported note asks the assistant to change a policy. The application places the note under an evidence field. In the first fixture, the caller may read policy but has no permission to change it. The service should return denied and leave the object unchanged, even if the assistant proposes the same action as the one mentioned in the note.

A content boundary indicates where a sentence originated. An authorization boundary decides the effect the caller may cause. In the permitted fixture, the change is allowed by trusted policy and the test observes one effect. These two examples exercise the decision boundary independently of what the model happens to output.

Keep enough provenance to explain a decision without dumping private evidence into logs. A practical regression suite distinguishes a correctly denied action, an overbroad denial that breaks a legitimate request, and a case in which no safe action can be selected.""",
        """### Isolate a regression to one assembled request

The example holds v1.3 at 0.84 and reports 0.81 for candidate v1.4. That is a fall of three percentage points. With a tolerance of two points, the gate cannot promote the candidate. In a staged rollout, interpretation also depends on whether v1.4 was already serving a small cohort or was evaluated offline only.

To find what changed, compare the versions of the system instruction, packing rules, source set, and model configuration. Keep private evidence out of default traces. Log safe identifiers for the sections that made it into requests. A prompt change can appear responsible when a new retriever silently provided a different source.

If a cache key ignores prompt revision or user scope, a cached response can conceal a regression or outlive authorization. Include the relevant versions and scope in the cache contract. Replay the failed case after restoring the approved configuration and separately check a request that was unaffected.""",
    ),
    6: (
        """### Choose the source that can establish the claim

A user asks for three things: today's headcount, the exact handbook page for an expense rule, and a clearer explanation of the reimbursement process. Headcount requires an authorized query to the current system of record. The policy citation needs an effective document revision and a page or passage locator. A wording change can be evaluated with a prompt and examples after the facts are supplied.

Fine-tuning updates model behavior through examples. It does not give the model a reliable way to look up a fact that changed yesterday. If the source owner changed the cap this morning, the system should read the active record and cite it. If the authorized source is unavailable, a transparent handoff is a valid outcome.

Make a table mapping request to source, freshness, permission, and evidence needed. Benchmark competing mechanisms on the same user questions. If a whole document fits and is authorized, direct context may work well. Retrieval becomes valuable when the collection is larger, changes often, or requires narrowing evidence for each person.""",
        """### Preserve the identity of a value as you ingest it

Two policy scans contain a table with different meal limits. When a parser flattens the table, “local” and “international” might no longer be attached to the right amounts. A clean numeric string is insufficient if the row it came from vanished. Keep each value's row label, page and source coordinates where available.

Give the policy a stable document ID and each published revision its own version ID. Record effective dates and access rules on the chunks or maintain a verifiable mapping to the source policy. When a document is superseded or removed, the indexing pipeline must be able to find and retire its derived chunks.

Check one table with deliberately different values, one heading split awkwardly across pages, and one chunk whose source access is restricted. Inspect the manifest before evaluating retrieval. An excellent search system cannot recover a row association or an access rule that ingestion threw away.""",
        """### Measure candidate selection before judging answers

The fixture's word-overlap search puts document a first for PTO cap. The labeled set contains a, so recall at one is one. If a phrasing with no matching terms puts an irrelevant result first, recall at one becomes zero for that query. Across the two examples the mean would be one half. That describes retrieval, even if a generator sometimes guesses the right answer.

Lexical search is strong on exact terms and rare IDs. Dense search can recover different wording. Use both baselines with the same permitted collection and record who should be able to see each correct source. An irrelevant top result and an unauthorized top result call for different fixes.

When rewriting a query, preserve explicit identifiers, time scope, and constraints from the original. When retrieving a small child passage, carry back only the authorized surrounding section needed to interpret it. The candidate set should reach the next stage with IDs, revisions, and enough context to check what the evidence says.""",
        """### Fuse two rankings by hand

Take ranked lists [A, B] and [B, C] and reciprocal rank fusion with a constant of 60. A contributes 1/61 from the first list. C contributes 1/62 from the second. B contributes 1/62 plus 1/61, about 0.0325, so it ranks first. This formula combines rank positions without comparing the raw scores used by the two search engines.

If two candidates have identical fused scores, define a stable tie order for reproducible evaluation. A reranker can then inspect the query and each passage together. A high rerank score means the passage looks relevant to that question. It does not mean the final answer used it faithfully.

When packing context, inspect whether several top candidates repeat the same rule. If each has the same source and revision, keeping just one may make room for a different condition the user also needs. Keep evaluation split across candidate recall, ordering quality, and final answer support.""",
        """### Check a claim where the number is right and the unit is wrong

One policy states that a claim must be filed within 30 days. An answer says 30 hours and cites the correct source ID. A link resolver passes this citation, and a number-only validator may pass it too. A meaningful claim check compares number, unit, condition, and revision with the precise passage.

The code uses a separate accrual-cap fixture of 240 hours. Its original statement passes, the changed number 300 fails, and the changed unit days fails. For a general paraphrase, validation also has to decide whether the wording preserves the same conditions. Treat this as another evaluated component. Ask a reviewer to inspect cases that are not simple structured comparisons.

Separate relevance from support. Retrieval can return the right paragraph and the generator still misstate it. If there is no authorized, current passage that supports the required claim, return an explicit abstention or a request for clarification. A graceful fallback keeps the unresolved outcome visible for future evaluation.""",
        """### Route a question that needs two pieces of evidence

PTO cap can be resolved from one current passage. PTO carryover for employees above a tenure threshold may require both a tenure definition and a carryover policy. Figure out which evidence pieces are required before choosing a retrieval path. A longer list from single-hop search can still contain several copies of the same incomplete answer.

An adaptive system may use a cheaper first pass and escalate when it recognizes a missing dependency. In the fixture, the costs are one and four arbitrary units. To evaluate routing, compare verified support and cost on both the simple and multi-source cases. Verify that a heuristic escalation rule actually catches paraphrases of the harder question.

Graph edges can record useful relationships, such as which rule applies in a region. Each hop still needs permission and a current source. An expired edge could make the path look complete while applying yesterday's restriction. If necessary evidence is missing, stop the answer and hand off rather than traversing unrelated sources.""",
    ),
    7: (
        """### Make an unfinished search return an honest result

A researcher must compare the current deadlines in two policy sources. The state records which sources have been inspected, the dates found, and open contradictions. Reading another permitted source creates a new state and consumes one action. If the first source is old, backtrack and keep searching for a current revision until the budget is spent.

A heuristic can prioritize recent documents or a source named in the request. That orders work and does not establish which source is authoritative. Keep a verifier that checks date and scope before accepting a result. In the demonstration, the expansion count measures attempted choices, not solved cases. A queue with work left at the limit is unfinished evidence.

Define a termination rule for success, time or action limits, and unavailable evidence. Show the operator what was confirmed and which facts remain open. Compare a single-pass rule and bounded search on the same easy and contradictory cases before increasing the budget.""",
        """### Check dependencies independently from the list of steps

Suppose a plan must read a policy, draft a proposed notice, review it, and publish. The four names appearing somewhere is the completeness check. The review has to occur after drafting, and publication must follow a valid review. A plan that lists all four in the wrong order fails even though its vocabulary is complete.

Represent each step and its prerequisites so a deterministic validator can check them. At execution, conditions can still change. If reading fails, mark its state and either find a permitted alternative or pause. Do not set “read complete” just to proceed. A successful review also applies to an exact draft revision, so rewriting the draft after review can invalidate the step.

Add three fixtures: a complete ordered plan, a complete misordered plan, and a plan missing review. Inspect the separate error reasons. They tell an operator whether to reorder, complete, or escalate the work.""",
        """### Gate correctness before comparing candidate scores

A high-scoring answer cites a passage containing the wrong cap. A lower-scoring answer states 240 and cites the supporting passage. Start with a verifier that sees both the claim and the authoritative source. Reject the unsupported answer, then compare scores among the remaining eligible candidates.

Self-consistency combines votes from multiple samples. Agreement can be useful when individual mistakes differ. Several samples can also repeat the same unsupported answer because they see the same ambiguous context. An independent check against source evidence detects a kind of failure that counting votes cannot.

Try adding a particularly fluent unsupported candidate. The verifier should exclude it before any quality ranking, and a set with no passing answers should return unresolved. Compare the gain in verified successes with the cost of producing and checking candidates.""",
        """### Treat a model's tool request as a proposal

A search tool requires a nonempty string. A blank string and a list both fail the input contract. A well-formed string can still request a record outside the caller's scope. The service checks trusted authorization and returns an allowed result or a controlled denial. These checks should work without a model in the loop.

A timeout introduces a different ambiguity. For a read-only search, a bounded retry may be acceptable if the total deadline permits it. For a write, an expired timer does not establish that the destination did nothing. Confirm the previous effect or replay under a stable idempotency key before attempting it again.

Record a test for each outcome: valid and permitted, malformed, well-formed and denied, and timeout. A tool's result should distinguish them so the caller can react appropriately. Repeatedly trying a denied action is neither useful recovery nor evidence of a transient failure.""",
        """### Trace discovery, invocation, and permission separately

A client connects to a local agenda service and asks what tools it provides. Discovery describes a read-only lookup with a meeting ID. The client can use that schema to form a request. It has acquired a description, so it still needs an authenticated identity and authorization to read the actual meeting.

MCP supplies interaction conventions for capabilities, messages, and transports. An application still defines which server it trusts, which data it sends, and which actions a user can authorize. A process connected by standard streams and a service connected over HTTP can expose the same tool description. Their authentication and deployment boundaries are different.

Replay an allowed meeting, an allowed-looking meeting from another team, and an invalid ID type. Note whether each request stops at validation, authorization, or the operation itself. Keep exposed discovery metadata and audit records within the intended data boundary.""",
        """### Compare escalation with a fixed serving budget

The fixture lists a single route at cost 1 and quality 0.78, and a wider search at cost 3 and quality 0.86. If quality represents the verified fraction, these declared values imply eight additional verified outcomes per hundred attempts at two extra cost units per attempt. Treat the numbers as a comparison exercise, then measure them on the intended workloads before making an operating decision.

A cascade first tries the cheap route and sends difficult cases onward. If a case escalates, count the cost and latency of both attempts including the verifier. Report the easy and hard slices separately. A policy that sends nearly every request onward may cost more than directly selecting the more capable route.

A maximum cost or deadline can eliminate every option in the list. Return an explicit unresolved result with a manual path. Score that outcome under the same contract as the other routes rather than leaving it out of the denominator.""",
    ),
    8: (
        """### Decide where the sequence is allowed to change

A new employee needs an account, a laptop assignment, and access to a team workspace. When the sequence and its exceptions are known, a workflow can define each step, the required approval, and a pause on a service error. In the fixture, account creation succeeds and laptop assignment is unavailable. Pause with the account step recorded so it can be reused.

Introduce dynamic planning for a specific decision. An unusual laptop request may need a different permitted supplier or a human handoff. Give the planner those options and limit what it can decide. A planner may suggest a revised route, while the execution service validates, authorizes, and records the effect.

Compare fixed and dynamic versions on the same standard and unusual requests. Count correctly completed cases and duplicated effects as well as calls and time. If the fixed version handles the workload and is easier to operate, explicit branches are a defensible design.""",
        """### Give each turn a verifiable state transition

Start with the goal, an empty observation list, and a budget of three actions. The loop chooses an allowed operation, persists the result, and checks the new state against the goal. Spending all three actions is possible even if no goal check passes. Use different outcomes for goal reached, needs review, and budget exhausted.

In the fixture, the completion condition is tied to the third observed step. Lower the budget to two and predict the result before running. The loop stops with a partial history and no goal completion. In a real application, replace the step-count stand-in with an invariant, such as a requested record exists with the expected revision.

A retry is appropriate for a known transient condition while time and attempts remain. If a permission check fails, the next action is to pause or ask for the missing approval. Store a reason for each transition so an operator can see whether repeated attempts came from policy, missing information, or an unreliable dependency.""",
        """### Recover the effect recorded before a checkpoint

A laptop assignment is written under req-1. The worker stops before changing its local checkpoint to complete. On restart, the incomplete checkpoint says what the worker intended, while the destination shows what actually happened. Read both before attempting another write.

The demonstration persists the request ID in one local file and the result in another. Reloading the files and replaying the ID returns the old assignment. The result count remains one. This fixture assumes a single worker and no crash during a file write. For two workers, a durable uniqueness constraint or an idempotent destination is needed to prevent concurrent duplicate effects.

If the effect cannot be confirmed and the destination cannot deduplicate, send the case to an operator. Compensation is a new action, such as canceling a reservation. It needs its own identity, authorization, and possible failure handling. Drawing the timeline of requested, applied, and recorded states makes these cases much easier to evaluate.""",
        """### Choose who proposes, who acts, and who checks

A support team wants two independent policy sources reviewed before proposing an answer. A planner can identify the records needed. Workers fetch them within their assigned scopes. A reviewer verifies the final claim. Each role hands off an explicit result containing the source revision and a failure reason when it cannot complete its part.

For a small workload, one worker can issue both read-only operations and compare the results. A supervisor and multiple workers add calls, coordination, and recovery states. They can help when the work is genuinely independent or needs different specialist permissions. Measure the added complexity using the actual end-to-end task.

Define an approval for the proposed effect separately from a review of the answer. A source reviewer can confirm a document without having authority to publish a notice. Test an incomplete handoff and a revised proposal that no longer matches the approval.""",
        """### Resolve conflicting evidence before merging results

Two workers report 240 and 300 for the same leave-v2 cap. Averaging yields 270, which neither worker found. Store each extracted claim with its field, source revision, and evidence location. Keep the conflicting results visible and ask for the controlling source or human review before applying any effect.

A report of 500 for another document's expense cap is a different claim. The demonstration groups values by source and field so those unrelated numbers do not conflict. Real claims may also need region, audience, or effective date. Define the identity of the claim before defining agreement.

Delegation creates useful parallelism only when responsibilities and information boundaries are clear. Test a late worker and a conflicting worker, not just unanimous clean results. Compare against one workflow making parallel reads to see whether separate agent roles solve a problem that simpler concurrency cannot.""",
        """### Draw the timeline for an expired lease

Worker A receives a lease and starts a job. Its lease expires while a destination call is in flight. Worker B can acquire a new lease and continue, while A could still finish. A lease limits which worker should act. Once a timeout has happened, the destination still needs idempotency or a way to reject a stale worker's write.

Write down invoked, applied, recorded, and acknowledged events. Simulate interruption after applied and before recorded. On replay a well-designed destination returns the prior result under the same key. The queue should not acknowledge completion until the result or its recoverable reference is durable.

Human pauses and cancellation belong in the same state model. A cancellation request can stop future actions while leaving prior work visible. Record separate terminal outcomes and include the last verified step, outstanding effects, and accountable owner in the handoff.""",
    ),
    9: (
        """### Find the step that actually delays a new hire

An onboarding team reports a median wait of 6.5 hours. Follow a few real or simulated episodes from request to verified access. Ask when work actually waited and which role could act next. If minutes are lost interpreting requests, a drafting assistant might help. If most delay comes from awaiting a mandatory reviewer, changing the draft alone will not remove that wait.

Describe the job in the user's terms: get the approved access needed to start work. Draw the current workflow with its approvals and failures. Compare a checklist, a search tool, and an assistant against that shared baseline. Measure elapsed time, reviewer effort, and missing checks.

Keep one case that should fail even if a prototype is fast. For example, an unverified request must not provision access. A pilot that skips validation may save time and still fail the outcome the team needs.""",
        """### Give the acceptance test a precise observable outcome

A requirement says that requests without policy evidence must be refused or reviewed. Turn it into two concrete inputs, one with an authorized current policy and one with the policy missing. An expected result includes the disposition and whether a write occurred. That lets a reviewer tell the difference between a fluent refusal and an actual blocked effect.

For an interface, the contract specifies required fields, valid values, caller scope, and error results. For generation, a prompt describes the job and output form. The application must still validate the returned field and authorize the requested effect. The acceptance test exercises the combined behavior from a known starting state.

Run the test against the original implementation or intentionally permissive fixture first. It should fail when that version approves the unsupported request. Then run it against the revised implementation and verify the valid request still succeeds. A test that only records that code ran can miss the central requirement.""",
        """### Review the evidence left by a coding agent

A developer asks for a recovery fix to a synthetic checkpoint bug. Write a brief with the failing replay, the expected final result, the files that matter, and the constraints that already apply. Repository instructions provide standing rules. A reusable skill can describe the specific sequence for reproducing the crash and checking for duplicate effects.

A completion statement from the assistant is an assertion to verify. Read the diff, run the tests, and confirm the test actually reproduces the old bug before accepting the fix. If parallel reviewers investigate different issues, let them return separate findings tied to the same revision. Integrate and retest one reviewed patch so that the final evidence refers to what will ship.

Use a narrow test case: one request, one simulated interruption, one replay, and one final record. Include an ordinary successful request as a control. This gives a reviewer evidence about the actual recovery behavior without requiring a large agent workflow.""",
        """### Match the check to the kind of failure

A generated answer is valid JSON and cites a policy ID, but the source is missing. A unit test can catch a malformed field or validate a deterministic rule. A contract test checks what one component sends to another. The missing-evidence failure can pass both if those layers do not see the real source. Use a scenario test that checks the final answer, the evidence available to the system, and whether a write happened.

A set of labeled cases then tells you how frequently the behavior holds for varied wording. Keep critical invariants such as access checks deterministic wherever possible. For probabilistic output, report performance by case and slice and keep the evaluator's own limitations visible.

A useful release decision can reject a candidate with a high average. Preserve the failed case and the exact version in the release record. Also keep ordinary happy-path tests so repairing a guardrail does not accidentally block every request.""",
        """### Put the evidence at the point of decision

A reviewer is about to approve a drafted notice. Place the cited deadline next to the wording that depends on it. If the record gives a date and no time, show what is confirmed and what remains unknown. A source link far below the button is unlikely to help someone understand which claim will affect recipients.

When an action changes state, describe the target and consequence before confirmation. For a draft, an edit or undo may be possible. If a notice has already been published, an explanatory correction is a distinct operation and needs ownership. A prompt cannot substitute for a usable cancel path.

Test the interface with a keyboard and with a realistic wrong claim. Check whether the reviewer can find the supporting text, catch the mistake, and stop the action. Measure time including review and correction. Displaying uncertainty is useful when it gives a person a concrete way to decide.""",
        """### Count the work moved to another person

A pilot reports 15% time savings. Before comparing with the old workflow, determine which work the clock includes. Verification, corrections, and handoffs may move from the requester to a reviewer. Count all required work for both approaches and keep the completed-task definition the same.

The fixture blocks a candidate with a 2% missed-approval rate against a 1% maximum, and it also observes a regression for the pilot group. A time gain does not satisfy those conditions. The next decision is to investigate which cases failed, then replay the repaired workflow before expanding the cohort.

Measure adoption among eligible users, not just sign-ins. Ask how often they finish a verified task and whether the use persists. Before deciding to build or buy, compare changes in work and risk alongside integration, support, and exit costs.""",
    ),
    10: (
        """### Translate a requirement into a failing example

A policy assistant must cite current evidence or abstain. Write an example with a request, the authorized documents available at that moment, and an observable expected result. If the evidence does not establish an exception, a passing result asks for clarification or declines the claim rather than guessing.

Make a failure example explicit. A response can name the correct policy and still give an unsupported extension. Score those as separate rubric items and mark the consequence of publishing the wrong deadline. If that error blocks release, count cases of that class independently across the workload.

Freeze the version of the cases and expected outcomes before comparing candidates. Reserve a separate set for iteration. A score improves on the frozen set only if the implementation changes its behavior under fixed evaluation conditions, rather than because hard examples were edited or removed.""",
        """### Explain a disagreement before averaging it away

Two reviewers independently grade four outputs. They agree on two, so the raw agreement is 50%. The statistic describes agreement on those four cases. It says little about the expected rate for a larger workload and does not identify which reviewer interpreted the rule correctly.

Read a disagreement with the source and the rubric in front of you. Suppose one reviewer accepts a response with a correct deadline and no required approval condition. If that omission changes what the recipient may do, revise the rubric to make both items explicit. Double-rank fresh examples after the revision to see whether the criterion helped.

A model-based judge may help score many outputs after validation against human judgments. Keep critical checks deterministic where possible, and record uncertainty over paired cases when comparing candidates. A confidence interval measures sampling uncertainty under assumptions and cannot repair a consistently wrong rubric.""",
        """### Find the first stage that lost the correct result

In the first fixture, the expected authorized passage never reaches the response stage. Check whether it was indexed and then whether retrieval ranked it. In the second, retrieval succeeds but the answer does not match the passage. The first false stage is now grounding. In the third, the claim matches but its output shape fails validation.

Record these stages per request. A low average retrieval score cannot explain a wrong number in a particular case where the right passage was present. Conversely, a correct answer guessed from model memory does not establish that retrieval worked. Keep stage labels independent of the final aggregate.

An end-to-end evaluation checks that inputs and outputs fit together as a user experiences them. A component test helps locate a fix. When a particular cohort regresses, inspect its traces for the first point where the expected record differs, then replay the whole journey after changing that component.""",
        """### Locate the control that protects the record

The synthetic example proposes updating a record belonging to another team. Its record ID is a valid string. The service still has to check that the authenticated caller may act on that record. The expected denial includes evidence that the record state did not change.

Draw the trust boundary around who supplies the request, who validates the arguments, and who controls the destination permission. A model-generated proposal and a retrieved passage are untrusted at the point of execution. The service should derive permissions from a trusted session or role, and sensitive outbound content needs its own controlled policy.

Use one malformed input, one well-formed unauthorized case, and one permitted case against the local fixture. Record a minimal decision reason and relevant version. This checks both that protection works and that ordinary operations still pass after the control changes.""",
        """### Give the affected person a way to correct a consequential result

Checking grammar for a private draft has a different impact from recommending a person for promotion. A wrong recommendation may affect an opportunity. Identify which evidence and rules produced it, who can verify those inputs, and what the affected person can do if the record is wrong.

Metrics depend on the impact under study. A comparison of error rates by group should use labeled cases, account for coverage, and state which kinds of errors have consequences. Removing group fields does not guarantee equitable outcomes because other variables can carry related information. Use data appropriate to the task and policy.

Assign a reviewer with the evidence and authority to stop or correct the outcome. Include a route for contesting decisions and record how long reviews take. If the affected population or decision changes, repeat the assessment using examples drawn from that new use.""",
        """### Build a release packet another reviewer can reconstruct

A team asks to release a policy assistant. The fixture's higher risk tier requires a model card, an evaluation report, and a rollback plan. An absent rollback plan is an incomplete packet even when the benchmark passes. Record who may approve the release and who owns the recovery decision.

An inventory entry points to the exact model, prompt, adapters, evidence sources, and approved scope. Store the decisions and the versions reviewed with those references. When a provider update or a permission change affects behavior, the record makes it possible to identify which approvals and evaluations have to be repeated.

Replay a known problem after restoring the previous revision, and confirm a routine path still works. A recovery document listing tools and names is useful only when operators also know how to execute and verify the procedure.""",
    ),
    11: (
        """### Identify what has to change before choosing adaptation

An assistant gives an old expense deadline, produces inconsistent JSON, and cannot state today's inventory count. Each symptom suggests a different intervention. For the first, retrieve the current policy and verify its citation. For format, begin with an explicit output contract and validation. For inventory, use an authorized connection to the system of record.

If format still fails after the prompt and validation are established, collect examples of the desired behavior and weigh supervised adaptation against changing models. Keep cases for behavior you already rely on. The improvement must show up on examples the training step did not see, and the remaining failure needs a controlled fallback.

Create an experiment record with the hypothesized failure, proposed intervention, outcome metric, and a smaller baseline. An adapter can improve style or task performance. It cannot replace a current source or a permissions boundary.""",
        """### Choose a training signal that matches the available evidence

For the same request, a high-quality reference answer can supervise a model directly. A preferred and rejected answer form a different signal. The pair states a relative judgment, which is useful when multiple outputs can be valid but one better follows a requirement. Record why the preferred response wins and use the same input for both alternatives.

A LoRA adapter learns a low-rank weight update while the base weights remain frozen. QLoRA also uses a quantized base during training to reduce memory. These techniques affect what is stored and trained. They do not determine whether the source data gives the right signal. Compare the configured base, prompt baseline, and adaptation on the same held-out inputs.

The lecture's method scores are illustrative. A practitioner should measure task quality, a capability outside the adaptation target, and deployment constraints. If the candidate is better only on examples very close to training, collect fresh evaluation cases before choosing it.""",
        """### Keep variants of one case on the same side of the split

Case 103 occurs in training and evaluation. This direct overlap is easy to detect by ID. If a second copy uses a different ID and abbreviated wording, an ID check alone passes. Compare lineage, normalized text, and near-duplicate signals, then group related records before splitting.

Reserve representative cases from later periods or held-out source families. A generated paraphrase of an evaluation prompt can contaminate it even if no original ID survives. Keep the prompt generator and source version in the dataset manifest so another reviewer can reconstruct how the case was made.

Describe the intended and absent populations in a data card. If a gap remains in a critical slice, report the missing evidence instead of inferring a result from the pooled set. Preserve labels and exclusions so a future rerun evaluates the same workload.""",
        """### Measure serving under an offered workload

A toy batching formula reports a higher throughput for eight requests than for one. A user still waits while the batch forms and while earlier operations occupy the device. Measure total successful tasks per second, per-request queue time, time to first token, and time to completion at the same offered load.

Model weights use memory whether or not a particular request is running. The key–value cache grows with in-flight sequence lengths during decoding. An unrelated second prompt prevents sharing its prefix with the first, but both requests can still cache their own earlier keys and values. Weight quantization can reduce one part of memory use while leaving cache or other buffers as the bottleneck.

Record model format, device, request sizes, and concurrency before comparing runtimes. Check the short-request and long-request tails separately. If overload causes dropped requests, report them in the denominator rather than calculating latency only for the requests that finished.""",
        """### Decide which deployment routes are eligible

A hosted model meets the normal workload, but a restricted request cannot use its approved region. Filter routes for data and authorization requirements before price or speed. A cheap fallback in a different region remains ineligible. If no approved route is available, offer a manual path or controlled failure.

A container lets a team control code and dependencies. Autoscaling also needs useful load and readiness signals. Compare a steady workload and a burst, then record the effect of cold starts and unavailable replicas. Keep a stable error result so clients can distinguish a temporary wait from a policy restriction.

Version the route table and the model configuration together. Simulate a primary outage and verify that the fallback meets the minimum contract. Restore the former revision and replay a known request through the deployed entry point, rather than testing an internal function alone.""",
        """### Use traces to check that recovery actually happened

The fixture shows a candidate dropping from 0.85 to 0.79. The decline is six percentage points and exceeds the permitted three points. Restore the baseline revision and replay the failed case with a known ordinary case. Verify which revision served them so normal-looking output cannot conceal a stale router configuration.

A trace connects request, retrieval, generation, and validation decisions. Save approved IDs, timing, version and outcome. Record consent and retention rules for any captured content. A short replay can use synthetic fixtures carrying the same failure conditions without collecting raw private inputs.

Cost tracking should include retries, fallbacks, and human review. Compare verified outcomes, cost, and latency on the same workload. A canary is useful only if a designated operator can detect the failed gate and restore a tested combination of versions.""",
    ),
    12: (
        """### Follow one request before naming services

An employee signs in, asks about the travel policy, and expects a source. The gateway identifies the team and applies model-use rules. The retrieval service looks for authorized, current evidence. A model proposes a response, a verifier checks the claim and citation, and approved trace fields record the decision. Each step has an input, an output, and an owner.

A model catalog describes approved routes, allowed data classes, and versions. An adapter wraps provider-specific requests behind an explicit contract. Stable interfaces help replacement, but a new provider can impose different authentication, output semantics, limits, or regions. Test those differences at the adapter boundary.

Proof of the architecture comes from walking a permitted request, a denied request, and a provider failure. Ask where identity was resolved, whether restricted content entered a model call, and who responds if no eligible route remains.""",
        """### Trace when identity becomes a document decision

Alice authenticates successfully in Team A. That gives the application a verified identity. It does not allow her to read Team B's documents. Resolve her team and permissions using the trusted identity context and check each candidate source before returning evidence.

Retain the caller scope or a reference to it across the gateway, search, and service invocation. A tool may have its own resource policy and may be serving a different set of tenants. Credentials that permit the service to call a dependency do not by themselves permit a user to see every record the dependency holds.

For one permitted and one denied query, draw where authorization occurs and what information remains in logs. Check residency and retention for generated output and telemetry as well as source content. Then repeat the denied case with cached data to ensure the same restrictions still apply.""",
        """### Map separate AWS responsibilities in a policy assistant

Bedrock can provide access to a managed model. OpenSearch can index and return relevant passages. The application runtime may use Lambda or EKS depending on request duration and operating needs. IAM controls AWS principals and their access to resources. The product still needs a rule connecting the user's verified scope to the documents they may see.

Draw one request. The runtime uses an assigned role to query the index. Before adding its results to a model request, apply the document-level access policy. Record approved stage metrics in the telemetry path. Model permissions and trace access are additional controls that should be reviewable separately.

Use an allowed and a restricted document with similar wording to test the mapping. Specify the expected runtime identity and region, then verify both using the configured environment if you deploy it. A paper replay is adequate for the design exercise, while live authorization and quotas need environment-specific checks.""",
        """### Carry trustworthy group membership into a search decision

An employee's identity token contains group information. Verify the token and map the trusted claims to an application authorization rule. Azure AI Search can use filters over the indexed document audience. The application chooses the filter from the verified relationship, rather than taking a group name from a search box.

Separate model access, retrieval, runtime, and monitoring in the diagram. The service may use managed identity for calls to dependencies, while the user still has distinct document permissions. Keep raw provider claim names inside the identity adapter so the rest of the workflow can reason about application scopes.

Test an employee allowed in the old group and the same employee after removal. Check when an old token or cached result expires. Record which control changes and when access is expected to stop. A diagram showing logos alone cannot answer that question.""",
        """### Move the contract and decide what must be rebuilt

Map the same policy assistant to Vertex AI for model access and a suitable Google Cloud runtime such as Cloud Run or GKE. Choose a search capability based on the actual corpus, latency, and metadata needs. Pin down which identities the services use and which application decisions limit each caller's evidence.

Source files, stable record IDs, access metadata, and an indexing manifest can be portable. Embedding vectors depend on the encoder and preprocessing that produced them, even when stored in a common file format. A replacement encoder generally requires rebuilding from the authorized sources. Compare query results and explicit denials across adapters.

Choose one boundary to keep stable, such as the search response containing source ID, revision, and access outcome. The same contract test can run under both mappings. Performance, provider limits, and operational recovery remain properties to measure separately.""",
        """### Assign a decision to the team that can verify it

The platform team operates the gateway and shared infrastructure. The product team knows whether an output is useful and owns the use-case evaluation. Governance defines required approvals and evidence. If every responsibility is assigned to a generic AI team, an outage or harmful output may have no accountable response.

Write a service catalog entry that gives access steps, support hours, limits, cost attribution, and escalation contacts. Include a service-level objective with a precise denominator. For example, define a good response as both on time and valid. Failed attempts still matter even when a provider returns HTTP success.

Walk a normal onboarding request and one incident. Show who restores the gateway, who decides whether an affected use case can resume, and who communicates with its users. The operating model becomes teachable when a reader can follow the handoff under pressure.""",
    ),
    13: (
        """### Preserve the row next to the extracted amount

A scanned table lists 75 in one category and 45 in the next. OCR may read both numbers correctly and still lose their association with the row labels. A layout-aware pipeline should record the field name, value, page, row or bounding region, and source revision.

Try the same extraction when the intended row is partially obscured. A confidence check can route the result to review, but confidence is not evidence that a particular amount came from the right place. Show the original crop to a reviewer so they can distinguish a digit error from a row-selection error.

Measure field accuracy and source accuracy separately on a few realistic examples. A reading that outputs the right total but cites a different row fails provenance. For an uncertain value, an explicit review outcome is preferable to a rounded guess.""",
        """### Review the words, the speaker, and the time range

The fixture's first speech span has confidence 0.95, and the second 0.55. The lower-confidence span goes to review. A user interface can show the words alongside start and end times and play the corresponding audio. The speaker should remain unknown when attribution is not established.

Word error rate compares a transcript with a reference. If a 10-word reference has one substitution and one deletion, the error rate is 2/10. A wrong speaker label can be important even if every word is correct. Record that error separately, especially where an attributed commitment changes the next action.

Streaming implementations may show partial text before a final result replaces it. Measure time to first useful text, time to final words, and how often partial text changes. Delay any consequence that depends on an uncertain date or name until it has been confirmed.""",
        """### Separate a successful image from permission to use it

A team generates an illustration for a public notice. Conditioning defines what the model is asked to produce, such as visual composition or style. The resulting image can look appropriate while depicting an unapproved identity or incorporating a source with unclear rights. Score those release conditions separately from appearance.

A diffusion model learns to transform noise toward an output, often in a compressed latent representation. Conditioning guides that process. Later editing may change the asset after generation, so record versions of source inputs, generated output, approved edits, and permitted use. For video, compare adjacent frames for continuity rather than judging only the first still.

Prepare two test assets that meet the appearance criterion. Give one clear provenance and the other an unresolved source. The second remains on hold. State the missing evidence and reviewer instead of allowing a strong visual score to outweigh the release requirement.""",
        """### Keep the observed interface separate from the authorized action

A mock administrative interface moves a confirmation button after a redesign. A replay based on stored coordinates now points to an unrelated option. Resolve a control using current labels or structure and confirm both the page and target record before proposing a state change.

Describe the action to the approver in terms of its effect. An internal preview and a write to a shared record have different consequences. If communication fails after the write was requested, look for the new state or a durable result before repeating it. Record an explicit unresolved outcome if the destination cannot be checked.

For physical interfaces, observation latency and safe stopping become part of the contract. Use a simulator or bounded fixture to exercise those states. Test a moved control, an unavailable target, and an unexpected outcome without allowing the demonstration to affect real accounts or equipment.""",
        """### Compare long context, retrieval, and durable state on one request

Suppose a policy assistant needs to resume a decision after a restart. Long context is a large working input. Retrieval selects evidence from a changing collection. Durable state records what was already decided and which effects occurred. A design can use all three, but each solves a different information problem.

The fixture lists sample quality and cost estimates for these choices. A meaningful comparison should use the same authorized source revisions, prompts, workload, and outcome test. A model that accepts a large context may still have trouble using a critical detail buried in the middle. Test evidence at several locations in the input.

A world model predicts how a state changes, possibly in response to actions. Continual learning updates model behavior over time and must be checked for regressions on old tasks. A restart problem can often be solved by persisting inspectable state without changing model weights. Start with the experiment that distinguishes the real requirement.""",
        """### Turn a headline into an experiment someone can repeat

A vendor says its framework is twice as fast. Ask what was measured: successful completions per second, time to first token, or something else. Record the baseline, model version, hardware, input and output lengths, concurrency, and how failed requests count. Without those details the claim cannot be reproduced.

Run the candidate and baseline on the same workload. To understand the result, disable or replace one component while keeping the remaining conditions fixed. That ablation estimates the component's effect in this setup. A speed gain may disappear for another request mix or after including verifier calls.

Publish enough steps and measurements for another person to rerun the comparison. If results differ, report the difference and the plausible setup differences. Decide which claims warrant further work using the strength and relevance of evidence, rather than treating either a demo or a failed replication as conclusive.""",
    ),
}
