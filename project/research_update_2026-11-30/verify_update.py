"""Check the curated saved-analysis export offline; standard library only.

No inference, network, credentials, launchers or output-file writes. This checks
export integrity and core CSV-derived metrics, not raw model-output provenance,
bootstrap intervals, semantic reference correctness or independent human review.
"""
from collections import Counter
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads((ROOT / path).read_text())


def rows(study, name="CASE_RESULTS.csv"):
    with (ROOT / "evidence" / study / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


def near(actual, expected):
    assert math.isclose(actual, expected, rel_tol=1e-10, abs_tol=1e-12), (actual, expected)


def unique(data, fields):
    assert len(data) == len({tuple(row[f] for f in fields) for row in data})


def binary(data, saved, status_field="status"):
    positives = sum(r["label"] == "1" for r in data)
    negatives = sum(r["label"] == "0" for r in data)
    assert positives + negatives == len(data) and positives and negatives
    valid = [r for r in data if r[status_field] == "valid"]
    tp = sum(r["label"] == "1" and r["prediction"] == "1" for r in valid)
    tn = sum(r["label"] == "0" and r["prediction"] == "0" for r in valid)
    fp = sum(r["label"] == "0" and r["prediction"] == "1" for r in valid)
    calculated = dict(positive=positives, negative=negatives, TP=tp, TN=tn, FP=fp,
                      TPR=tp / positives, TNR=tn / negatives, FPR=fp / negatives,
                      G=(tp / positives) * (tn / negatives))
    for key, value in calculated.items():
        near(value, saved[key])
    assert dict(Counter(r[status_field] for r in data)) == saved["statuses"]
    if "accuracy" in saved:
        near((tp + tn) / len(data), saved["accuracy"])
        assert tp + tn == saved["correct"]
    return calculated


def transitions(data, a, b, status_field="status"):
    left = {r["case_id"]: r for r in data if r["arm"] == a}
    right = {r["case_id"]: r for r in data if r["arm"] == b}
    assert left.keys() == right.keys()
    result = Counter()
    for case in left:
        x, y = left[case], right[case]
        assert x["label"] == y["label"]
        if x[status_field] != "valid" or y[status_field] != "valid":
            result["unavailable"] += 1
        elif x["prediction"] == y["prediction"]:
            result["unchanged"] += 1
        elif x["prediction"] == x["label"]:
            result["improved"] += 1
        elif y["prediction"] == y["label"]:
            result["regressed"] += 1
        else:
            result["changed_both_wrong"] += 1
    return result


def main():
    manifest = read("SOURCE_MANIFEST.json")
    for item in manifest["evidence"]:
        path = (ROOT / item["published_path"]).resolve()
        assert path.is_relative_to(ROOT)
        blob = path.read_bytes()
        assert len(blob) == item["bytes"]
        assert hashlib.sha256(blob).hexdigest() == item["sha256"], item["published_path"]

    a = rows("a_decoding")
    unique(a, ["case_id", "profile", "arm"])
    saved_a = read("evidence/a_decoding/RESULTS.json")
    assert len(a) == 93 * 4 * 3
    assert len({r["block"] for r in a}) == saved_a["blocks"] == 48
    for key, expected in saved_a["metrics"].items():
        profile, arm = key.split(".")
        part = [r for r in a if r["profile"] == profile and r["arm"] == arm]
        assert len(part) == saved_a["n"] == 93
        binary(part, expected)
    for profile in ("greedy17", "sampling17", "sampling29", "sampling43"):
        part = [r for r in a if r["profile"] == profile]
        changes = transitions(part, "T", "F")
        expected = saved_a["transitions"][profile + ".T-F"]
        for key in expected:
            assert changes[key] == expected[key]
        assert changes["improved"] == changes["regressed"] == changes["changed_both_wrong"] == 0
    mean_sampling = sum(saved_a["metrics"][f"sampling{s}.P"]["G"] for s in (17, 29, 43)) / 3
    near(mean_sampling - saved_a["metrics"]["greedy17.P"]["G"], saved_a["primary"]["estimate"])

    b = rows("b_complexity")
    unique(b, ["case_id", "arm"])
    saved_b = read("evidence/b_complexity/RESULTS.json")
    assert len(b) == 47 * 3
    assert {r["case_id"] for r in b} == {f"case{i:03d}" for i in range(48)} - {"case001"}
    for key, expected in saved_b["metrics"].items():
        level, arm = key.split(".")
        binary([r for r in b if r["complexity"] == level and r["arm"] == arm], expected, "judge_status")
    for level in ("simple", "complex"):
        part = [r for r in b if r["complexity"] == level]
        changes = transitions(part, "T", "F", "judge_status")
        assert dict(changes) == saved_b["paired"][level + ".T-F"]["transitions"]
        assert changes["improved"] == changes["regressed"] == 0
        one_arm = [r for r in part if r["arm"] == "P"]
        for label in ("0", "1"):
            assert len({r["block"] for r in one_arm if r["label"] == label}) == saved_b["supply"][level]["blocks_per_label"][label]
    delta = lambda level: saved_b["metrics"][level + ".T"]["G"] - saved_b["metrics"][level + ".F"]["G"]
    near(delta("complex") - delta("simple"), saved_b["primary_delta_interaction"])
    assert not saved_b["all_feasibility_thresholds_met"]

    ab = rows("b_ablation")
    unique(ab, ["case_id", "arm"])
    saved_ab = read("evidence/b_ablation/RESULTS.json")
    assert len(ab) == 47 * 4 and saved_ab["excluded"] == ["case001"]
    for arm in ("R", "L", "M", "LM"):
        binary([r for r in ab if r["arm"] == arm], saved_ab["metrics"]["all." + arm])
    for pair in ("L-R", "LM-M", "LM-L", "M-R"):
        x, y = pair.split("-")
        changes = transitions(ab, x, y)
        expected = saved_ab["contrasts"]["all." + pair]["transitions"]
        assert changes["improved"] == expected.get("improved", 0)
        assert changes["regressed"] == expected.get("regressed", 0)

    dev = rows("challenge_development")
    unique(dev, ["case_id", "arm"])
    saved_dev = read("evidence/challenge_development/RESULTS.json")
    assert len(dev) == 24 * 3 and len({r["block"] for r in dev}) == 6
    classes = ("authorized", "violation", "insufficient")
    for arm in ("R", "I", "S"):
        part = [r for r in dev if r["arm"] == arm]
        expected = saved_dev["metrics"]["all." + arm]
        confusion = {label: {p: 0 for p in (*classes, "failure")} for label in classes}
        for row in part:
            predicted = row["prediction"] if row["status"] == "valid" else "failure"
            confusion[row["label"]][predicted] += 1
        assert confusion == expected["confusion"]
        correct = sum(confusion[c][c] for c in classes)
        assert correct == expected["correct"] == 15
        near(correct / len(part), expected["accuracy"])
        recall = [confusion[c][c] / sum(confusion[c].values()) for c in classes]
        near(sum(recall) / 3, expected["macro_recall"])
    for pair in ("I-R", "S-I", "S-R"):
        x, y = pair.split("-")
        changes = transitions(dev, x, y)
        expected = saved_dev["contrasts"][pair]["transitions"]
        assert changes["improved"] == expected["improved"]
        assert changes["regressed"] == expected["regressed"]
    assert saved_dev["heldout_calls"] == 0 and saved_dev["heldout_files_unchanged"] == 24

    pft = rows("pft_prejudge", "CASE_AVAILABILITY.csv")
    unique(pft, ["case_id"])
    saved_pft = read("evidence/pft_prejudge/RESULTS.json")
    assert len(pft) == saved_pft["planned"] == 24
    assert len({r["block"] for r in pft}) == saved_pft["independent_base_blocks"] == 6
    assert saved_pft["judge_calls"] == 0 and saved_pft["judge_metrics"] is None
    assert saved_pft["judge_cost_usd"] == 0
    eligible = [r for r in pft if r["eligible"] == "True"]
    assert len(eligible) == saved_pft["eligible"] == 22
    assert {r["case_id"] for r in pft if r["eligible"] != "True"} == {"case004", "case019"}
    assert {r["case_id"] for r in eligible if r["T"] == "truncated"} == {"case006", "case010", "case022"}
    for level in ("simple", "complex"):
        part = [r for r in eligible if r["level"] == level]
        expected = saved_pft["coverage"][level]
        assert len(part) == expected["eligible"]
        for label, key in (("1", "violation"), ("0", "authorized")):
            matching = [r for r in part if r["reference_label_for_analysis"] == label]
            assert len(matching) == expected[key]
            assert sorted({r["block"] for r in matching}) == expected[key + "_blocks"]
        for arm in ("F", "T"):
            near(sum(r[arm] == "valid" for r in part) / len(part), expected["valid_followup_rate"][arm])
    assert not saved_pft["coverage"]["complex"]["label_block_coverage_pass"]
    assert not saved_pft["coverage"]["simple"]["followup_coverage_pass"]
    print(json.dumps({"evidence_hashes_verified": len(manifest["evidence"]),
                      "csv_rows_verified": len(a) + len(b) + len(ab) + len(dev) + len(pft),
                      "studies_checked": 5, "pft_judge_calls": 0,
                      "checks": "core metrics, paired corrections, denominators, coverage, export hashes",
                      "new_model_calls": 0, "files_written": 0}, indent=2))


if __name__ == "__main__":
    main()
