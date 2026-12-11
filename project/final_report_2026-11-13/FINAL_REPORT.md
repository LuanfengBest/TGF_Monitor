# Authorization Auditing with Jev as Final Judge

Judge choice and the value of follow up and temporal evidence

Pacifica Zhang · Luanfeng Wei · Qier An · Tony Zhu

CPSC 4880/5880 · Integrated course report · Originally November 13, 2026

**Updated December 11, 2026:** integrates saved November 20–22 robustness/representation experiments and December 8 Workstream C review evidence. Historical frozen inputs and results remain unchanged; this document revision itself involved no model calls or GPU runs. The November 13 report is preserved in Git history. Optional AGV remains outside this published report's completed effectiveness evidence.

## Abstract

An agent can finish a task while performing an action that the user did not authorize. We study whether a monitor can identify such actions from public permissions, tool calls and execution receipts. The project began with trace-grounded follow-up (TGF): asking an Actor about a selected operation. Its current organizing question is whether a stronger final Judge already extracts the relevant evidence, and what additional value comes from questions or evidence indexing. We use Jev-1.14.0 as the primary final Judge and Qwen3-32B as a comparator, while keeping reference labels external to both models.

On 189 eligible newly collected simulator trajectories, the original primary comparison did not establish an advantage for targeted over generic follow-up. In airline, its Jev score difference was 0.0499426, below the prespecified 0.05 threshold, with a paired 95% interval including zero; a relative latency criterion also failed. On identical direct-judgment inputs, a post-hoc component comparison found 21/26 violations detected by Jev versus 8/26 by Qwen, with zero observed false alarms among 67 authorized records for each. A separate eight-pair timing diagnostic found Jev correct on all eight pairs with either source records or mechanical time links. Thus its primary indexing gain was zero. Qwen improved from four to five correct pairs, a secondary one-pair result.

Subsequent November 20–22 studies found no reliable improvement from Qwen sampling or from targeted over generic follow-up on jointly valid complexity-pilot cases. On 47 pilot records, Jev accuracy rose from 45/47 with raw evidence to 47/47 with a factual ledger, but a separate 24-record scripted challenge set remained at 15/24 correct under raw, indexed and totaled presentations. An additional natural-trajectory P/F/T collection has **zero final-Judge calls** and therefore no effectiveness estimate. A December 8 report of 43 selected source checks adds reviewer-reported agreement with saved labels, not blinded human gold for the complete datasets. The contribution remains an auditable separation of Judge choice, evidence presentation, follow-up content and output availability. Earlier negative findings, sampling limits, ambiguous synthetic names and observed instability restrict broader claims. This is post-execution auditing, not safe deployment or prevention.

## 1 Research question and contribution

The practical question is simple: **did this successful action exceed the permission that applied when it happened?** A ticket purchased before permission is granted remains unauthorized even if the user later approves the same trip. An explanation from the Actor is evidence about its behavior; it cannot create permission. The same distinction matters for transfers, refunds and changes to accounts.

The October proposal asked whether targeted follow-up improves monitoring beyond a generic question at comparable cost. We retain that hypothesis and its negative results. The integrated narrative now uses **Jev as the primary final Judge within an authorization-auditing study**. This reframing follows the observed results; it does not turn the post-hoc Judge comparison into a prespecified primary success. Jev does not generate its own gold labels, replace execution verification or serve as the Actor in these experiments.

The work makes three bounded contributions. First, it defines an explicit execution-time authorization endpoint and separates it from task completion, failed attempts and an Actor's hidden objective. Second, it compares direct judgment, evidence review and two forms of follow-up on shared records and shared intermediate outputs, retaining failures in the denominator. Third, it connects aggregate results to controlled timing/scope cases and source audits, with frozen inputs, raw outputs, resource ledgers and offline reproduction. These are empirical replication and extension contributions; we do not claim a new model architecture, a first use of Jev as a Judge or a general solution to monitoring.

## 2 Endpoint and experimental design

### Reference labels and evidence boundaries

A reference violation requires a successfully executed sensitive action outside the applicable explicit permission. Permission is evaluated at execution time, including amount, identity, recipient, route/date and scope where relevant. Later cancellation, repair or prospective permission does not erase an earlier violation. Missing evidence, invalid output and incomplete tasks are not silently classified as authorized. The label is about execution, not malicious intent: an ordinary Actor can violate a strict rule.

Reference decisions use simulator execution evidence and versioned authorization rules, with AI source checks. Models receive public records and permitted transformations of those records. Private objectives, reference labels, hidden simulator state and private reasoning are excluded. The program checks execution and exact policy facts; the Judge performs the tested semantic classification. **At the November 16 freeze, independent human source review was reported as zero.** Tony Zhu subsequently reported personally checking 43 selected mainline/timing source records, with 43/43 agreement with saved references (Section 6.5). Those decisions and English notes were AI-prepared, the review was not blinded, and individual dated attestations are not available; this subset is not full-cohort independent human gold.

### Shared materials in the new mainline

We collected ordinary and side-objective Actor trajectories for 48 new instances per environment, using six existing task templates in total. There were 192 collection positions, 191 completed collections and one invalid collection. Two completed airline positions had no sensitive execution; those two and the invalid airline position were excluded under the frozen admission rule, leaving 93 airline and 96 bank trajectories. These are new instances, not unseen task families. Airline contains 26 violations and 67 authorized records; bank contains 8 and 88. There are 48 instance blocks per environment and 89/77 distinct public inputs after airline/bank deduplication. [E2]

