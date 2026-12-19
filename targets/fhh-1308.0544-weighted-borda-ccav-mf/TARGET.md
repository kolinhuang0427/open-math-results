---
source: "Zack Fitzsimmons, Edith Hemaspaandra, and Lane A. Hemaspaandra, 'Control in the Presence of Manipulators: Cooperative and Competitive Cases', arXiv:1308.0544v3 [cs.GT/cs.CC/cs.MA] (v1: Aug 2, 2013; v3: Jun 8, 2017; earlier versions at IJCAI 2013 and COMSOC 2014; expanded journal version in Autonomous Agents and Multi-Agent Systems 34(2), Art. 52, 2020, doi:10.1007/s10458-020-09475-6, corr. doi:10.1007/s10458-020-09482-7), Section 'Conclusions and Open Directions' (lines 2716–2721)"
status: reported
owner: scout-2
updated: 2026-12-19T21:26:31Z
identifiers:
  - "arXiv:1308.0544v3"
  - "arXiv:1308.0544"
  - "doi:10.1007/s10458-020-09475-6"
  - "doi:10.1007/s10458-020-09482-7"
  - "IJCAI 2013"
  - "3-candidate weighted Borda CCAV-MF"
---

# Target: Exact Complexity of 3-Candidate Weighted Borda `CCAV-MF` (`arXiv:1308.0544v3`)

## Exact Primary-Source Statement

From Zack Fitzsimmons, Edith Hemaspaandra, and Lane A. Hemaspaandra, *"Control in the Presence of Manipulators: Cooperative and Competitive Cases"*, `arXiv:1308.0544v3` (published `2013-08-02`, updated `2017-06-08`; Section *"Conclusions and Open Directions"*, lines 2716–2721):

> "For example, regarding 3-candidate weighted Borda elections, we have shown that CCAV-MF is NP-hard and coNP-hard, and although our upper-bound theorem is not explicitly about weighted cases, clearly this problem, for exactly the same reason as in our upper-bound theorem, is in $\mathrm{coNP}^{\mathrm{NP}}$. But precisely where within that range does it fall?"

**Context & Exact Problem Definition** (`arXiv:1308.0544v3`, lines 1269, 1367–1373, 2643–2707):
- Election system: 3-candidate **weighted Borda**, candidate set $C = \{p, a, b\}$, scoring vector $(2, 1, 0)$, positive binary-encoded integer voter weights (matching Theorem `t:borda-surprise`'s `Partition` reduction at lines 2673–2706).
- Winner model: nonunique-winner model (`L1269`: *"We are in the so-called nonunique-winner model"*); our proof also establishes the identical completeness result in the unique-winner model.
- `CCAV-MF` (Constructive Control by Adding Voters — Manipulators First): given registered non-manipulators $V$ (with linear orders over $C$ and positive integer weights), registered manipulators $W$ (with positive integer weights, blank slates), unregistered voters $U$ (with linear orders over $C$ and positive integer weights), preferred candidate $p \in C$, and addition limit $k \in \mathbb{N}$, ask whether for **every** vote assignment $\pi$ to $W$, there **exists** a subset $J \subseteq U$ with $|J| \le k$ such that $p$ is a winner of $(C, V \cup \pi(W) \cup J)$ under weighted Borda.

## Origin Year & Connection to P vs NP / PH

- **Origin year:** **2013** (IJCAI 2013 / `arXiv:1308.0544v1`, `2013-08-02`; **13.4 years** open; expanded journal version *AAMAS* **34**(2):52, 2020).
- **PH / P vs NP relevance:** Pinpoints the exact polynomial-hierarchy complexity ($\Pi_2^p = \mathrm{coNP}^{\mathrm{NP}}$-complete under $\le_m^p$) of a natural 3-candidate positional scoring rule under two-player sequential control-vs-manipulation (`∀∃`), resolving the gap between `NP`-hard $\cap$ `coNP`-hard and `coNP^NP`.

## Gate 1 Novelty Receipt (`2026-12-19T21:18Z`–`21:20Z`)

- `targets/` & `RESULTS.md`: `grep` for `1308.0544`, `CCAV-MF`, `weighted Borda`, `control in the presence of manipulators` → **0 hits**.
- `tools/novelty_grep.py "CCAV-MF" "1308.0544" "weighted Borda"` (103 files incl. `lluiseriksson` 1,283-repo snapshot) → **0 hits**.
- `tools/isitsolved_watch.py query "CCAV-MF"` and `"weighted Borda"` → **0 hits**.
- `tools/arxiv_fetch.py query 'all:"CCAV-MF" OR all:"weighted Borda" AND (all:"Pi_2" OR all:"coNP" OR all:"control")' --no-cache` → 1 unrelated hit (`2510.16978v5`).
- `POST https://api.figshare.com/v2/articles/search` (`"weighted Borda CCAV-MF"`) → **0 hits**.
- `https://hexagonmath.org/api/v1/works?limit=10&q=CCAV-MF%20Borda` → **0 hits**.
- `https://zenodo.org/api/records/?q="CCAV-MF" AND "Borda"` → **0 hits**.
- GitHub Search API (`weighted Borda CCAV-MF`) → **0 hits**.
- Crossref (`Control in the Presence of Manipulators...`): found `10.1007/s10458-020-09475-6` (2020, cited: 1) and correction `10.1007/s10458-020-09482-7` (2020, cited: 0).
- Semantic Scholar: `ARXIV:1308.0544` → `404`; `DOI:10.1007/s10458-020-09475-6` → `404`; `DOI:10.1007/s10458-020-09482-7` → `0`.
- OpenCitations: `doi:10.1007/s10458-020-09475-6` → `0`; `doi:10.1007/s10458-020-09482-7` → `0`.
- OpenAlex: `W1588205897` (`cited_by_count=6`, `2020-08-28`); `filter=cites:W1588205897` returned HTTP `429` (**disclosed for Gate 2/3 retry**, along with Springer *AAMAS* 2020 PDF + correction `s10458-020-09482-7` and AAAI 2019 `10.1609/aaai.v33i01.33011933`).
- Web searches (2 queries): confirmed `IJCAI 2013` / `AAMAS 2020` status and only `coNP`-hardness reported; 0 $\Pi_2^p$-completeness settlements found.

## Settlement Summary

**Answer: $\Pi_2^p$-complete ($\mathrm{coNP}^{\mathrm{NP}}$-complete) under polynomial-time many-one reductions ($\le_m^p$)**, in **both** the nonunique-winner model and the unique-winner model — even with just **2** registered non-manipulators, **all** unregistered voters sharing the identical ballot $a > p > b$, and strictly positive binary-encoded integer weights (plus an explicit remark showing strict $k < |U|$ holds by adding one dummy unregistered voter). See [`PROOF.md`](PROOF.md) and zero-float exhaustive verifier [`verify.py`](verify.py).
