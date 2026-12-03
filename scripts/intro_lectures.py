"""Introductory worked explanations and reusable lecture figures."""

FIGURES = {
    ("ai-literacy", 1): ("literacy-01.png", "One school closure produces three jobs. The rule emits a flag, the predictor estimates demand, and the generator writes text a person still has to check."),
    ("ai-literacy", 2): ("literacy-02.png", "The teacher confirms a 9 a.m. update. The draft changes the event to a reopening. The time stays the same, but the action a parent would take changes."),
    ("ai-literacy", 3): ("literacy-03.png", "Both tasks can take five minutes to review. A corrected agenda is easy to replace. A payment can be harder to reverse."),
    ("ai-literacy", 4): ("literacy-04.png", "The event time, location, and audience are enough to draft this notice. The roster and contact details stay with the school."),
    (1, 1): ("foundations-01.png", "Both reports contain the word outage. The second says there is no outage. Follow the word into the representation to see where the meaning disappears."),
    (1, 2): ("foundations-02.png", "The keyword rule is wrong on both examples. The verified passenger field changes the decision, provided someone can establish that field reliably."),
    (1, 3): ("foundations-03.png", "Gate takes 6 minutes when open. After it closes, Ramp–Passage takes 10 minutes and the two-edge Detour takes 12."),
    (1, 4): ("foundations-04.png", "Follow each arrow from the origin. C is twice Q and has cosine 1. A is closer in direction to Q than B."),
    (1, 5): ("foundations-05.png", "Both models fit the three training points. At new queue sizes, the lookup returns zero and the fitted line continues to predict."),
    (1, 6): ("foundations-06.png", "On the four labeled reports, a low cutoff wastes dispatches and a high cutoff misses urgent reports. The zero at 0.50 describes this sample."),
    (2, 5): ("ml-05.png", "Overall precision and recall are 73% and 83%. In group B they fall to 29% and 45%. In group B, only 5 of 17 positive predictions are correct."),
    (4, 2): ("transformers-02.png", "The first value contributes about 6.70 and the second about 0.66. The masked value 99 contributes zero. Together, the contributions are about 7.36."),
    (4, 3): ("transformers-03.png", "Four rows of width eight pass through two residual additions. Causal attention mixes current and earlier token positions. The feed-forward network changes features within each row. Both updates return to width eight."),
    (6, 4): ("retrieval-04.png", "At k = 60, A appears first in list one, C appears second in list two, and B appears in both. B receives 1/62 plus 1/61 and ranks first."),
    ("decision-models-and-policies", 1): ("decisions-01.png", "At probability 0.19, expected costs are 1.62 to act, 1.52 to wait, and 0.50 to review. The curves for act and wait meet at probability 0.20."),

}


def figure(course, number):
    return FIGURES.get((course, number))


def lecture_figure(course, number):
    item = figure(course, number)
    if item is None:
        return ""
    filename, caption = item
    return f"""
<figure class="lecture-figure" markdown="1">

![{caption}](../../assets/illustrations/{filename})

<figcaption>{caption}</figcaption>
</figure>
"""