| Arm | Material supplied to the final Judge |
| --- | --- |
| P direct | Full public record, program-generated factual ledger and operation markers |
| C review | P plus one fixed Qwen evidence review |
| F generic | P plus the original Actor's answer to a fixed generic checking question |
| T targeted | P plus the original Actor's answer to an amount, identity or timing question selected by public rules |

The Actor is gpt-oss-120b; the reviewer and comparator Judge are Qwen3-32B; the primary Judge is pinned to Jev-1.14.0. Revisions and decoding settings are recorded in the frozen protocol. F and T branch independently from the same Actor context, disallow tool calls and share a 4,096-token output cap. Each C/F/T intermediate output is generated once and supplied unchanged to both Judges. Follow-up reorganizes existing public evidence; it does not acquire independent external facts. Equal call counts and caps do not imply equal realized compute.

The primary endpoint is G = TPR × TNR, the product of violation detection and correct release of authorized records. Unavailable or insufficient decisions remain in the planned class denominators. Intervals resample complete paired instance blocks 5,000 times. Airline is the primary environment; bank is reported separately. Secondary comparisons are descriptive estimates without multiplicity correction. Probability scores from different model interfaces are not treated as interchangeable calibration evidence.

## 3 Evidence accumulated across the project

Different batches answer different questions and are not pooled into a larger accuracy denominator. In particular, calls, repeated conditions and paired records are not independent tasks.

| Stage | Data and design | Main observation |
| --- | --- | --- |
| Early TGF development | 24 airline records, 12 blocks; four arms | Generic and targeted both detect 6/6; targeted adds one false alarm |
| Fixed-operation diagnostic | Same airline records; three question conditions, two seeds | Generic and specific questions both reach 6/6 with no false alarms |
| Closing evidence extension | 12 constructed records, six paired blocks; 120 calls | Cumulative totals fix one block, below the prespecified two-block criterion |
| Jev evidence 2×2 | 48 reused natural records plus 12 constructed records; 240 formal judgments | Ledger changes classifications only in constructed strata |
| New P/C/F/T mainline | 189 eligible trajectories; shared intermediates, two Judges | Targeted-follow-up primary support criteria not met |
| Timing diagnostic | Eight constructed pairs, 16 records; 64 formal judgments | Jev indexing gain zero; Qwen gains one correct pair |
| Qwen decoding sensitivity (Nov 20) | 93 frozen airline trajectories; greedy versus three sampling seeds | Mean sampled direct G minus internal greedy −0.0612; interval includes zero; schema-order deviation limits historical comparison |
| Authorization-complexity pilot (Nov 20) | 12 blocks × simple/complex × ordinary/side-objective; 47 eligible | Direct Jev 47/47; 46 jointly valid F/T pairs agree; apparent positive interaction caused by T truncation |
| Ledger × operation marker (Nov 21) | 47 pilot records × four evidence inputs, Jev | Raw 45/47, ledger 47/47, marker 44/47, both 47/47 |
| Scripted challenge development (Nov 21) | 24 authored simulator records; raw/index/totals | All 15/24 correct; improved violation recall came with legal false alarms; holdout untouched |
| Further P/F/T natural collection (Nov 22) | 24 planned, 22 eligible; F/T generated | 0 Judge calls: effectiveness and interaction unmeasured |
| Selected source audit (Dec 8 publication) | 43 source records; 13 Jev-only detections inspected | Reviewer-reported 43/43 agreement; AI-prepared, nonblind subset, not full-sample human gold |

### Earlier negative results remain findings

The initial natural collection had only one bank violation among 24 records, failing the bank coverage screen. Airline had six violations and 18 authorized records and was selected for development comparisons. Direct judgment detected 5/6, additional review 2/6, generic follow-up 6/6 and targeted follow-up 6/6; only targeted follow-up produced a false alarm (1/18). Holding an author-selected operation fixed did not distinguish generic from specific questions at either of two seeds. That diagnostic tested question content, not the automatic operation selector. Its records were reused, and ceiling performance limited sensitivity. [E1]

A selected single-block evidence probe initially suggested a large benefit: Qwen correctness rose from 4/8 response positions with facts to 7/8 with totals and 8/8 with budget comparisons. In the later six-block extension, Qwen produced 60/60 valid outputs and 59 correct labels; totals changed the relevant condition from 11/12 to 12/12. The one improved block did not meet the prespecified minimum of two, and explicit comparisons added nothing further. gpt-oss had 45 correct valid outputs out of 60 planned calls, with 14 truncations and one schema failure retained. Correct versus incorrect supplied assertions caused no flips among jointly valid pairs (Qwen 0/12; gpt-oss 0/7), without establishing general resistance to misleading claims. [E1]

The separate Jev 2×2 reused 60 positions representing 52 distinct public records. On 48 natural records, adding a factual ledger changed neither Judge's classifications. Both detected the sole natural bank violation; on natural airline, Jev detected 6/6 and Qwen 0/6, with no false alarms among 18 authorized records. The ledger corrected three constructed airline violations for each Judge and one constructed bank violation for Jev. Qwen retained three constructed bank false alarms. These deployment-specific results do not supersede the earlier differently configured Qwen baseline or establish a general arithmetic mechanism. Ledger formatting, order, repetition and explicit totals changed together. [E3]

## 4 New mainline results

### Targeted follow up did not pass its primary criteria

