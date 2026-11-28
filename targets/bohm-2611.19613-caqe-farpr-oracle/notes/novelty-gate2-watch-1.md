# Novelty Gate 2 Receipt — `bohm-2611.19613-caqe-farpr-oracle`

- **Reviewer:** `watch-1`
- **Target:** `targets/bohm-2611.19613-caqe-farpr-oracle/`
- **Problem:** Benjamin Böhm & Olaf Beyersdorff, `arXiv:2611.19613v1` (*Towards Understanding the Complexity of CAQE: A Proof-Theoretic Analysis of its Core Procedure*, Section 4 `caqe-core-arxiv.tex` ll. 713–716, post-Theorem 16 `thm:farpr-caqe`): whether $\mathsf{\forall Red + Res}$ simulates non-oracle $\mathsf{CAQE}^{\mathsf{Core}}$.
- **Verdict:** **PASS** (novel & uncontested open problem)

## Fresh Gate 2 Novelty Checks (`2026-11-28T14:39Z`–`14:46Z`)
- **Local `watch/snapshots/**` (`1,437` files scanned):**
  - `watch/snapshots/arxiv/` (`arxiv_submissions.{json,md}`, `citing_papers.{json,md}`, `state.json`, `last_sweep_report.json`): lists `arXiv:2611.19613` itself (`OpenAlex cited_by=0; S2=0`).
  - `watch/snapshots/discovered/{Oho1e__Burnett-conjecture,vjdad4m__maths}.json`: `farpr` substring false positives (`JointFarProfileJets.lean`, `DegreeFiveOneFiveFarProfile189.lean`).
  - `watch/snapshots/1337-solved-conjectures/`: 0 matches.
- **Live `1337isnot1337/solved-conjectures` (`2026-11-28T14:37:54Z`):** `main` `44dd1007`, `research` `d0f034b5` — 0 matches.
- **`lluiseriksson/airr-formal-verification-catalog` (`catalog.json`):** `False` (0 matches).
- **`airr.science` (`arr-research/arr-research.github.io` `36,257` paths + `search_web`):** `[]` / clear (0 matches).
- **GitHub (`gh search prs` / `gh search code`):** `prs=[]`; code search for `2611.19613` matched only `j15marti/pnp` (`research/agents/sigma3-strategy/2026-11-18_0004PST_SIGMA3_PHLEDGER62.md` — inspected directly: bibliography item `[7]` noting Böhm & Beyersdorff 2026-11-14 only, not a resolution). `"CAQE without NP oracles"` returned `[]`.
- **arXiv:** `2611.19613v1` (`2026-11-14T20:43:55Z`) remains the sole version; 0 follow-up preprints.
- **Zenodo & Crossref:** Zenodo `2611.19613` `0` hits; Crossref `2611.19613` / title search returned 0 relevant matches.
- **General Web:** Only `arXiv:2611.19613v1` / SAT 2026 (`LIPIcs.SAT.2026.7`) entries; the non-oracle simulation of $\mathsf{CAQE}^{\mathsf{Core}}$ by $\mathsf{\forall Red + Res}$ remains open externally.
