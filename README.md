# Authorization Auditing with Jev as Final Judge

**Current project entry · November 30, 2026 experiment sync; December 11 report-source revision proposed.**

We study whether a monitor can match a successful agent action to the permission effective when it executed. Jev-1.14.0 is the primary final Judge; Qwen3-32B is the comparator. “Monitor” means the whole audit process, with the Judge producing its final classification. Reference labels come from separately specified rules and simulator records, with disclosed AI review; they are not independent human gold.

大白话：Agent 把事情办成了，不等于它有权这么做。我们检查“当时有没有许可”，并区分换 Judge、整理证据和追加追问各自带来了什么。当前主线是 **Jev as Final Judge 的执行时授权审计**。新结果显示：账本在旧 B 数据上有收益，但正确累计仍不能保证授权判断正确；定向追问相对普通追问的优势尚未建立。最新 P/F/T 采集已完成，Judge 尚未调用，不能填写效果结论。

## Start here

| Purpose | Entry |
| --- | --- |
| Read the latest findings and experiment status | [November 30 update: overview, technical details and figures](project/research_update_2026-11-30/README.md) |
| Inspect the latest saved analysis data | [Source manifest](project/research_update_2026-11-30/SOURCE_MANIFEST.json), [validation](project/research_update_2026-11-30/VALIDATION.json), [offline verifier](project/research_update_2026-11-30/verify_update.py) |
| Understand the completed study | [Updated Final Report PDF (December 11)](project/final_report_2026-11-13/deliverables/Authorization_Auditing_Final_Project_Report_Clean_2026-12-11.pdf) · [current Markdown source](project/final_report_2026-11-13/FINAL_REPORT.md). The original [PDF](project/final_report_2026-11-13/deliverables/Authorization_Auditing_Report.pdf) and [Word](project/final_report_2026-11-13/deliverables/Authorization_Auditing_Report.docx) remain historical November editions. |
| Prepare the stage report in a new session | [Session handoff](project/SESSION_HANDOFF.md) |
| Present the evidence | [17-slide text](project/final_report_2026-11-13/SLIDES.md), [Chinese notes](project/final_report_2026-11-13/SPEAKER_NOTES_ZH.md), [deliverable guide](project/final_report_2026-11-13/README.md) |
| Reproduce saved analyses without inference | [CPU reproduction](REPRODUCE.md); `python3 -B verify.py` in the prepared environment |
| Find earlier experiments and failures | [Archive registry](archive/README.md) |
| Understand AGV's status | [Optional extensions](extensions/README.md): proposed ablation, no published AGV effectiveness result |

The Final Report source and **updated, Unicode-typeset December PDF** include the November 20–22 studies and the selected December 8 source review. The separate original November Word/PDF and 17-slide materials remain historical editions. The repaired PDF replaces the previous hand-generated December PDF that had broken characters and spacing.

## Latest findings and their boundaries

| November 20–22 comparison | Saved result | Interpretation |
| --- | --- | --- |
| Qwen decoding, 93 airline records / 48 blocks | Mean sampled G(P) minus greedy −6.12 percentage points, 95% block interval [−13.45, +0.39] | No sampling improvement established. Schema property order changed from the historical run; this is an internal replay comparison, not an exact historical replication |
| B complexity pilot, 48 slots / 47 eligible | Jev P 47/47 correct; joint-valid F/T agree on 46/46 | Positive 14.29-point interaction comes entirely from one simple-arm T truncation; complex positive-block coverage failed |
| B ledger × action-marker ablation | Raw 45/47, ledger 47/47, marker 44/47, both 47/47 | Ledger benefit on this fixed corpus; indexing, repetition and arithmetic contributions not isolated |
| Scripted challenge development, 24 records / 6 blocks | R/I/S all 15/24 correct; S macro recall rises from 52.78% to 58.33%, with more legal false alarms | Correct totals do not ensure correct permission binding; no overall accuracy gain. Candidate held-out calls remain 0 |
| New natural-trajectory P/F/T, 24 slots / 6 blocks | 22 eligible; F 22/22, T 19/22 complete; Judge calls 0 | Actor stage complete, local capacity guard stopped judging before dispatch. Accuracy and interaction are unmeasured; two feasibility gates already failed |