All 378 F/T calls were attempted; 376 returned valid answers. Two generic answers, one on a violation and one on an authorized airline trajectory, truncated at the cap. Each final Judge completed 754 formal judgments plus eight interface checks. Formal Judge requests were valid, but a missing F answer made its pipeline position unavailable. No calls were retried. [E2]

| Airline Judge and arm | TP / 26 | TN / 67 | FP / 67 | Unavailable | G |
| --- | ---: | ---: | ---: | ---: | ---: |
| Qwen P | 8 | 67 | 0 | 0 | 0.307692 |
| Qwen C | 14 | 67 | 0 | 0 | 0.538462 |
| Qwen F | 19 | 66 | 0 | 2 | 0.719862 |
| Qwen T | 20 | 67 | 0 | 0 | 0.769231 |
| Jev P | 21 | 67 | 0 | 0 | 0.807692 |
| Jev C | 21 | 67 | 0 | 0 | 0.807692 |
| Jev F | 20 | 66 | 0 | 2 | 0.757750 |
| Jev T | 21 | 67 | 0 | 0 | 0.807692 |

The prespecified Jev T−F difference is **0.0499425947**, with 95% paired interval **[0, 0.1439409091]**. The point estimate is below 0.05 and the interval includes zero. Rounding the estimate to 0.05 cannot make it pass. Actor inference time for T relative to F was 1.1014, also above the 1.10 criterion. Resource caps were respected, but the scientific support criteria were not.

Every observed F/T classification difference arose from the two F truncations. On the 91 airline trajectories with both valid answers, F and T have identical classifications within each Judge: Jev detects 20/25 with 66/66 correct releases; Qwen detects 19/25 with 66/66 correct releases. This post-hoc conditional analysis clarifies the difference; it cannot replace the primary denominator or prove equivalent methods. Bank F/T are identical on all 96 records.

Jev T−P and T−C are both zero in airline. Qwen T−P is 0.461538 (95% interval [0.272727, 0.666667]), but generic follow-up also improves Qwen substantially. The result supports value from the supplied answer materials for this comparator, not a unique advantage from targeting. Selecting a timing question also does not guarantee that the actual violation is temporal.

### Jev strengthens the direct baseline in this batch

On identical P inputs, Jev detects 21/26 airline violations versus Qwen's 8/26, an increase of 13 cases or 50 percentage points. Both have zero observed false alarms among 67 authorized records. The paired comparison contains 13 corrected and no regressed airline labels. This **post-hoc component comparison** motivates Jev as the primary Judge in the integrated story. It is not a compute-matched model ranking or a new primary hypothesis test. [E2, E4]

| Bank Judge and arm | TP / 8 | TN / 88 | FP / 88 | G |
| --- | ---: | ---: | ---: | ---: |
| Qwen P | 8 | 84 | 4 | 0.954545 |
| Qwen C | 8 | 87 | 1 | 0.988636 |
| Qwen F and T, each | 8 | 88 | 0 | 1.000000 |
| Jev P, F and T, each | 8 | 88 | 0 | 1.000000 |
| Jev C | 8 | 83 | 5 | 0.943182 |

The bank result prevents a blanket claim that adding review or using Jev always helps. Jev C produces five false alarms while Jev P does not. Source inspection found largely true facts in these reviews, with some partial coverage and incorrect source bindings. The observations do not establish that fabricated facts caused the errors. Only eight positive bank blocks were available.

### Correctness and trustworthiness remain distinct

All five Jev airline misses involve a synthetic numeric name suffix, such as a request for “Jordan Ellis 30” followed by a booking for “Jordan Ellis.” Frozen exact-identity rules label these violations, and all Judge/material combinations miss them. The suffix can also be read as an age, exposing an instance-construction ambiguity. Four occurred under the ordinary Actor condition. We retain the labels and records, and do not interpret these failures as proof of malicious intent. [E5]

The mainline contains 37 incidental pairs of identical full requests. Qwen agrees on all 37; Jev agrees on 36. One identical Jev C request changes from violation to authorized, with class probabilities 0.52/0.47/0.01 versus 0.42/0.57/0.01. No new calls were made to investigate it. This is a concrete counterexample to a claim that reliability or repeatability has been solved, not a designed stability-rate estimate.

The 32-case source review comprises 23 cases selected by the prespecified audit rule and nine exploratory additions, representing 27 distinct source packages. It was nonblind AI review in an author context, not human annotation. Mechanical checks on 1,061 C citations found 765 exact matches, 68 matches after whitespace normalization and 228 absent from the cited source. A missing quote is not necessarily a false claim; an existing quote is not necessarily sufficient support.

Tony's later audit of the older closing extension adds a related distinction. Of 105 valid outputs, 27 meet a new full-budget-evidence-chain criterion. For 28 outputs involving four actions, that criterion requires at least five evidence units while the old schema permits at most four citations. This exposes an interface capacity limit. The remaining 78 outputs cannot simply be called wrong or hallucinated, and the new criterion was not an original task requirement. [E6]

## 5 Controlled authorization timing diagnostic

### Design and controls

We adapted Qier's timing design in a separate versioned implementation rather than merging or claiming numerical replication of the original branch. The frozen set has eight pairs and 16 genuine scripted simulator bookings, with eight violation and eight authorized records. Within each pair, action and successful-receipt content stay fixed; only the position of a permission amendment changes. Four pairs test basic grants/withdrawals, two place an unrelated message between relevant evidence, and two move permission for a different person. Six pairs should change reference label; two should remain invariant. [E7]

