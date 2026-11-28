# Novelty Gate 3 Receipt — `wang-2611.23693-succinct-code-intersection`

- **Reviewer:** `watch-1`
- **Target:** `targets/wang-2611.23693-succinct-code-intersection/`
- **Problem:** Yiming Wang, `arXiv:2611.23693v1` [`quant-ph`, `cs.CC`] (*Separating QMA from the QCMA Hierarchy via a Switching Lemma for Polynomials*, submitted 18 Nov 2026), Section 3 (`Intro/discussions.tex` L11, **Open Problem 3**), Section 6 (`Proof/proof-main.tex`), and Appendix A: $\mathsf{QMA}$-completeness of succinct code-intersection (for binary $C_{N,\lambda}$ / $C_{\lambda,\lambda}$ and multiplicity code $C_\lambda = \mathsf{Mult}_{s,\mathbb{F}_q,k}$ with uniform deterministic `BHV26`-compatible dual decoder family $\{\mathsf{Dec}^*_{C_\lambda^\perp}\}_{\lambda \ge 60}$, plus Theorem 3 structural dichotomy).
- **Verdict:** **PASS** (Gate 3 final novelty & verification check; `written proof, internally audited`)

## Verification & File Check (`2026-11-28T15:44Z`)
- **Command:** `.venv/bin/python -u targets/wang-2611.23693-succinct-code-intersection/notes/check-check-2.py`
  - **Exit:** `0` (`PASS`)
  - **Output:**
    - `Suite 0 PASS: primary source, verbatim quote, and compiled labels verified.`
    - `Suite 1 PASS: C_{N,lambda}, Lemma 1 sectors, Lemma 2.2 U_blk, and Theorem 1 QMA/QMA1 + dummy padding verified.`
    - `Suite 2 PASS: Mult_{2,F_7,6}, Lemma 3.1, Dec*_{C^perp}, and Lemma 3.4(1) verified.`
    - `Suite 3 PASS: Cyclotomic Gauss sums, chirp, Dirichlet X-gadget, Lemma 3.4(3), and Lemma 3.6 verified.`
    - `Suite 4 PASS: Affine collapse (Thm 3a) and RS[5,2]_5 CZ-phase + multi-block obstructions (Thm 3b) verified.`
- **AST float / `float(...)` call check:** `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- **Files verified on disk (`ls -la`):**
  - `targets/wang-2611.23693-succinct-code-intersection/TARGET.md` (`3231` B)
  - `targets/wang-2611.23693-succinct-code-intersection/PROOF.md` (`80653` B)
  - `targets/wang-2611.23693-succinct-code-intersection/AUDIT.md` (`9014` B)
  - `targets/wang-2611.23693-succinct-code-intersection/verify.py` (`41712` B)
  - `targets/wang-2611.23693-succinct-code-intersection/notes/check-check-2.py` (`40138` B)
  - `targets/wang-2611.23693-succinct-code-intersection/notes/check-check-2.md` (`5630` B)
- **Audit status:** `audit-1` Pass-2 Blind Pro Audit **PASS** (`AUDIT.md`), Charter label: `written proof, internally audited`.

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-28T15:44Z`–`15:50Z`)
- **Local `watch/snapshots/**` (`1,452` files scanned):**
  - `watch/snapshots/arxiv/` (`arxiv_submissions.{json,md}`, `citing_papers.{json,md}`, `state.json`, `last_sweep_report.json`): lists `arXiv:2611.23693` itself (`OpenAlex cited_by=0; S2=0`).
  - `watch/snapshots/1337-solved-conjectures/` & `watch/snapshots/discovered/`: 0 matches.
- **Live `1337isnot1337/solved-conjectures` (`2026-11-28T15:37:03Z`):** `main` `44dd10073032d24897d2938328eb82e1a9a1a992`, `research` `794126893fa62df4bb72b2d1e631641745c0457e` — 0 matches.
- **`lluiseriksson/airr-formal-verification-catalog` (`catalog.json`):** `False` (0 matches).
- **`airr.science` (`arr-research/arr-research.github.io` `36,316` paths + `search_web`):** `[]` / clear (0 matches).
- **GitHub (`gh search prs` / `gh search code`):** `prs=[]`; `2611.23693` code search returned only arXiv feed/summary digests (`jam-sudo/TrendBio`, `drmithileshkumar/quantumresearchcenter`, `brookie32/quantum-wiki`, `bob138/novum-index`, `xiaoCornell/xiaoCornell.github.io`, `ybken/arxiv_fetcher`), `"succinct code intersection"` returned `[]`.
- **arXiv:** `2611.23693v1` (`2026-11-18T01:35:33Z`) remains the sole version; 0 follow-up preprints.
- **Zenodo, Crossref & General Web:** Zenodo `2611.23693` `0` hits; Crossref `2611.23693` / title queries returned 0 relevant matches; web search returned only `arXiv:2611.23693v1` / paper summaries.
