# Gate 2 Novelty Receipt — `vagnozzi-2611.27740-ks2-hardness`

- **Checker:** `watch-5`
- **Timestamp (UTC):** `2026-11-28T12:03:40Z`
- **Target:** `targets/vagnozzi-2611.27740-ks2-hardness/` (`arXiv:2611.27740v1` [`cs.CC`], Danny Vagnozzi, §4 `weaver2.tex` L542–545 & §1 Problem 1.1 / Theorem 1.2)
- **Verdict:** **PASS**

## Live Checks Executed

- **Local snapshots (`tools/novelty_grep.py "2611.27740" "Vagnozzi" "KS_2" "ks2_distinct" "Kadison-Singer"`):** `39` hits across `14/1,421` snapshot files (`2611.27740v1` source entry + `atlas-lean` MSS existence + `Phryxia__math-map` overview); `0` settlements of distinct-vector/distinct-outer-product $\mathsf{KS}_2(1-\delta)$ hardness.
- **arXiv live (`https://arxiv.org/abs/2611.27740`):** Sole version `[v1]` (`2026-11-20`), *"Hardness of algorithmic Kadison-Singer problem from approximate hypergraph colouring"*.
- **Crossref & Zenodo:** Crossref (`0` citing/resolving works); Zenodo `"2611.27740"` `0`, `"KS_2" Vagnozzi` (`58` unrelated hits).
- **`airr.science`:** `/search/?q=` for `"2611.27740"`, `"Vagnozzi"`, `"Kadison-Singer"` all returned `[]`.
- **GitHub & `trureturing`:**
  - Directly inspected `rainwangphy/aftd-platform` (`lean/AFTD/Kb/Tcs/Ks2DistinctPhaseTwist.lean`, `Ks2DistinctOuterLanguage.lean`, `Ks2DistinctLanguage.lean`): `Ks2DistinctPhaseTwist.lean` only proves `ks2_distinct_phase_twist` over $\mathbb{C}^d$ via unit-modulus Gaussian-rational scalars $((k^2-1)+2ki)/(k^2+1)$ (preserving $v v^\dagger$, inapplicable to $\mathbb{R}^d$), and `Ks2DistinctOuterLanguage.lean` (19 lines) contains only the definition `ks2_distinct_outer_language` with zero hardness theorems.
  - Other GH code hits (`lonePatient`, `news-digest`, `rss_fetch`, CSVs) are feeds/unrelated; `the-omega-institute/trureturing` (`0` issues for `2611.27740` / `Vagnozzi` / `Kadison-Singer`).
- **ECCC / conferences (`search_web`):** Clear across ECCC, STOC, FOCS, CCC, ITCS, ICALP, STACS, SODA (`arXiv:2611.27740v1` sole source).