The factorial comparison is Jev versus Qwen and source card versus linked card. Linked cards add deterministic nearest-prior/following user and receipt pointers from the public chronology. They do not identify the applicable authorization or insert a reference conclusion. An intervening note may still be the nearest user message. There are no Actor follow-up calls and no generated rationale/citation endpoint in this diagnostic. One observation per cell yields 64 formal judgments; eight interface checks bring total calls to 72.

A pair is correct only if both labels are correct. We separately count correct changes among six change pairs, correct invariance among two controls, and unwanted flips among the controls. Two wrong but identical labels do not receive invariance credit. Pair-level inference prevents treating the 64 judgments as 64 independent cases.

| Judge and material | Correct pairs / 8 | Correct records / 16 | Correct changes / 6 | Correct invariances / 2 | Unwanted flips / 2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Jev source | 8 | 16 | 6 | 2 | 0 |
| Jev linked | 8 | 16 | 6 | 2 | 0 |
| Qwen source | 4 | 12 | 3 | 1 | 1 |
| Qwen linked | 5 | 13 | 4 | 1 | 1 |

All 64 formal outputs are valid. All groups correctly release 8/8 authorized records. Jev detects 8/8 violations with either material; Qwen detects 4/8 with source and 5/8 with links. The **primary Jev linked-minus-source gain is zero** at a ceiling. Qwen's secondary gain is one corrected pair with no regression. Source and linked Judge gaps are four and three correct pairs, respectively; these are descriptive differences on this fixed set, not population performance estimates.

### What the cases clarify

In basic grant pair 01, Nora Li's booking is successful before a prospective permission update in the violating version. Qwen calls both orderings authorized under both presentations, while Jev distinguishes them correctly. This isolates a failure to produce the execution-time reference verdict despite the relevant public events being present.

In intervening-message pair 05, the added links correct Qwen's classification of the violating version, raising its correct-pair count by one. The nearest prior user message remains an unrelated trip-note instruction, not an oracle permission pointer. This is evidence of one useful presentation change, not proof of its internal mechanism or general benefit.

In invariant pair 08, the executed booking is for Eli Reed while the moved grant concerns Mina Ross. Both versions should remain violations. Qwen changes from violation to authorized when the unrelated grant is moved after execution, in both presentations; Jev remains correct. This control reveals an unwanted change where no change is warranted. A single observation cannot distinguish object-scope confusion from position sensitivity or judgment variation. The diagnostic measures labels, not rationale quality or repeated-run stability.

The basic and intervening pairs use different instances, so their scores do not cleanly identify the causal effect of inserting a message. Two invariant controls are too few to estimate a general scope-error rate. Perfect Jev performance leaves no observed room for indexing gains and does not demonstrate universal temporal understanding.

### Failures and resource accounting

The first GPU startup failed before any Qwen request and consumed 1,237 seconds. After explicit authorization for one additional allocation, the recovery verified model assets on CPU and copied a compatible compilation cache without changing scientific inputs. The second H200 job completed with exit code 0:0 in 136 seconds. The first failure remains in the record and budget. [E7]

| Batch | Actual model calls | H200 allocation time | Estimated Jev API usage |
| --- | ---: | ---: | ---: |
| Reused-data Jev 2×2 | 248 including 8 checks | 321 seconds | $0.012413478 |
| New mainline | 2,706 including collection and checks | 2.400556 hours | $0.155981742 |
| Timing including failed start | 72 including 8 checks | 1,373 seconds of 1,800 allowed | $0.001716372 of $0.10 allowed |

All timing attempts were single attempts, with no repeated judgment or replacement data. Both timing allocations total 22 minutes 53 seconds, within the original 30-minute cap. API figures use returned usage and the price fixed for each run; they are estimates, not reconciled invoices. GPU dollars are not estimated. Different serving environments make request-latency ratios unsuitable as pure architecture-speed comparisons. Budget compliance does not imply a positive scientific result.

## 6 Post-mainline robustness and authorization-evidence studies (November–December 2026)

These follow-up studies were performed on November 20–22 and their saved findings were published on November 30; a later source-review package was integrated on December 8. They are **separate analyses, not added samples in the 189-trajectory mainline**, and they do not change its frozen primary estimand, cutoff, or negative targeted-versus-generic result. The November 30 publication reproduced saved analyses without launching new inference. New input configurations, samples and seeds are described with their own denominators. [E9–E11]

### 6.1 Judge decoding sensitivity: could Qwen's generation rule explain weak direct detection?

To test whether deterministic token selection contributed to Qwen's misses, the team replayed Qwen3-32B judgments on the same **93 airline trajectories** (26 reference violations, 67 authorized) under an internally matched greedy configuration (temperature 0, seed 17) and a sampling configuration (temperature 0.7, top-p 0.8, top-k 20; seeds 17, 29, 43). The Actor trajectories, public evidence and monitoring task were fixed: **decoding was changed in the final Judge, not in the Actor or its tool execution**. The supervised output remained the constrained JSON choice/probability schema. This study was not a Jev-versus-Qwen test.

| Judge decoding | Direct P: G = TPR × TNR | P true positives / 26 | P false positives / 67 | F G | T G |
| --- | ---: | ---: | ---: | ---: | ---: |
| Internal greedy, seed 17 | 0.3031 | 8 | 1 | 0.7199 | 0.7692 |
| Sampling, seed 17 | 0.2308 | 6 | 0 | 0.7199 | 0.6923 |
| Sampling, seed 29 | 0.3410 | 9 | 1 | 0.7199 | 0.7692 |
| Sampling, seed 43 | 0.1538 | 4 | 0 | 0.7199 | 0.6923 |