See the [full update](project/research_update_2026-11-30/README.md) for denominators, failure cases, protocol deviation, paired changes and evidence. P means no follow-up and can include a public fact ledger; it is not synonymous with raw-only input. These are separate diagnostic studies, not stages of one pipeline or independent samples that can be pooled. Independent human review remains **0**. The November 30 sync ran offline checks only.

## Earlier completed study (November 13–16)

| Comparison | Saved result | Interpretation |
| --- | --- | --- |
| Same direct material, airline | Jev 21/26 vs Qwen 8/26 violations detected; both 0/67 false alarms | Post-hoc component comparison on one batch, not a general model ranking |
| Jev targeted vs generic follow-up | Score difference 0.0499425947, paired 95% interval [0, 0.1439409091]; latency ratio 1.1014 | Failed the prespecified 0.05 gain and 1.10 latency criteria |
| Both airline follow-up answers valid | Within each Judge, F/T classifications agree on all 91 records | Full-denominator differences come from two generic-answer truncations; retain these failures in the primary analysis |
| Eight-pair timing diagnostic | Jev 8/8 → 8/8; Qwen 4/8 → 5/8 with time links | Primary Jev indexing gain zero; Qwen one-pair gain is secondary |
| Earlier controls and evidence audits | No established targeted-follow-up advantage; cumulative evidence fixed only one of six blocks | Negative results and output failures remain part of the study |

The mainline has **189 eligible trajectories** from existing task templates. The timing study has **8 constructed pairs / 16 scripted simulator records**, with 64 formal judgments and 8 smoke calls. Calls, conditions and repeated records are not independent samples. These studies are reported separately.

The contribution is a reproducible empirical separation of Judge choice, evidence presentation, follow-up and output availability. Timing/scope controls and citation audits expose specific failure modes beyond an aggregate score. A useful implication is to establish a strong direct baseline before adding steps to a monitor. We have not demonstrated prevented harm, human time savings, calibration or deployment reliability.

Independent human review of the new studies is **0**. The 32-case mainline review is nonblind AI work. Numeric-name ambiguity, limited template coverage, ceiling effects and one observed Jev disagreement on identical requests remain explicit limitations. The revised narrative is a post-hoc synthesis; it does not replace the original hypotheses or their negative outcomes.

## Repository policy

This README owns the current narrative and navigation. The [project index](project/README.md) locates evidence; the [session handoff](project/SESSION_HANDOFF.md) owns current status and pending work. Historical “current”, “pending” and “next experiment” statements apply only to their dated snapshots. The new update is a curated export of conclusions, analysis tables and figures, with explicit reproduction limits; it is not a full release of the new raw runs or execution code.

Earlier experiments are **archived in place**. Their module paths are still imported by later code and sealed in frozen manifests, so moving or deduplicating them would damage reproducibility. Raw inputs, outputs, references, failures, manifests and historical reports remain at their original paths. Redundant narrative checkpoints are under [archive/checkpoints](archive/checkpoints/2026-11-13/), with redirects at their former coordination paths. Archive status is not permission to rerun a launcher.

AGV remains on Luanfeng's separately pinned branch as an **optional extension with no completed AGV ablation in this report**. The new ledger/marker ablation is not an AGV result. Current pending work is independent source review, updating presentation materials and a decision on the stopped P/F/T Judge capacity amendment. No further inference, GPU allocation, held-out evaluation or sampling was performed by this publication update.

## Team and provenance

The proposal lists Pacifica Zhang, Luanfeng Wei, Qier An and Tony Zhu. Luanfeng provides the original TGF/simulator work and optional AGV code; Pacifica's workstream develops explicit authorization evaluation, shared-material comparisons and integration; Qier provides the timing-design source; Tony contributes execution, interface and evidence-support audits. [The report](project/final_report_2026-11-13/FINAL_REPORT.md#7-relation-to-prior-work-and-team-contributions) records the limits of this provenance-based attribution and AI assistance. Final attribution and course requirements still need team confirmation.

The project builds on [MonitorBench](https://github.com/ASTRAL-Group/MonitorBench) and the repository's agent simulators. Preserve [upstream documentation](MONITORBENCH_UPSTREAM.md), the [repository license](LICENSE) and [agent simulator license](datasets/dual_objective/agent/LICENSE). Upstream benchmark results are not this project's results.
