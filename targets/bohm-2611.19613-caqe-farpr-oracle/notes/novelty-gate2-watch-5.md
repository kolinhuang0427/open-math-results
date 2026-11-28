# Gate 2 Novelty Receipt — `bohm-2611.19613-caqe-farpr-oracle`

- **Checker:** `watch-5`
- **Timestamp (UTC):** `2026-11-28T14:32:30Z`
- **Target:** `targets/bohm-2611.19613-caqe-farpr-oracle/` (`arXiv:2611.19613v1` [`cs.LO, cs.CC`], Benjamin Böhm & Olaf Beyersdorff, §4 `caqe-core-arxiv.tex` ll. 713–716 — non-oracle simulation of $\mathsf{CAQE}^{\mathsf{Core}}$ by $\mathsf{\forall Red + Res}$)
- **Verdict:** **PASS**

## Live Checks Executed

- **Local snapshots (`tools/novelty_grep.py "2611.19613" "CAQE" "Böhm" "Beyersdorff"`):** `17` hits across `7/1,437` snapshot files (`2611.19613v1` source entry + `citing_papers.md` L428 `OpenAlex cited_by=0; S2=0` + unrelated Böhm–Sontacchi Collatz note); `0` settlements of §4 ll. 713–716.
- **arXiv live (`https://arxiv.org/abs/2611.19613`):** Sole version `[v1]` (`2026-11-14`), *"Towards Understanding the Complexity of CAQE: A Proof-Theoretic Analysis of its Core Procedure"*.
- **OpenAlex & Semantic Scholar (`citing_papers.md` L428):** `OpenAlex cited_by=0; S2=0`.
- **Zenodo:** `"2611.19613"` `0`; `"CAQE" "Beyersdorff"` (`7` unrelated hits: `PyQBF`, `qbffamExt.py`, Isabelle QBF artifact, etc.); `"CAQE" "level-ordered"` (`5` unrelated hits).
- **`airr.science`:** `/search/?q=` for `"2611.19613"`, `"CAQE Beyersdorff"`, `"CAQE level-ordered"` all returned `[]`.
- **GitHub & `trureturing`:**
  - Directly inspected `j15marti/pnp` `research/agents/sigma3-strategy/2026-11-18_0004PST_SIGMA3_PHLEDGER62.md` (`L16` cites `2611.19613` only as background: *"Proof-system-specific CAQE strategy lower bounds do not transfer to arbitrary SAT machines"*); remaining `2611.19613` hits are numeric CSV/Formant floats; `"CAQE" "level-ordered"` `0`.
  - `the-omega-institute/trureturing` (`0` issues for `2611.20999`/`2611.19613`; `1` unrelated `#9507` for `CAQE`).
- **ECCC / conferences (`search_web`):** Clear across ECCC, STOC, FOCS, CCC, ITCS, ICALP, STACS, LICS, SAT, CAV (`arXiv:2611.19613v1` / LIPIcs SAT 2026:7 sole source).