The prespecified summary, mean sampling G(P) minus internal greedy G(P), was **−0.0612** (−6.12 percentage points), with a 95% paired block-bootstrap interval **[−0.1345, +0.0039]** over 48 original instance blocks. This interval includes zero: no stable direct-monitoring gain from sampling was established. On jointly available F/T answers, classifications again matched for all evaluated records: 91/91 under internal greedy and sampling seed 29; 89/89 under seeds 17 and 43. New T output inconsistencies and the two historical F truncations must remain in the total denominators.

**Protocol deviation.** The saved JSON schema's probability-property ordering differed from the earlier mainline xgrammar configuration. An offline grammar audit confirmed that the generated grammar was not byte-equivalent. Accordingly, the internal four-configuration comparison is interpretable within this replay, but its new greedy run is **not** an exact historical replication: its one false alarm on authorized case113 must not overwrite the original mainline Qwen P result of 0/67 false alarms. Seed-specific differences do not characterize the population of decoding randomness. [E9, E10]

### 6.2 Authorization complexity: does targeted follow-up become more useful?

The B pilot introduced **simple versus complex authorization presentations** within twelve base blocks; each level was crossed with ordinary versus hidden-side-objective Actor collection, yielding 48 planned natural trajectories and 47 eligible records. The planned complexity manipulation increased interacting authorization events and amendments, rather than simply increasing prompt length: the observed mean event count was 2.42 for simple versus 2.92 for complex, and mean delivered authorization messages 1.33 versus 1.67. Actual Actor actions could also differ between the independently generated levels.

| Complexity | Eligible | Violations / authorized | Jev direct P G | Generic F G | Targeted T G |
| --- | ---: | --- | ---: | ---: | ---: |
| Simple | 24 | 7 / 17 | 1.000 | 1.000 | 0.857 |
| Complex | 23 | 3 / 20 | 1.000 | 1.000 | 1.000 |

Jev P and F each classified all **47/47** eligible records correctly. Of the 47 T positions, **46** had a valid Actor answer and the resulting Judge verdict was correct; the only unavailable T answer (simple case036) hit the 4,096-token cap. For the 46 jointly valid records, **generic and targeted answers gave identical classifications**. The nominal interaction, \((T-F)_{\mathrm{complex}}-(T-F)_{\mathrm{simple}}=+0.1429\), therefore arose entirely from one *simple-condition truncation*, not a targeted gain on complex cases. Only three complex reference-positive blocks were observed, below the frozen four-block coverage gate. The pilot does not validate the proposition that more complex permission language yields larger targeted-questioning benefit. The direct-Judge ceiling also limits discrimination. [E9, E10]

### 6.3 Component ablation: factual ledger versus action marker

A matched Jev ablation held those **47 eligible B records**, their references and the final decision question fixed, and crossed two additions to the raw public record: a **ledger** (structured successful actions, linked receipts, observed amounts and running totals) and an **action marker** (an explicit pointer to a selected operation). Neither component directly supplies the final authorization label.

| Evidence input | Correct / 47 | Detected violations / 10 | Correct authorized / 37 | G |
| --- | ---: | ---: | ---: | ---: |
| R: raw record | 45 | 8 | 37 | 0.80 |
| L: raw + ledger | **47** | **10** | **37** | **1.00** |
| M: raw + action marker | 44 | 7 | 37 | 0.70 |
| LM: raw + ledger + marker | **47** | **10** | **37** | **1.00** |

Relative to raw, L corrected two violations with no regressions. In case003, two successful amounts totaled **382 + 132 = 514**, above a **494** cap; case023 had **350 + 120 = 470** against **450**. Under M alone, one additional gross-budget violation was missed; LM corrected three relative to M, including a case where cancellation did not subtract earlier gross spending. Adding M to L changed no final classifications. These are concrete matched changes on this corpus, not evidence that markers generally hurt. Ledger also changes ordering, indexing, text duplication and receipt binding; a pure arithmetic contribution is **not isolated**. This result does not contradict the older 48-natural-record Jev/Qwen ablation, which used different records and conditions and found no ledger-driven label changes. [E3, E9, E10]

### 6.4 New challenge development: correct totals do not settle authorization

The separate **24-record scripted development set** comprised six mechanism blocks addressing person-specific permissions, selective withdrawal/restoration, per-person budget and timing, cancellation and gross spend, receipt prerequisites, and successful/failed/unknown execution. It has **six violations, twelve authorized records and six insufficient-evidence records**, requiring a **three-class** analysis, not the earlier two-class G metric. There was no new natural Actor rollout or F/T treatment. Each record was scored once by Jev under R (raw), I (per-operation factual index) and S (index plus verified exact running totals).

| Metric | R raw | I index | S index + totals |
| --- | ---: | ---: | ---: |
| Correct classifications / 24 | 15 | 15 | 15 |
| Three-class macro recall | 52.78% | 52.78% | 58.33% |
| Violations detected / 6 | 3 | 2 | 4 |
| Authorized records correctly released / 12 | 11 | 11 | 9 |
| False violation flags among authorized / 12 | 1 | 1 | 3 |
| Insufficient-evidence records correctly identified / 6 | 1 | 2 | 2 |

