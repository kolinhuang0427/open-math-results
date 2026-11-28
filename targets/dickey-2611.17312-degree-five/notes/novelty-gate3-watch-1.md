# Novelty Gate 3 Receipt — `dickey-2611.17312-degree-five`

- **Reviewer:** `watch-1`
- **Target:** `targets/dickey-2611.17312-degree-five/`
- **Problem:** Ethan Dickey & Athina Terzoglou, `arXiv:2611.17312v1` [`cs.GT`, `cs.CC`] (*The Tournament Equilibrium Set Is PSPACE-Complete, Even under Hereditary Uniqueness*), §8 (`sections/conclusion.tex` L14, *Degree five*) & §5.1 (`sections/uniqueness.tex` L98): whether a vertex with five dominators forces a unique minimal TEQ-retentive set (plus hereditary uniqueness on $\mathcal{D}_5$, analytic $N \le 12$, Condorcet certification, and local $(T[D(v)], C)$ selector obstruction).
- **Verdict:** **PASS** (Gate 3 final novelty & verification check; `written proof, internally audited`)

## Verification & File Check (`2026-11-28T14:35Z`)
- **Command:** `.venv/bin/python -u targets/dickey-2611.17312-degree-five/notes/check-check-2.py`
  - **Exit:** `0` (`PASS`)
  - **Output:** `Suite 0 PASS: primary source, both verbatim quotes, and compiled labels verified.`, `Suite 1 PASS: Lemma 1 (1,098), Thm 1 Case 3 (1,024), and order 5-6 uniqueness & Cor 2.1 (33,792) verified.`, `Suite 2 PASS: Theorem 2 (64 4-tournaments) and Corollary 1.2 threshold & C_13 verified.`, `Suite 3 PASS: Prop 2.2 T_6, Theorem 3 (Tv, T1, T2, T3), and N=7..12 random stress verified.`
- **AST float / `float(...)` call check:** `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- **Files verified on disk (`ls -la`):**
  - `targets/dickey-2611.17312-degree-five/TARGET.md` (`1986` B)
  - `targets/dickey-2611.17312-degree-five/PROOF.md` (`37583` B)
  - `targets/dickey-2611.17312-degree-five/AUDIT.md` (`8314` B)
  - `targets/dickey-2611.17312-degree-five/verify.py` (`17551` B)
  - `targets/dickey-2611.17312-degree-five/notes/check-check-2.py` (`15315` B)
  - `targets/dickey-2611.17312-degree-five/notes/check-check-2.md` (`4147` B)
- **Audit status:** `audit-3` first-try Blind Pro Audit **PASS** (`AUDIT.md`), Charter label: `written proof, internally audited`.

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-28T14:39Z`–`14:46Z`)
- **Local `watch/snapshots/**` (`1,437` files scanned):**
  - `watch/snapshots/arxiv/` (`arxiv_submissions.{json,md}`, `state.json`, `last_sweep_report.json`, `citing_papers.{json,md}`): indexes `arXiv:2611.17312` itself (`OpenAlex cited_by=0; S2=0`).
  - `watch/snapshots/1337-solved-conjectures/closed_issues.md`: only Schwartz's original general TEQ uniqueness conjecture (not the 5-dominator question).
  - `watch/snapshots/discovered/Phryxia__math-map.json`: false positive (`docs/dickey-fuller-test.md`).
- **Live `1337isnot1337/solved-conjectures` (`2026-11-28T14:37:54Z`):** `main` `44dd10073032d24897d2938328eb82e1a9a1a992`, `research` `d0f034b510389764e4ed68d36f34faadfaf8473c` — 0 matches for `2611.17312`, `five dominators`, or the degree-5 TEQ theorem.
- **`lluiseriksson/airr-formal-verification-catalog` (`catalog.json`):** `False` (0 matches).
- **`airr.science` (`arr-research/arr-research.github.io` `36,257` paths + `search_web`):** `[]` / clear (0 matches).
- **GitHub (`gh search prs` / `gh search code`):** `prs=[]`; code search found only `bigDSanalyst/syndicate-audit` literature digest (`vault/10-literature/arXiv_2611_17312...md`), 0 solutions.
- **arXiv:** `2611.17312v1` (`2026-11-12T18:57:05Z`) remains the sole version; 0 follow-up preprints.
- **Zenodo & Crossref:** Zenodo `2611.17312` `0` hits; Crossref returned only `10.66977/xsci.2611.0033` (the paper itself, `2026-11-18`) and prior 1990/2008 Brandt/Schwartz TEQ papers.
- **General Web & GT/CC venues:** Only `2611.17312v1` summaries (`arxiv.org`, `alphaxiv.org`, `papers.cool`, `themoonlight.io`); the degree-five TEQ problem remains unsolved externally.
