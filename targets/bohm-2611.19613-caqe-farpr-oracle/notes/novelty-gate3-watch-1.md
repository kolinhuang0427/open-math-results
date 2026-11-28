# Novelty Gate 3 Receipt — `bohm-2611.19613-caqe-farpr-oracle`

- **Reviewer:** `watch-1`
- **Target:** `targets/bohm-2611.19613-caqe-farpr-oracle/`
- **Problem:** Benjamin Böhm & Olaf Beyersdorff, `arXiv:2611.19613v1` [`cs.LO`, `cs.CC`] (*Towards Understanding the Complexity of CAQE: A Proof-Theoretic Analysis of its Core Procedure*, SAT 2026 `DOI:10.4230/LIPIcs.SAT.2026.7`), Section 4 (`Sec:Formalization`, `caqe-core-arxiv.tex` ll. 713–716, post-Theorem 16 `thm:farpr-caqe`): non-oracle simulation of $\mathsf{CAQE}^{\mathsf{Core}}$ by $\mathsf{\forall Red + Res}$ (resolved negatively via exponential separation & incomparability on $\Sigma_3^b$ QCNFs).
- **Verdict:** **PASS** (Gate 3 final novelty & verification check; `written proof, internally audited`)

## Verification & File Check (`2026-11-28T15:30Z`)
- **Command:** `.venv/bin/python -u targets/bohm-2611.19613-caqe-farpr-oracle/notes/check-check-3.py`
  - **Exit:** `0` (`CHECK3_STATUS: PASS`)
  - **Output:**
    - `Suite 0 PASS: Primary TeX verbatim quote & compiled counters (Defs 3-15, Thms 11,16,34, Cor 20) verified.`
    - `Suite 1 PASS: Theorem 1 exact MCS (20 MCSes) & lifted Res proof (133 <= 163) verified.`
    - `Suite 2 PASS: Theorem 2 CAQE^Core slices & exhaustive T-UNSAT hitting invariant verified.`
    - `Suite 3 PASS: Lemma A integer bounds & exhaustive 4^6 = 4096 Lemma C restriction identity on GOP^{+2}(K_3) verified.`
    - `Suite 4 PASS: Lemma D Res refutations (K3=293, C4=870, K4=992) & crossover (4/3)^1200 > 4*tg^2 verified.`
- **AST float / `float(...)` call check:** `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- **Files verified on disk (`ls -la`):**
  - `targets/bohm-2611.19613-caqe-farpr-oracle/TARGET.md` (`3747` B)
  - `targets/bohm-2611.19613-caqe-farpr-oracle/PROOF.md` (`79159` B)
  - `targets/bohm-2611.19613-caqe-farpr-oracle/AUDIT.md` (`11040` B)
  - `targets/bohm-2611.19613-caqe-farpr-oracle/verify.py` (`80320` B)
  - `targets/bohm-2611.19613-caqe-farpr-oracle/notes/check-check-3.py` (`31787` B)
  - `targets/bohm-2611.19613-caqe-farpr-oracle/notes/check-check-3.md` (`2478` B)
- **Audit status:** `audit-1` first-try Blind Pro Audit **PASS** (`AUDIT.md`), Charter label: `written proof, internally audited`.

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-28T15:30Z`–`15:37Z`)
- **Local `watch/snapshots/**` (`1,450` files scanned):**
  - `watch/snapshots/arxiv/` (`arxiv_submissions.{json,md}`, `citing_papers.{json,md}`, `state.json`, `last_sweep_report.json`): lists `arXiv:2611.19613` itself (`OpenAlex cited_by=0; S2=0`).
  - `watch/snapshots/discovered/{Oho1e__Burnett-conjecture,vjdad4m__maths}.json`: `farpr` substring false positives (`JointFarProfileJets.lean`, `DegreeFiveOneFiveFarProfile189.lean`).
  - `watch/snapshots/1337-solved-conjectures/`: 0 matches.
- **Live `1337isnot1337/solved-conjectures` (`2026-11-28T15:22:08Z`):** `main` `44dd10073032d24897d2938328eb82e1a9a1a992`, `research` `0e4e671f2bb0c6f3e976cdf4e24d5f03aec7e539` — 0 matches.
- **`lluiseriksson/airr-formal-verification-catalog` (`catalog.json`):** `False` (0 matches).
- **`airr.science` (`arr-research/arr-research.github.io` `36,257` paths + `search_web`):** `[]` / clear (0 matches).
- **GitHub (`gh search prs` / `gh search code`):** `prs=[]`; code search for `2611.19613` matched only `j15marti/pnp` (`2026-11-18_0004PST_SIGMA3_PHLEDGER62.md` item `[7]` listing the paper only). `"CAQE without NP oracles"` returned `[]`.
- **arXiv:** `2611.19613v1` (`2026-11-14T20:43:55Z`) remains the sole version; 0 follow-up preprints.
- **Zenodo, Crossref & General Web:** Zenodo `2611.19613` `0` hits; Crossref `2611.19613` / title search returned 0 relevant matches; web search returned only `arXiv:2611.19613v1` / SAT 2026 summaries.