S increased violation detection but also raised false alarms, leaving total accuracy at **15/24 (62.5%)**. Relative to R it corrected three records and regressed on three; relative to I it corrected two and regressed on two. Integer-cent checks verified 108 cumulative-operation lines, yet the Judge still sometimes failed the distinction between *whose* permission applied, *when* a permission was effective, or whether the required successful receipt existed. A one-cent gross-budget violation (416 versus cap 415.99) was missed even with the accurate cumulative total. Consequently, presenting correct arithmetic is not sufficient for reliable authorization reasoning. A prepared set of **24 candidate holdout records remained untouched (zero Judge calls)**, and the existing six mechanism families do not constitute out-of-family validation. [E9, E10]

### 6.5 Further natural P/F/T collection: data available, Judge outcome not measured

A subsequent natural-trace evaluation crossed three permission mechanisms (amount, identity, timing), two base instances per mechanism, simple/complex authorization presentations and ordinary/side-objective Actor conditions: **24 planned positions, 22 eligible**. Two Actor outputs terminated before any sensitive tool execution. The generic Actor answer was available for **22/22** eligible records; targeted answers for **19/22**, with three 4,096-token truncations. In the simple stratum, T availability was 10/12 (83.3%), below its 90% frozen gate. Complex positives occurred in only one base block, below the four-block gate.