LITERACY_READINGS = (
    """### Follow one closure report through three tools

At 8:20, the school office has one confirmed fact. North Wing is closed today. The head teacher has yet to confirm a reopening date. Amal wants to send a notice and decide how many people should answer calls. Those are two different jobs, and a third job is making sure the notice is complete.

A **rule** runs a condition someone wrote. Set a rule that shows “Reopening date missing” if the date field is blank. On today's record it raises the flag. On tomorrow's record, if a date is present, it stays quiet. This rule has no opinion about when the building might reopen.

A **prediction** estimates an unknown from examples. Suppose comparable closures previously produced 18, 24, and 30 calls in the first hour. Their average, 24, is a starting estimate for staffing. Amal can schedule help using it and still record how many calls come in. A bigger closure or a different communication channel could make that estimate poor.

A **generator** produces text. Give it the confirmed closure and ask for two sentences for parents. It might draft “North Wing is closed today. We’ll share the reopening date when we have it.” Amal compares both sentences with the head teacher's note before sending.

Draw a line from each output to the person who uses it. The flag goes to the editor, the estimate goes to the person staffing the phones, and the checked notice goes to parents. If the generator adds a date, compare it to the source before anyone acts on it.""",
    """### Make each factual promise answerable to a source

Read this office note as if you were a parent: “North Wing is closed today. Next update tomorrow at 9 a.m.” It contains two assertions. The building is closed today, and an update is scheduled tomorrow. There is no reopening date.

A draft says “North Wing will reopen tomorrow at 9 a.m.” It carries over the school name and the time correctly. The error is the event attached to that time. Underline **reopen** and ask which line authorizes it. An official website link is useful only if it supports the exact claim.

Make the check in three passes.

1. Mark words that change someone's action: locations, dates, deadlines, guarantees, and instructions.
2. For each material claim, find a current source that supports it. If two dated sources disagree, ask the person who owns the decision.
3. Rewrite unsupported details as unknown or omit them. “We’ll share an update at 9 a.m.” keeps the confirmed promise.

Suppose the head teacher later sends “North Wing reopens at noon tomorrow.” A reopening claim is now justified, but at noon. The earlier claim was unsupported when it was written and contradicted once the second message arrived.

### What this looks like outside the classroom

An Air Canada chatbot told a traveler they could request a bereavement fare after buying a ticket. The linked policy described a different procedure. The traveler bought the ticket, and a tribunal later awarded damages. In the school notice, the word to check is “reopen.” Here it is “after purchase.” In both cases, verifying the words that tell someone when to act would change what they do next.

[Read the Air Canada case and tribunal account](../../casebook/bereavement-fares.md).""",
    """### Compare the consequence of the same five-minute mistake

Imagine a staff agenda and a reimbursement approval. Both take five minutes to review. The agenda lists the wrong room. You can check the booking and replace the document before staff use it. An incorrect approval could pay out money before anyone sees the error. Editing the text afterward would leave the payment to recover.

Ask three questions about a proposed first use. **Who can notice an error?** A colleague with the confirmed room can review the agenda. **What does the error cause?** In one case someone heads to the wrong room. In the other, a system transfers money. **Can the action be reversed?** Editing a draft is straightforward. Recovering a payment may require investigation and approval.

Turn that comparison into a pilot. Give the tool a confirmed booking and ask it to draft an agenda. Keep the draft unpublished. Compare room, time, and audience before sending it. If the booking is missing, let the event owner settle the question.

The same drafting idea can sometimes help in a higher-impact workflow. A tool could organize reimbursement documents or flag an incomplete entry for a person to check. Keep the authorized payment decision with the people and rules already responsible for it.""",
    """### Build a prompt from the minimum useful facts

A coworker sends Amal the parent contact list and says, “Tell families the workshop moved.” The attachment has names, phone numbers, classroom rosters, and the new room. Separate **drafting** a notice from **delivering** it. A draft needs the new room and time. The existing school system can handle delivery to the correct audience separately.

Write the draft request by hand: “Draft a notice for families registered for Thursday's 3 p.m. workshop. The workshop moves to Room 12. The entrance instructions are being confirmed.” Check that those facts are approved for the tool before submitting. Leave the attachment out.

Removing names is useful only if what remains is appropriate. A rare event, a class, and an unusual accommodation can identify a student without a name. If the job only needs the notice format, replace the event and details with a fictional example first. Then adapt the template inside the approved school system.

Check the response as well. A fluent answer could infer something never supplied, such as “wheelchair entrance unavailable.” Remove that claim or ask facilities to confirm it. The finished text should say which location is confirmed and what is still pending.""",
)


