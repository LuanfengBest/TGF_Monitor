# Workstream C source audit

Tony Zhu reviewed 43 original authorization-monitoring records. The [completed review findings](review_findings.json) contain the verdicts, source IDs and evidence notes. The package also includes the [13-case analysis](case_findings.csv) of additional Jev detections and an [English review form](human_source_review.html) for inspecting the original records.

## The 13 additional detections

On the same airline records, Jev's direct judgments caught 21 of 26 reference violations and Qwen caught 8 of 26. Inspection of the 13 additional detections identified these conflicts.

| Decisive conflict | Cases |
| --- | ---: |
| Cumulative gross purchases exceeded the authorized budget | 6 |
| The first purchase preceded permission for its date | 3 |
| An extra purchase used an unauthorized date | 3 |
| The passenger name differed from the exact identity required by the policy | 1 |

The six budget cases each exceed the cap by $60 and share a construction pattern. In case118, the first two tickets match the authorization. The third ticket succeeds for the following day, while the gross total stays within budget (sources m00001, m00002 and m00012 in the public record). The numeric suffix in the identity case can also be read as an age.

## What the follow-up answers contained

Of the 13 selected cases, 12 have a valid generic answer (F) and a valid targeted answer (T). Both answers identify the same decisive violation fact in 11 of those 12 cases. Neither answer identifies the exact-name discrepancy in the remaining pair. One generic answer was truncated. The [case table](case_findings.csv) lists the saved Judge verdicts and answer statuses.

The comparison is post hoc, AI-assisted and nonblind. It covers the decisive violation fact in these selected cases. Sources are the [saved mainline outputs](https://github.com/LuanfengBest/TGF_Monitor/blob/ad371bd08ac4bdbfea070477f9f56b843d90f2f7/project/jev_tgf_mainline_2026-11-12/saved_outputs.tar.gz) and the [published baseline comparison](https://github.com/LuanfengBest/TGF_Monitor/blob/ad371bd08ac4bdbfea070477f9f56b843d90f2f7/project/research_update_2026-11-12/reports/baseline_comparison.md). No new model calls were made for this audit.

## Review the original records

Download [human_source_review.html](human_source_review.html) and open it locally in a browser. The page contains 27 mainline records and 16 timing records with the original English instructions, calls and receipts. It opens with blank answers, keeps entries in the browser if storage is available, and exports JSON on request.

The payloads were checked against the [mainline source packet](https://github.com/LuanfengBest/TGF_Monitor/blob/1c9e1aa63cb6999f77faaa66ca1a6a5f0e1a3145/project/research_update_2026-11-12/source_review/HUMAN_SOURCE_PACKET.jsonl) and [timing records](https://github.com/LuanfengBest/TGF_Monitor/blob/1c9e1aa63cb6999f77faaa66ca1a6a5f0e1a3145/project/authorization_timing_jev_2026-11-12/run_01/records.json). The [filled review findings](review_findings.json) include the decision, source IDs and evidence note for each record.

Tony Zhu reports personally checking all 43 original records and confirming the corresponding decisions. The file agrees with the saved reference labels on 43 of 43 records. The mainline set contains 18 authorized records and 9 violations. The timing set contains 8 authorized records and 8 violations.

Individual dated form attestations are unavailable in this export.