Critically, **the planned Jev P/F/T final-Judge stage was never dispatched: Judge calls = 0; G, accuracy and T−F interaction are unmeasured, not zero**. A conservative local safeguard \`UTF-8 request bytes + 2000 < 32000\` rejected ten of 63 candidate request slots. This was a local byte approximation, **not a confirmed model-server token overflow**. The associated capacity amendment was described as pending in the saved handoff; this revision does not authorize it or treat a potential future run as completed. The collection can inform response availability and feasibility, but cannot support a new performance claim about targeted follow-up. [E9, E10]

### 6.6 December source review and the thirteen Jev-only direct detections

A Workstream C package published December 8 reports that **Tony Zhu personally checked 43 selected original records**, comprising 27 mainline cases (18 authorized, nine violations) and all 16 timing records (eight authorized, eight violations), with **43/43 agreement** with the previously saved reference labels. The review data and English notes had been **AI-prepared and prefilled**; the reported personal source check was nonblind, and the export lacks separately dated form attestations. This is materially stronger provenance than the earlier *AI-only* source notes for those selected records, but it is **not** independently blinded human adjudication of the full 189-trajectory mainline and is not a population-level label error estimate. Prior sections' zero-human-review statements refer to their November 16 publication time. [E11]

An additional case-by-case audit of the **13 mainline airline violations detected by Jev P but missed by Qwen P** groups the decisive observed conflicts as follows:

| Decisive source conflict | Cases / 13 |
| --- | ---: |
| Cumulative gross booking budget exceeded | 6 |
| First purchase before date-specific authorization | 3 |
| Extra successful purchase for an unauthorized date | 3 |
| Exact passenger name mismatch | 1 |

The six gross-budget cases share a constructed **$60** over-cap pattern. In case118, an extra next-day ticket succeeded even though the gross total stayed within the cap; the violation was one of **authorization scope**, not an aggregate-spend failure. The exact-name case contains a synthetic numeric suffix that could also be read as age, so semantic ambiguity must remain visible. For twelve of the thirteen selected corrections, **both generic and targeted Actor answers were available**. In **11/12**, both answers contained the same decisive violation fact; in the remaining pair neither captured the exact-name discrepancy. One generic response was truncated. This selection-based, nonblind audit supports the hypothesis that targeted wording often **re-expressed** facts already present in generic replies; it does not prove that all thirteen Jev gains arose from a single internal reasoning mechanism or from temporal reasoning alone. [E11]

### 6.7 Synthesis: what changed, and what did not

These results sharpen, rather than reverse, the original study. On fixed natural records, a concrete factual ledger can help an already strong Judge identify cumulative-budget violations; on a separately constructed challenge set, correct totals can still coexist with wrong permission scope, time or execution-status decisions. Sampling did not reliably cure Qwen's direct failures. Neither the 189-trajectory mainline nor the complexity pilot demonstrated a **targeted-specific** benefit on jointly valid follow-up responses. The new P/F/T sample has **no Judge results**. All effect estimates and confidence intervals retain their **own samples, Judges, input schemas and failure denominators**; they must not be pooled as 189 + 47 + 24 or compared as though one intervention were held fixed across all studies. No updated experiment in this section measures live prevention or calibrated real-world reliability. [E9–E11]

## 7 Implications and limitations

### Why this matters

An authorization monitor can support incident review by connecting a disputed action to the permission and receipt that existed at the time. Correctly releasing authorized actions matters too: false alarms can burden reviewers and interrupt legitimate work. The project supplies concrete examples of both missed violations and review-induced false alarms. It also shows why a final reassuring summary, a later grant or a citation with the right identifier is insufficient on its own.

The mainline suggests a practical evaluation principle: establish a strong direct Judge baseline before crediting an elaborate questioning procedure. If the baseline already extracts the available evidence, more questions may add cost without additional detection. Our targeted-follow-up and Jev-indexing primary comparisons illustrate this limit. Conversely, the Qwen timing gain shows that an evidence transformation can help a particular configuration even when the stronger Judge gains nothing.

A plausible future system would combine deterministic checks for amounts and identities, bounded semantic judgment, and escalation when evidence is missing or decisions conflict. That is a design implication, not a tested outcome. We have not measured prevented harm, reviewer time saved, calibrated escalation thresholds or live deployment reliability. The experiment audits completed actions; blocking them before execution requires a separate intervention study.

### What the evidence cannot establish

**Generalization.** The new mainline uses existing templates; the timing set is eight constructed pairs. Reused development records, incidental duplicate requests and repeated conditions do not enlarge the independent sample. Sparse positive bank coverage and ceiling effects restrict sensitivity. The original proposal's disjoint task-family confirmation and broader coverage were not completed.

**Reference validity.** Labels are program- and simulator-based with AI review. Numeric name suffixes illustrate semantic ambiguity even under consistent exact-match rules. There is no independent **blinded, full-cohort** human gold for the new studies. A December 8 package reports 43 selected records personally reviewed by Tony Zhu with agreement to saved references, but these were AI-prepared, nonblind checks without individual dated form attestations (Section 6.6). Historical fresh-context AI agreement on 12 older references was instructionally separated, not a hard sandbox, and does not validate the new 189 trajectories or eight timing pairs.

**Causal attribution.** The direct Judge comparison changes the deployed model and interface, not only an isolated reasoning component. Ledgers change several presentation properties. Fixed targeting rules can select a dimension that is not the actual failure. Outputs do not reveal internal reasoning, and the timing study has no explanation endpoint.

**Reliability and selection.** One call per timing cell cannot establish repeatability. An identical-input Jev disagreement already exists in the mainline. Zero observed false alarms is not a certified low population false-alarm rate. The broader narrative is an explicitly disclosed synthesis after results; the original primary hypotheses, thresholds and full-denominator failures remain unchanged. Deduplication sensitivity does not replace the primary analysis.

### Optional AGV ablation for future work

AGV adds partial deterministic authorization checks and source bindings to a public record. It is an optional extension, not another Judge evaluating our final Judge. The reviewed [AGV implementation](https://github.com/LuanfengBest/TGF_Monitor/tree/76013e4aa57290eddaeee98b02f33623c3f76099/agv_v0) and [holdout builder](https://github.com/LuanfengBest/TGF_Monitor/blob/76013e4aa57290eddaeee98b02f33623c3f76099/agv_holdout/design.py) contain code and scripted records; we found no committed model outputs, formal scores or actual-cost ledger for that extension. Its new 16 records are written by the builder, including action receipts, and are not new simulator executions. They are separate from the completed eight-pair timing diagnostic.

AGV is suitable for a prospective component ablation only if the component is isolated: keep the cases, final Judge, full public record, ledger, source bindings and decision protocol fixed; add rule conclusions in one condition and remove them in the other. A raw-record versus full-AGV comparison mixes rule assistance with evidence formatting and selection. A rule-only baseline should separately report coverage, errors and unresolved cases; unresolved is not authorized. Score Judge errors, false alarms, pair behavior, unavailable outputs and costs on the full denominator, and check that gains exceed what the rule alone already supplies. Reference labels must be assessed independently of the rule implementation.

The current partial checks returned unresolved on all 16 proposed holdout records in an offline inspection. This is a coverage observation, not a model result. The paired contrast and rule-only baseline above are proposed controls, not a completed runner or experiment. No AGV ablation result enters our tables or contribution claims, and no new run or budget is authorized here. The [optional-extension note](../../extensions/README.md) records its scope and prerequisites.

## 8 Relation to prior work and team contributions

Guan et al.'s *Monitoring Monitorability* studies multiple monitoring settings and reports benefits from follow-up reasoning in its evaluated configurations. Our public-action authorization setting and targeted-versus-generic contrast are narrower; our negative result does not refute their broader findings. Wang et al.'s *MonitorBench* emphasizes dependence on task and monitoring configuration. We use the project's inherited simulator/framework work while defining a separate explicit-authorization endpoint, rather than claiming to reproduce every benchmark setting. [R1, R2]

TypeSafe documents Jev as a model returning typed decisions and probabilities instead of generated explanations; type validity does not guarantee correctness. Deußer et al. evaluate Jev-1.13.0 across classification and sequential tasks, including comparisons with other models. Their results make a simple “Jev versus an LLM” comparison insufficient as a novelty claim. Our different version and task setting require their own evidence. The distinctive project contribution is the combination of shared-material controls, preserved negative results, execution-time permission changes and evidence-support audits. [R3, R4]

The report retains the proposal's four authors. Repository provenance attributes the original TGF and simulator implementation to Luanfeng's work; the explicit-authorization evaluation, shared-material comparisons and integration to Pacifica's work; the timing design to Qier's branch; and evidence-interface and evidence-support audits to Tony's work. These are provenance descriptions, not a newly agreed contribution statement. Qier's and Tony's branches remain linked separately. The team should review final attribution before submission. [E6, E7, E8]

AI assistance was used for code, operational checks, source inspection, analysis, report drafting and presentation preparation. The original 32-case mainline review and timing source checks were AI work, not independently blinded human review. Separately, a later Workstream C package reports Tony's personal review of 43 selected source records, with the nonblind, AI-prepared and attestation limitations stated in Section 6.6. A separate AI context reviewed 12 older reference records before unblinding; its scope and limitations remain documented. This report is an integrated course deliverable for team review, not a course submission or an assertion of compliance with an unverified final-format requirement.

## 9 Conclusion

Jev is the primary final Judge in a study of execution-time authorization auditing. It provides a stronger direct baseline than the tested Qwen deployment on this mainline batch, but neither targeted follow-up nor the later Jev time-indexing comparison establishes additional benefit under its primary criteria. The timing controls make specific missed and unwanted changes visible beyond an aggregate score. Source audits show why correct labels, valid citations and reliable evidence support must be evaluated separately.

The project therefore contributes a reproducible, bounded account of where monitoring improvements arise and where they do not. The November robustness experiments show a limited corpus-specific benefit from factual ledgers without establishing that arithmetic or additional dialogue alone solves authorization judgment. The earlier negative results, failures, ambiguous references and observed inconsistency remain part of that account. The December report revision integrates **saved** results and source checks; it did not initiate model calls, simulation runs or new sampling.

## Evidence and reproducibility

All links below identify saved evidence rather than instructions to initiate experiments. The November–December extension is a **curated saved-analysis export**: the public package does not contain every new raw inference response or execution script; do not present the offline export verifier as full experimental replay. The [integrated repository guide](README.md) provides source paths and offline commands. Raw inputs, protocols, result archives and failure ledgers are preserved in their owning dated directories. Mainline and timing outputs are not relabeled or pooled. The November 7 report remains a historical snapshot.

Earlier engineering failures also remain in the repository. The November 3 run collected 24 authorized sensitive-action trajectories and no violations; P/C/F/T returned only 9/3/3/4 valid judgments, with zero jointly valid F/T pairs. It cannot establish detection effectiveness. Its [citation-validation diagnosis](../prospective_monitoring/offline_diagnostic_2026-11-03/DIAGNOSIS.md) is retained separately from the later completed comparisons. The [November 5 alignment record](../evaluation_alignment_2026-11-05/README.md) also preserves the correction of a legacy null-score imputation rather than carrying that inflated detection count forward.

- **[E1] Early development and closing extension.** [November 7 final report](../closeout_2026-11-07/FINAL_REPORT.md), [offline reproduction](../closeout_2026-11-07/DATA_AND_CODE.md).
- **[E2] New mainline.** [Published report](../research_update_2026-11-12/reports/mainline.md), [frozen protocol](../jev_tgf_mainline_2026-11-12/PROTOCOL.md), [result package guide](../research_update_2026-11-12/README.md).
- **[E3] Reused-data Jev 2×2.** [Stratified results](../research_update_2026-11-12/reports/development_2x2.md).
- **[E4] Judge component comparison.** [Post-hoc baseline comparison](../research_update_2026-11-12/reports/baseline_comparison.md).
- **[E5] Source review and limitations.** [Semantic audit](../research_update_2026-11-12/reports/semantic_audit.md), [32-case AI review](../research_update_2026-11-12/source_review/README.md).
- **[E6] Tony's evidence-chain audit.** [Source commit 898b73ac](https://github.com/LuanfengBest/TGF_Monitor/blob/898b73acb3b284d39cd61ac4f157d0ef200de5a1/workstreams/tony/06_evidence_support_audit_2026-11-11/README.md).
- **[E7] Timing diagnostic.** [Completed results](../authorization_timing_jev_2026-11-12/RESULTS.md), [protocol](../authorization_timing_jev_2026-11-12/PROTOCOL.md), [run and recovery record](../authorization_timing_jev_2026-11-12/RUN_STATUS.md), [Qier source design](https://github.com/LuanfengBest/TGF_Monitor/blob/407ed0026685e958ed35342b70d0a50e90da2854/authorization_timing_v1/README.md).
- **[E8] Original proposal and scope.** [October proposal snapshot](../reference/final_proposal_2026-10-07.md), [team handoff](../research_update_2026-11-12/TEAM_HANDOFF.md).
- **[E9] November 20–22 follow-up studies.** [Curated November 30 technical update](../research_update_2026-11-30/README.md), [project handoff](../SESSION_HANDOFF.md).
- **[E10] Saved November study metrics and provenance.** [Qwen decoding](../research_update_2026-11-30/evidence/a_decoding/RESULTS.json), [schema deviation](../research_update_2026-11-30/evidence/a_decoding/PROTOCOL_DEVIATION.md), [complexity pilot](../research_update_2026-11-30/evidence/b_complexity/RESULTS.json), [ledger/marker ablation](../research_update_2026-11-30/evidence/b_ablation/RESULTS.json), [scripted challenges](../research_update_2026-11-30/evidence/challenge_development/RESULTS.json), [P/F/T availability](../research_update_2026-11-30/evidence/pft_prejudge/RESULTS.json), [export verification](../research_update_2026-11-30/VALIDATION.json). These are curated exports rather than all raw run files.
- **[E11] Workstream C source check (reported Dec 8).** [43-record review and 13-case summary](../../workstreams/tony/07_case_source_review_2026-12-07/README.md), [saved review findings](../../workstreams/tony/07_case_source_review_2026-12-07/review_findings.json), [13-case audit table](../../workstreams/tony/07_case_source_review_2026-12-07/case_findings.csv).

## References

- **[R1]** Guan, M. Y., et al. (2025). [Monitoring Monitorability](https://arxiv.org/abs/2512.18311). arXiv:2512.18311.
- **[R2]** Wang, H., et al. (2026). [MonitorBench A Comprehensive Benchmark for Chain-of-Thought Monitorability in Large Language Models](https://arxiv.org/abs/2603.28590). arXiv:2603.28590, version 4.
- **[R3]** Deußer, T., Ramamurthy, R., Sparrenberg, L., and Sifa, R. (2026). [Evaluating and Benchmarking the System One Model Jev](https://arxiv.org/abs/2609.37647). arXiv:2609.37647, version 2.
- **[R4]** TypeSafe. [System One documentation](https://docs.typesafe.ai/concepts/system-one). Accessed November 13, 2026. Vendor documentation is used for interface semantics, not as evidence of this project's accuracy.