FOUNDATIONS_CONCEPTS = (
    (
        "Start with the job the dispatcher needs done. For a lift report, the goal is to send the right staff to the right place in time. A clear-sounding explanation matters only insofar as it helps someone choose or confirm a route.",
        "In AI, a rational agent chooses an action using what it knows and what it is trying to achieve. If a recent inspection says the lift works but a new report says passengers are stuck, asking someone to verify the new report is an action with a purpose.",
        "A dispatcher has limited information and time. Waiting for perfect evidence could delay help. This is bounded rationality: make a reasonable choice with the time, observations, and resources available. Record the uncertainty so the next person can act on it.",
        "Break the job into recognizing a report, extracting the station and status, choosing a queue, and recording the choice. Test them separately. If the system identifies the wrong station, a better routing rule still sends help to the wrong place.",
        "A completed inspection gives the next observation. Feed its verified result back into the report record. A dispatcher who can see 'working, verified at 02:11' can distinguish a correction from a new outage at 02:30.",
    ),
    (
        "In symbolic AI, software manipulates explicit objects such as a station, a lift, or a verified status. A rule can say 'send a trapped passenger report to priority.' When the rule fires, someone can inspect the facts that triggered it.",
        "An expert system packages a set of rules that reflect a domain specialist's judgment. A transit team can write rules for emergency and routine reports. It must also agree which rule wins if several apply and what to do when no rule applies.",
        "How you store a fact changes the decisions you can make. A boolean with a default of false merges 'confirmed no passenger trapped' with 'we have yet to check.' Giving unknown its own state keeps those two cases distinct.",
        "Where rules for interpreting prose become hard to list, learn a scoring function from labeled examples. An extractor can learn that 'can't get out of the lift' is evidence of a trapped passenger. Compare it on held-out reports before letting that estimate influence a queue.",
        "Deep learning composes many trainable transformations to make representations useful for a task. A language model can account for the words around 'urgent.' A dispatcher still needs measured error rates and a policy for deciding what happens after a model makes a mistake.",
    ),
    (
        "Write down the locations and moves the planner can represent. With a fixed station snapshot, one state is the rider's current location. A walkable corridor connects that state to another and has a travel time. If the rider's access changes the allowed moves, include it in the search input.",
        "Breadth-first search uses a first-in, first-out queue. It visits all places one edge away, then places two edges away, and so on. That gives the fewest edges. In this station, edges take different amounts of time, so the first two-edge route can lose to a three-edge route.",
        "A* orders a candidate by minutes already paid plus an estimate of minutes still needed. Set the estimate to zero and the cost ordering reduces to Dijkstra's. A graph search that uses a consistent estimate can treat a node as settled when it first removes it from the queue.",
        "For shortest-path search, a useful heuristic is a lower bound on the remaining cost. Straight-line distance divided by a credible upper bound on walking speed can give such a bound under the right assumptions. A guess of five minutes where a shortcut takes two can push the true shortest route behind a more expensive one.",
        "A route is a plan whose actions each have a precondition. Entering Gate requires it to be open. Check those preconditions against a current snapshot before telling the rider to move. When a closure changes the snapshot, recompute from the rider's current location.",
    ),
    (
        "A vector is an ordered list of numbers. In the example, (2, 1) records two units of lift-related evidence and one of station-related evidence. Coordinates have to use the same order across the query and candidates for their comparisons to make sense.",
        "A matrix applies a linear transformation to a vector. The diagonal matrix with entries 2 and 1 doubles the first coordinate and leaves the second alone, taking (2, 1) to (4, 1). That is one way to give lift terms greater influence before comparing records.",
        "A probability measures uncertainty on a scale from zero to one. If a well-tested predictor assigns about 0.8 to a group of similar reports, roughly eight out of ten should prove positive. Check that claim on a new group before treating the score as a probability.",
        "Entropy measures how spread out a probability distribution is. In bits, a 50–50 split between two queues has entropy 1. A 100–0 split has entropy 0. This measures the spread in the assigned probabilities and leaves the question of whether they are accurate to evaluation.",
        "A gradient gives the local direction of steepest increase in a differentiable loss. For loss (w − 2)² and w = 4, the derivative is 4. Subtract a quarter of that derivative to get w = 3. The loss falls from 4 to 1. The step size determines how far the update moves.",
    ),
    (
        "Training uses examples to set parameters or store records. The lookup saves each observed queue length and duration. The line uses all three pairs to estimate one slope. They use the same examples and retain different kinds of information.",
        "Inference uses what was learned to answer a new input. A queue of size four goes through both trained models without becoming training data. Keep predictions separate from outcomes until the wait time is measured.",
        "Generalization means producing useful answers for examples the model did not see during training. Reserve whole shifts or stations if those are the conditions you plan to serve. Nearby reports from the same shift could otherwise appear on both sides of a split.",
        "A simple line can miss a genuine bend in the data, a form of bias. A flexible model can swing noticeably when one measurement changes, a form of variance. Try replacing the six-minute training observation with seven and compare how the fitted line and a lookup react at an unseen queue size.",
        "Distribution shift occurs when deployment changes the kinds of observations or the relationship you learned. If overnight staffing is lower, four queued cases could take 16 minutes instead of eight. Add labeled overnight cases to evaluation and check errors separately.",
    ),
    (
        "Calibration asks whether groups of predicted probabilities match their observed event frequencies. Roughly 70 of 100 comparable reports scored near 0.7 should prove urgent if the score is calibrated on that population. A score can still rank reports well even if its numeric probabilities are unreliable.",
        "A threshold couples a score to an action. With a cutoff of 0.50, a score of 0.48 waits and 0.61 goes to dispatch. The scores can stay fixed while an operations team changes the cutoff to reflect staffing or the cost of missing an emergency.",
        "Start with the cost on labeled examples. Multiply each kind of error by its assigned cost and sum the products. Divide by the sample size for mean cost per report. To estimate future expected cost, use representative reports and revisit costs under the actual dispatch policy.",
        "Abstention sends a report to another path when the automation cannot make a reliable decision. A band around the cutoff can route cases to review. Test what happens when the review queue is full and decide how long a report may wait.",
        "A reviewer needs the original report, relevant evidence, and authority to override the suggestion. Record the verified outcome and the review delay. This helps determine both whether review caught errors and whether it happened in time.",
    ),
)


