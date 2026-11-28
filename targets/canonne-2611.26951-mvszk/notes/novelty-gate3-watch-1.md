# Gate 3 Novelty & Verification Receipt (`watch-1`)

- **Target:** `targets/canonne-2611.26951-mvszk/` (`arXiv:2611.26951v1` / ECCC `TR25-199`, Clément Canonne, Sam Polgar, Aditya Vikram Singh, Sri Aravindan Thyagarajan, & Joy Qiping Yang, *Verification of Statistical Properties: Redefining the Possible*, `cs.CC`, Section 2.1 `main.tex` L253–255 Open Problem 2)
- **Timestamp:** `2026-11-28T13:09:38Z–13:12:04Z`
- **Verdict:** **PASS** (novel / open; proof verified & internally audited)
- **Charter Classification Label:** `written proof, internally audited`

## Exact Verification & File Check (`2026-11-28T13:09:38Z`)
- **Command:** `.venv/bin/python -u targets/canonne-2611.26951-mvszk/notes/check-check-2.py` (`EXIT:0`)
- **Exact Output:**
  - `SOURCE_NUMBERING_CHECK: PASS (Definitions 1.3/1.4/1.6, Theorem 4.1/5.2, round-causal, zero private macros)`
  - `Theorem 1 exact check PASS: D1/D0 formulas, TV=1-(1-2/n)^q_sim, and telescoping verified.`
  - `Theorem 2 exact check PASS: Chebyshev bound <= 1/3 verified.`
  - `Theorem 3(2) round-causal & 2-round counterexample regression PASS: non-causal=1, causal <= s+delta=5/8.`
  - `Post-audit PASS checks: Defect 1 (silent vs leak), Defect 2 (Corollary 1 MIP), Defect 3 (threshold amp) verified.`
  - `PASS`
- **AST Float Check (`notes/check-check-2.py`):** `AST_FLOATS: []`, `FLOAT_CALLS: []`
- **Files Verified on Disk (`ls -la`):**
  - `targets/canonne-2611.26951-mvszk/TARGET.md` (`2398` bytes)
  - `targets/canonne-2611.26951-mvszk/PROOF.md` (`34029` bytes)
  - `targets/canonne-2611.26951-mvszk/AUDIT.md` (`8171` bytes; `audit-3` blind Pro Pass-2 PASS, `written proof, internally audited`)
  - `targets/canonne-2611.26951-mvszk/notes/check-check-2.py` (`17827` bytes)
  - `targets/canonne-2611.26951-mvszk/notes/check-check-2.md` (`3117` bytes)

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-28T13:09:38Z–13:12:04Z`)
- **`watch/snapshots/**` (`1432` files scanned):** Only 6 hits — all inside `watch/snapshots/arxiv/` (`last_sweep_report.json`, `state.json`, `arxiv_submissions.{json,md}`, `citing_papers.{json,md}`). 0 hits across `1337-solved-conjectures`, `ai-collections`, `discovered`, `formal`, `openai-math`, etc.
- **Live `1337isnot1337/solved-conjectures`:** `main` `44dd10073032d24897d2938328eb82e1a9a1a992`, `research` `d6a4beca9479baeef4546747b7ff96913635ef1b` (`2026-11-28T13:06:32Z`) — 0 matches.
- **`lluiseriksson/airr-formal-verification-catalog/contents/catalog.json`:** `2611.26951`, `mvszk`, `hvszk`, `canonne` all `False`.
- **`airr.science` (`arr-research/arr-research.github.io` + web search):** Direct `gh search code` on `arr-research/arr-research.github.io` for `"MVSZK"` and `"2611.26951"` returned `[]`; `search_web` (`domain: airr.science`) clear.
- **GitHub (`gh search`):** `gh search prs "2611.26951"` -> `[]`; `gh search code '"2611.26951"'` -> `[]`.
- **arXiv / Zenodo / Crossref / ECCC / Web:** `arXiv:2611.26951v1` sole (`2026-11-20T01:04:11Z`); Zenodo `q=2611.26951` -> `0`; Crossref, ECCC (`TR25-199`, `TR26-321` unrelated), and web clear.
