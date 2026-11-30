# Reproduce the saved results on CPU

This entry runs existing offline verifiers. It does not rerun an Actor, Judge, simulator, training job or cluster allocation. Passing means saved evidence reproduces the reported analyses; it does not provide new observations or independent human validation.

## Latest curated analysis export (November 30)

The [November 20–22 findings](project/research_update_2026-11-30/README.md) have a separate standard-library-only verifier:

```sh
python3 -B project/research_update_2026-11-30/verify_update.py
```

It checks 26 exported evidence hashes and 1,541 CSV rows across five studies: core binary/three-class metrics, paired corrections, failure denominators and P/F/T coverage. It also confirms that the latest P/F/T Judge metrics remain null and recorded calls remain zero. The package contains selected saved analyses, not all raw requests, responses or new execution code. This command does not recompute bootstrap intervals or independently verify semantic labels. A/B, ablation and challenge analyses were additionally rechecked against complete local saved runs before publishing; see [validation](project/research_update_2026-11-30/VALIDATION.json) and [source manifest](project/research_update_2026-11-30/SOURCE_MANIFEST.json).

The older `verify.py` below retains its four historical checks; it does not cover the November 30 export. No experiment launcher is invoked by either entry.

## Earlier study: set up once

Use Python 3.13 (verified for this closeout) and an isolated environment. Dependency installation requires a package source; verification itself uses local files only.

```sh
python3 -m venv .venv-offline
.venv-offline/bin/python -m pip install -r project/closeout_2026-11-07/requirements-offline.txt -r project/research_update_2026-11-12/requirements-offline.txt
.venv-offline/bin/python -B verify.py
```

Pinned requirements are reused from the original packages. No GPU, API key, model weights or root `requirements.txt` installation is needed. The wrapper resolves its repository root, stops on the first failed verifier, and prints the error instead of skipping missing dependencies or files.

## What is checked

| Verifier | Scope |
| --- | --- |
| [November 7 verifier](project/closeout_2026-11-07/verify_all_results.py) | Earlier collection, aligned labels, controls, evidence diagnostics and closing negative results |
| [Jev verifier](project/research_update_2026-11-12/verify_saved_results.py) | 31/480-file frozen manifests, shared archives, development/mainline statistics and post-hoc baseline analysis |
| [Timing verifier](project/authorization_timing_jev_2026-11-12/verify_completed_recovery.py) | 224 continuation inputs, 226 saved result/accounting files, first failure, authorized recovery and pair statistics |
| [Report verifier](project/final_report_2026-11-13/verify_integration.py) | Six report tables, 17 portable slides, DOCX contents, source numbers and local report links |

`verify.py` only dispatches those four fixed scripts with the current Python interpreter. Individual commands remain available for diagnosis. It never discovers or executes experiment launchers or AGV scripts.

The [November 12 guide](project/research_update_2026-11-12/README.md) describes archive omissions. The shared mainline export omits repeated full simulator-state dumps; hashes remain, but CPU reproduction is not a rerun or re-audit of every omitted state. [Older reproduction limits](project/closeout_2026-11-07/DATA_AND_CODE.md) still apply. Frozen data, schemas, budgets, labels and denominators are never rewritten to make a check pass.

## Rebuild the report only

The Markdown report is the content source. `project/final_report_2026-11-13/build_report_docx.py` uses `python-docx` to rebuild Word; PDF export needs a document renderer. These optional authoring dependencies are not required for offline result checks. After an edit, rebuild Word/PDF, inspect every rendered page and run the integration verifier before publishing. No model experiment is part of a document rebuild.