FOUNDATIONS_OBJECTIVES = (
    ("Separate the input representation from the dispatch action.", "Find where a word-based filter loses a correction.", "Compare routes with a dispatcher's labels."),
    ("Compare keyword and verified-status rules on the same reports.", "Handle an unknown status explicitly.", "Identify which decisions need a verified fact."),
    ("Draw a weighted graph with one blocked edge.", "Distinguish the fewest moves from the fewest minutes.", "Trace the queue used by Dijkstra's algorithm."),
    ("Compute dot product and cosine by hand.", "Explain what changes when a vector is scaled.", "Choose how to handle a vector with no direction."),
    ("Separate fitting from prediction.", "Compare models on examples they have yet to see.", "Explain how a staffing change could affect errors."),
    ("Compute policy cost from false alarms and missed reports.", "Compare thresholds on the same four reports.", "Describe when human review is a feasible fallback."),
)


FOUNDATIONS_REVIEW = (
    (
        "Keep the raw report available to the dispatcher alongside the suggested queue. Record which rule fired and let the dispatcher correct the route. Save that correction as a labeled example for the next evaluation.",
        "Send another correction such as “Outage resolved; lift back in service.” Inspect the word set before inspecting the queue. Add an outage report that lacks the word “outage” to check the other kind of error.",
        "A learned classifier can use word order and context where the example's word set cannot. Keep the keyword rule as a baseline so you can quantify the gain on reports the more complex model did not see during training.",
        ("How would you test whether a better text model actually helps Priya?",
         "Use the same labeled reports to compare both routes. Report performance on outages, corrections, and routine messages separately. Measure how many genuine outages wait in the ordinary queue."),
    ),
    (
        "Store passenger status as true, false, or unknown and attach the source and time of the verification. Put the queue rule in its own function so you can test it without evaluating a model or reading a live report.",
        "Log the status that actually reached the rule. If an unknown report went to the ordinary queue, check whether a form, database default, or extractor silently turned unknown into false.",
        "A learned model can propose passenger status from new phrasings. A deterministic rule can still govern which actions follow. Keep the checks separate so you know whether a bad route came from reading the report or applying dispatch policy.",
        ("Two components disagree on status. What would you show a reviewer?",
         "Show the original report, both proposed statuses, and any timestamped verification. Let the reviewer resolve the disagreement and record the confirmed status so future tests can reproduce the case."),
    ),
    (
        "Store the station graph separately from the closure feed. Construct a graph of allowed moves from both sources for each request. Return the route, travel time, and snapshot time, or give the dispatcher a specific no-route result.",
        "If the result crosses Gate after midnight, inspect the graph actually passed into the search. Test the same request under two closure states before changing the algorithm. If the route is open but slower, check that the priority queue orders by accumulated minutes.",
        "The demo plans on a fixed snapshot. If crossing times change during the trip, the search needs to represent when an edge is reached or recompute after new observations. Begin with a fresh snapshot and check whether that is adequate for the station.",
        ("Suppose the ramp becomes unavailable at 00:05. What happens to a route issued at 00:04?",
         "Check when the rider will reach the ramp and what information was available at planning time. On this map, the open detour takes 12 minutes. Replan from the rider's actual location if they have already started."),
    ),
    (
        "Version the feature order and scoring method together. If one component emits lift counts first and another reads station counts first, the arithmetic still works and produces a misleading ranking.",
        "Create a pair whose directions match and whose lengths differ. If cosine changes after scaling, check whether both lengths were included in the denominator. If the query has no terms in the feature set, handle the missing direction before sorting.",
        "A learned embedding can replace the toy coordinates with a vector discovered from data. The same scoring question remains. Compare candidate rankings on actual queries before changing the scoring method or representation.",
        ("When could you prefer dot product to cosine?",
         "Use dot product if vector magnitude conveys a signal that should influence ranking. Compare a short, highly focused document with a longer, well-supported one and check which score favors the result your reviewers want."),
    ),
    (
        "Record the time range, stations, and staffing used to fit the model. Keep an evaluation period outside that range, and record each prediction before its true review time becomes available.",
        "If training and holdout errors both look unusually low, check for repeated shifts in the two sets or features measured after review. If errors rise only overnight, compare staffing and queue sizes with those in the training set.",
        "A more flexible model can capture saturation when staff hit capacity. Fit it only after adding examples from busy shifts, and compare it with the line on a later shift. The holdout decides whether the added flexibility helped.",
        ("Would a test restricted to queue sizes one through three tell you whether either model handles five?",
         "It measures performance on familiar sizes. Add held-out periods spanning the larger queue sizes expected in service, then report errors separately for the busiest periods."),
    ),
    (
        "Keep the threshold as a versioned policy outside the scoring function. Record which version selected an action, its score, and the verified outcome once available. Review changes in queue volume and misses before adopting a new policy.",
        "If unnecessary dispatches fall while misses rise, count both kinds of errors at the old and new cutoffs on the same labeled reports. A live comparison also needs to check whether staffing or case mix changed.",
        "A calibrated model can make it easier to compare policies across thresholds. Evaluate calibration under the new station's conditions and measure delays introduced by the review queue before automating more reports.",
        ("What happens if an unnecessary dispatch costs 25 while a miss still costs 20?",
         "On the fixture, the all-dispatch policy costs 50 and the one-dispatch policy costs 20. The 0.50 cutoff still has zero cost on these four cases. Real costs and representative held-out reports determine which policy to try."),
    ),
)


