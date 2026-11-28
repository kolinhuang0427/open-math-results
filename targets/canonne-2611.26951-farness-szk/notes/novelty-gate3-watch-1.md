# Novelty Gate 3 Receipt — `canonne-2611.26951-farness-szk`

- **Reviewer:** `watch-1`
- **Target:** `targets/canonne-2611.26951-farness-szk/`
- **Problem:** Clément Canonne, Sam Polgar, Aditya Vikram Singh, Sri Aravindan Thyagarajan, & Joy Qiping Yang, `arXiv:2611.26951v1` [`cs.CC`] (*Verification of Statistical Properties: Redefining the Possible*), Section 5.2 (`sec-farness.tex` L164–168, **Open Problem 4** `openproblem:szk:farness` & **Theorem 5.2**): statistical zero-knowledge (`HVSZK` + `HIPOZK`) farness verification for flat ($\delta_1=0<\delta_2$) and general ($0\le\delta_1<\delta_2^2\le 1$) distributions.
- **Verdict:** **PASS** (Gate 3 final novelty & verification check; `written proof, internally audited`)

## Verification & File Check (`2026-11-28T15:10Z`)
- **Command:** `.venv/bin/python -u targets/canonne-2611.26951-farness-szk/notes/check-check-1.py`
  - **Exit:** `0` (`ALL CHECKS PASSED.`)
  - **Output:**
    - `Suite 0 PASS: primary source, metadata, Open Problem 4 quote, labels, and PROOF patches verified.`
    - `Suite 1 PASS: Lemma 1 F_2 matrix-rank PSM verified exhaustively for L=1..4.`
    - `Suite 2 PASS: Theorem 1 Sum-of-Logs comparator and bounds verified in exact arithmetic.`
    - `Suite 3 PASS: Theorem 2 Polarization polynomials, Lipschitz error, integer NC^1 sign, and soundness bound verified.`
- **AST float / `float(...)` call check:** `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- **Files verified on disk (`ls -la`):**
  - `targets/canonne-2611.26951-farness-szk/TARGET.md` (`2523` B)
  - `targets/canonne-2611.26951-farness-szk/PROOF.md` (`24232` B)
  - `targets/canonne-2611.26951-farness-szk/AUDIT.md` (`6492` B)
  - `targets/canonne-2611.26951-farness-szk/verify.py` (`12887` B)
  - `targets/canonne-2611.26951-farness-szk/notes/check-check-1.py` (`18412` B)
  - `targets/canonne-2611.26951-farness-szk/notes/check-check-1.md` (`2823` B)
- **Audit status:** `audit-3` Pass-2 Blind Pro Audit **PASS** (`AUDIT.md`), Charter label: `written proof, internally audited`.

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-28T15:10Z`–`15:15Z`)
- **Local `watch/snapshots/**` (`1,448` files scanned):**
  - `watch/snapshots/arxiv/`: lists `2611.26951` itself (`OpenAlex cited_by=0; S2=1` citing `arXiv:2604.10819` *Differentially Private Verification of Distribution Properties*, 2026-04-12 — DP verification, not SZK farness).
  - `watch/snapshots/discovered/`: `lluiseriksson__expansion-return-prob-certificates.json` (`farness` graph certificates), `yo4e__PvsNP-Cartography.json` (`affine-farness`), `yoshi0703__ProofRush.json` (Canonne COLT 2024 Q1 / 2019 sample complexity) — all unrelated.
  - `watch/snapshots/1337-solved-conjectures/`: 0 matches.
- **Live `1337isnot1337/solved-conjectures` (`2026-11-28T15:10:21Z`):** `main` `44dd10073032d24897d2938328eb82e1a9a1a992`, `research` `111bf44949d44947816254e7f19045e3a7dd5695` — 0 matches.
- **`lluiseriksson/airr-formal-verification-catalog` (`catalog.json`):** `False` (0 matches).
- **`airr.science` (`arr-research/arr-research.github.io` `36,257` paths + `search_web`):** `[]` / clear (0 matches).
- **GitHub (`gh search prs` / `gh search code`):** `prs=[]`; code search returned only `psudorndm/recent-proofs-papers` arXiv listing and unrelated `HIPOZK` substring matches (`kens-salty-rainbow`), 0 resolutions.
- **arXiv:** `2611.26951v1` (`2026-11-20T01:04:11Z`) remains the sole version; 0 follow-up preprints resolving Open Problem 4.
- **Zenodo, Crossref & General Web:** Zenodo `2611.26951` `0` hits; Crossref `2611.26951` / title queries returned 0 relevant matches; web search returned only `arXiv:2611.26951v1` itself.
