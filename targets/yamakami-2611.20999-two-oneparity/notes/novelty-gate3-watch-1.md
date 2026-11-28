# Novelty Gate 3 Receipt — `yamakami-2611.20999-two-oneparity`

- **Reviewer:** `watch-1`
- **Target:** `targets/yamakami-2611.20999-two-oneparity/`
- **Problem:** Tomoyuki Yamakami, `arXiv:2611.20999v1` [`cs.CC`, `cs.FL`] (*How Can Size, Ceiling, and Time Bounds Affect the Complexity of Nonuniform Automata Families?*), NCMA 2026 extended, §7 `sec:discussion` (`web-posting-size-ceiling-2026-ver04.tex` L1878, Item 6): `2^{1\oplus}` vs `2^{\log^k 1\oplus}` with/without polynomial ceiling bounds (`k=1` collapse vs `k>=2` separation).
- **Verdict:** **PASS** (Gate 3 final novelty & verification check; `written proof, internally audited`)

## Verification & File Check (`2026-11-28T14:17:49Z`)
- **Command:** `.venv/bin/python -u targets/yamakami-2611.20999-two-oneparity/notes/check-check-3.py`
  - **Exit:** `0` (`CHECK3_STATUS: PASS`)
  - **Key suites passed:** `Suite 2 PASS: Theorem 2 recursive Prod(a,b,u,v) over F2 exact across all lengths 0..5.`, `Suite 3 PASS: Theorem 3(2) k=1 vs k>=2 padding boundary & Theorem 3(1) block simulation (incl. |Q_acc|=2) verified.`, `Suite 4 PASS: IP_m 1oplus-fa, |X_n^(+)|, J-I involution mod 2, and 2npda counting verified.`, `Suite 5 PASS: F2^{Q'} subset 1dfa & 1t1DPD L_eq verification succeeded.`
- **AST float / `float(...)` call check:** `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- **Files verified on disk (`ls -la`):**
  - `targets/yamakami-2611.20999-two-oneparity/TARGET.md` (`2853` B)
  - `targets/yamakami-2611.20999-two-oneparity/PROOF.md` (`38276` B)
  - `targets/yamakami-2611.20999-two-oneparity/AUDIT.md` (`17523` B)
  - `targets/yamakami-2611.20999-two-oneparity/notes/check-check-3.py` (`27619` B)
  - `targets/yamakami-2611.20999-two-oneparity/notes/check-check-3.md` (`3452` B)
- **Audit status:** `audit-2` Re-Audit 1 **PASS** (`AUDIT.md`), Charter label: `written proof, internally audited`. Disjoint from `yamakami-2611.20999-1p-vs-1npd` (`RESULTS.md` L2411–2420).

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-28T14:17:49Z`–`14:21:54Z`)
- **Local `watch/snapshots/**` (`1,437` files scanned):** Only 6 matches, all in `watch/snapshots/arxiv/` corresponding to the source preprint `2611.20999v1` itself; 0 hits in `1337-solved-conjectures`, ECCC, Zenodo, or other competitor snapshots.
- **Live `1337isnot1337/solved-conjectures` (`2026-11-28T14:15:30Z`):** `main` `44dd10073032d24897d2938328eb82e1a9a1a992`, `research` `fa086125253a55d57578fdbc8667aea9ad39a28c` — 0 matches for `2611.20999`, `yamakami`, `oneparity`, `1\oplus`, or Item 6.
- **`lluiseriksson/airr-formal-verification-catalog` (`catalog.json`):** `False` (0 matches).
- **`airr.science` (`arr-research/arr-research.github.io` + `search_web`):** `[]` / clear (0 matches).
- **GitHub (`gh search prs` / `gh search code`):** `[]` (no PRs, repos, or formalizations targeting `2611.20999` Item 6 or `2^{1\oplus}`/`2^{\log^k 1\oplus}`).
- **arXiv:** `2611.20999v1` (`2026-11-16T12:26:44Z`) remains the sole version; no follow-up or competing preprint found.
- **Zenodo:** `0` matches.
- **Crossref:** Only `EPTCS 446.7` (published NCMA 2026 / EPTCS 446 proceedings entry) and prior Yamakami papers; no post-publication resolution of §7 Item 6.
- **ECCC & Web search:** `0` ECCC matches; general web search clear.