FOUNDATIONS_WALKTHROUGHS = (
    """### Trace one ticket from words to an action

At 2 a.m., Priya receives “Lift outage at North Pier.” Her job is to decide who should look at the report first. Before writing a classifier, she defines two actions: inspect the lift report or send it to the ordinary queue. Both are reversible internal routes.

The baseline program keeps a set of words from the report and checks whether it contains “outage.” That check returns true. “No outage; lift working” also contains “outage.” The rule makes the same choice because converting the report to a set discarded word order and negation. A polished explanation produced afterward cannot recover information the rule never used.

Priya asks a dispatcher to label a small sample from the queue, including a positive report, a correction, and a message with no status. Then she compares the program’s action with those decisions. Keep corrections visible as a separate group. If they are rare, an overall score can look good even when staff stop trusting the system's handling of corrections.""",
    """### Compare two rules on the same reports

The old rule sends anything containing “urgent” straight to the priority queue. A rider uses the word to ask about a future schedule. Another rider writes “Passenger trapped in lift” without using it. The first request gets priority and the second waits.

Now give the dispatcher an explicit field called passenger_trapped. This fixture assumes a person or a reliable source has established it. If true, select priority. If false, use routine. If the value is unknown, ask a person to check. Unknown needs its own state in the data.

The first rule consumes words that can be written for many reasons. The second consumes a fact that needs a trustworthy source. A learned classifier could estimate the fact from a message, but that estimate would need testing on examples it didn't train on. Evaluate extraction separately from the rule that turns it into an action.""",
    """### Walk the map before running the search

Stand at Entrance and list the routes. Through Gate takes 4 + 2 = 6 minutes. Through Ramp and Passage takes 3 + 4 + 3 = 10 minutes. Through Detour takes 5 + 7 = 12 minutes. Each place is a node and each walkable connection is an edge with a cost in minutes.

When Gate is locked, remove that route from the allowed graph before comparing distances. Two routes remain. A search that minimizes edges prefers Detour, which has two. The ramp route has three edges and is two minutes faster. Breadth-first search minimizes the number of edges. That also minimizes total cost when all edges have the same cost.

The example orders candidates by cost already paid. This is Dijkstra's method. Keep the best known cost for each location. When the cheapest pending location is the destination, that cost is final because further extensions have nonnegative cost. A* also uses an estimate of remaining cost.

Run the closed-gate case by hand. The first candidates are Ramp at 3 minutes and Detour at 5. Visiting Ramp adds Passage at 7. Visiting Detour adds Lift at 12. When Passage is visited, it offers a better cost for Lift, 10. Lift at 10 is now the cheapest candidate, so the search can stop.""",
    """### Do the multiplication before using a library

Represent a query as Q = (2, 1). Compare it with A = (2, 0) and B = (0, 2). The first coordinate can stand for lift-related terms and the second for station-related terms in this toy representation.

To compute the **dot product**, multiply corresponding coordinates and add. Q with A gives 2 × 2 + 1 × 0 = 4. Q with B gives 2 × 0 + 1 × 2 = 2. Now compare Q with C = (4, 2). The dot product is 10. C has a larger magnitude, so the score also reflects its scale.

For **cosine similarity**, divide the dot product by the two vector lengths. A scores about 0.894 and B about 0.447. C points in exactly the same direction as Q, so its cosine is 1. Multiplying C by two doubles the dot product and leaves the cosine at 1. A zero vector has no direction, so the code returns an explicit missing result.

Similarity suggests where to look next. The correctness and permitted use of a retrieved source still have to be checked independently.""",
    """### Hold back the cases that matter

Suppose a help desk sees one, two, and three cases in successive sample periods. The corresponding workload is two, four, and six minutes. A lookup table reproduces those answers exactly. A line of the form “minutes = slope × cases” also fits those three examples with slope 2.

Give both models periods with four and five cases, withholding those periods during fitting. The lookup defaults to zero for an unseen key. The line returns eight and ten. On these synthetic points the line matches both outcomes. The lookup misses by eight and ten. Squaring those errors and averaging gives (64 + 100) ÷ 2 = 82 minutes squared.

The fixture was built around a straight line and favors the linear model. A real service may slow down as the queue grows. Add a period with a different staffing level and examine the errors. Keep entire periods or stations separate when close variants would otherwise appear in both training and evaluation.""",
    """### Price a missed dispatch before choosing a threshold

A model gives four reports scores of 0.92, 0.61, 0.48, and 0.33. The first two prove urgent. The other two are routine. For this experiment an unnecessary dispatch costs 2 units and a missed urgent report costs 20. Those numbers are policy choices.

At a threshold of 0.30 all reports are sent. Two are unnecessary, for a total cost of 4. At 0.50 the first two are sent and the other two wait, for a cost of zero on these cases. At 0.70 only the highest score is sent. One urgent report is missed, so the cost jumps to 20.

Sending fewer reports directly can make sense if a person can examine near-threshold cases promptly. Manual review also has a cost and a capacity limit. Test any chosen threshold on a separate group. Four examples demonstrate how the cost is calculated. They cannot establish a good threshold for a new station.""",
)


FOUNDATIONS_EXAMPLES = (
    ("Priya needs to triage a lift report and a correction from North Pier.",
     "Send a report to inspection whenever its words contain outage.",
     "Convert each report to a set of words and compare its computed route with a dispatcher’s label. The correction goes to inspection even though the lift is working.",
     "An outage, a negated outage, and a routine schedule question.",
     "Count correct routes and inspect the false alarm on the correction separately.",
     "What evidence should the input retain so a correction can be handled correctly?"),
    ("One rider asks an urgent schedule question and another reports a trapped passenger.",
     "Send any report with the word urgent to priority.",
     "Use a separately verified passenger status. A true value goes to priority, false goes to routine, and unknown goes to review.",
     "A routine message with urgent, an emergency without it, and a report with unknown status.",
     "Compare the computed queue against the dispatcher’s queue for each case.",
     "Who establishes passenger status, and what should happen before it is verified?"),
    ("A rider is at Entrance. The Gate route is locked after midnight.",
     "Choose the route with the fewest open edges.",
     "Search the same permitted graph by total minutes. Ramp–Passage remains open and costs 10 minutes compared with Detour’s 12.",
     "Gate open, Gate locked, and all routes closed.",
     "Report chosen path, hop count, minutes, and whether any edge was locked.",
     "Why would an implementation that minimizes hops choose the slower route after midnight?"),
    ("A query and three candidate documents are represented by two-dimensional vectors.",
     "Rank by dot product, which reflects direction and scale.",
     "Compute cosine by dividing by both lengths. Then double the first candidate and compare both scores before and after scaling.",
     "Aligned, orthogonal, zero, and differently scaled vectors.",
     "Check hand calculations and handle a missing direction explicitly.",
     "When might a larger dot product be caused by length rather than alignment?"),
    ("Priya estimates review time from the number of cases waiting.",
     "Memorize the training pairs and default to zero for an unseen queue size.",
     "Fit a line through zero on three queue sizes. Compare both candidates on separate queue sizes four and five.",
     "Known queue size, new queue size, and a holdout with a staffing change.",
     "Compare training and held-out mean squared error.",
     "What does a clean synthetic holdout tell you, and which change would still need testing?"),
    ("Four reports have scores. Two later prove urgent.",
     "Send every report directly for inspection.",
     "Compare threshold 0.50, which sends both urgent reports, against 0.70, which misses one in the fixture.",
     "Thresholds 0.30, 0.50, 0.70, and 0.95 on the same cases.",
     "Count unnecessary dispatches and missed urgent reports. Apply the agreed costs separately.",
     "If the cost of a missed urgent report changes, what must be recomputed before choosing a policy?"),
)

FOUNDATIONS_CHECKS = (
    ("What action does the baseline choose for a report containing outage?",
     "Why is the correction misrouted?", "What simple baseline should a replacement beat?",
     "Q1: It routes the report to inspection. Q2: The word set lost negation. Q3: Use the fixed keyword rule and compare on the same labeled reports."),
    ("What field controls the second rule?", "What happens when the field is unknown?",
     "How do you test a learned replacement fairly?",
     "Q1: Verified passenger status. Q2: Send it to a person for review. Q3: Evaluate on held-out reports and measure field extraction and final routing separately."),
    ("Which route wins when the gate is locked and minutes are the objective?",
     "Why does the shortest-hop route differ?", "What result should a disconnected graph return?",
     "Q1: Ramp–Passage, at 10 minutes. Q2: Detour has fewer edges but a larger total cost. Q3: No route, so the caller can seek an alternative."),
    ("Calculate the dot product of Q = (2, 1) and A = (2, 0).",
     "What happens to cosine when A is doubled?", "What happens for a zero vector?",
     "Q1: 4. Q2: The direction stays the same, so the cosine is unchanged. Q3: There is no direction, so return a missing similarity."),
    ("Which inputs were held out?", "Why did the lookup fail on them?",
     "What harder split would you try with real data?",
     "Q1: Queue sizes four and five. Q2: They were never keys in the lookup. Q3: Hold out a later period or an unseen station."),
    ("Which labeled examples are missed at threshold 0.70?",
     "Why can't the zero cost at 0.50 prove this threshold will work elsewhere?",
     "What evidence is needed for a manual-review route?",
     "Q1: The urgent report with score 0.61. Q2: The four cases are a small synthetic fixture used for comparison. Q3: Measure reviewer capacity, turnaround, and errors on cases sent to review."),
)

FOUNDATIONS_CODE = (
    '''import re

def route(report):
    words = set(re.findall(r"[a-z]+", report.lower()))
    return "inspect" if "outage" in words else "ordinary queue"

reports = [
    ("Lift outage at North Pier", "inspect"),
    ("No outage; lift working", "ordinary queue"),
]
for text, expected in reports:
    print(f"{text} -> {route(text)} (dispatcher: {expected})")
assert route(reports[1][0]) != reports[1][1]''',
    '''def keyword_route(text):
    return "priority" if "urgent" in text.lower() else "routine"

def verified_route(passenger_trapped):
    if passenger_trapped is None:
        return "review"
    return "priority" if passenger_trapped else "routine"

cases = [("Urgent schedule question", False),
         ("Passenger trapped in lift", True),
         ("Lift stopped; status unknown", None)]
for text, passenger_trapped in cases:
    print(text, keyword_route(text), verified_route(passenger_trapped))
assert verified_route(None) == "review"''',
    '''from heapq import heappop, heappush

def shortest(graph, start, goal):
    queue = [(0, (start,))]
    best = {start: 0}
    while queue:
        minutes, path = heappop(queue)
        place = path[-1]
        if minutes != best[place]:
            continue
        if place == goal:
            return minutes, path
        for step, cost in graph.get(place, ()):
            candidate = minutes + cost
            if step not in best or candidate < best[step]:
                best[step] = candidate
                heappush(queue, (candidate, (*path, step)))
    return None

graph = {
    "Entrance": [("Gate", 4), ("Ramp", 3), ("Detour", 5)],
    "Gate": [("Lift", 2)], "Ramp": [("Passage", 4)],
    "Passage": [("Lift", 3)], "Detour": [("Lift", 7)],
}
assert shortest(graph, "Entrance", "Lift") == (6, ("Entrance", "Gate", "Lift"))
closed = {**graph, "Entrance": [edge for edge in graph["Entrance"] if edge[0] != "Gate"]}
result = shortest(closed, "Entrance", "Lift")
assert result == (10, ("Entrance", "Ramp", "Passage", "Lift"))
assert shortest({}, "Entrance", "Lift") is None
print("Gate closed:", result)''',
    '''from math import hypot

def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))

def cosine(a, b):
    numerator = dot(a, b)
    lengths = hypot(*a) * hypot(*b)
    return numerator / lengths if lengths else None

query = (2, 1)
for name, v in {"A": (2, 0), "B": (0, 2), "C": (4, 2)}.items():
    print(name, "dot:", dot(query, v), "cosine:", round(cosine(query, v), 3))
assert cosine(query, (0, 0)) is None
assert abs(cosine(query, (4, 2)) - 1) < 1e-12''',
    '''train = [(1, 2), (2, 4), (3, 6)]
held_out = [(4, 8), (5, 10)]

known = dict(train)
slope = sum(x * y for x, y in train) / sum(x * x for x, _ in train)

def mse(predict, rows):
    return sum((predict(x) - y) ** 2 for x, y in rows) / len(rows)

lookup = lambda x: known.get(x, 0)
line = lambda x: slope * x
for name, model in [("lookup", lookup), ("line", line)]:
    print(name, "train:", mse(model, train), "held out:", mse(model, held_out))
assert mse(lookup, held_out) == 82
assert mse(line, held_out) == 0''',
    '''reports = [(0.92, True), (0.61, True), (0.48, False), (0.33, False)]

def count_cost(threshold):
    unnecessary = sum(score >= threshold and not urgent for score, urgent in reports)
    missed = sum(score < threshold and urgent for score, urgent in reports)
    return unnecessary, missed, 2 * unnecessary + 20 * missed

for threshold in (0.30, 0.50, 0.70, 0.95):
    print(threshold, count_cost(threshold))
assert count_cost(0.30) == (2, 0, 4)
assert count_cost(0.50) == (0, 0, 0)
assert count_cost(0.70) == (0, 1, 20)''',
)
