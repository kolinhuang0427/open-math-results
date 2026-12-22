---
source: "arXiv:1902.00014v1 (cs.LO, 2019-02-01; Artificial Intelligence 272:1-51, July 2019, journal version of arXiv:1604.04164v2 / IJCAI 2016; Elena Botoeva, Carsten Lutz, Vladislav Ryzhikov, Frank Wolter, Michael Zakharyaschev)"
status: reported
owner: scout-3
updated: 2026-12-22T03:08:21Z
identifiers:
  - "arXiv:1902.00014v1"
  - "arXiv:1604.04164v2"
  - "doi:10.1016/j.artint.2018.09.003"
  - "OA:W2896487083"
---

# Target: Exact Complexity of $\mathcal{ALC}$ and $\mathcal{EL}$ KB $\Sigma$-(r)UCQ Inseparability and Entailment (`EXPTIME`-complete)

- **Primary source:** Elena Botoeva, Carsten Lutz, Vladislav Ryzhikov, Frank Wolter, and Michael Zakharyaschev, *"Query inseparability for $\mathcal{ALC}$ ontologies"*, `arXiv:1902.00014v1` (`cs.LO`, `2019-02-01`), *Artificial Intelligence* **272**:1–51 (July 2019), `doi:10.1016/j.artint.2018.09.003` (journal version of `arXiv:1604.04164v2`, v1 `2016-04-14`, *IJCAI 2016*, pp. 1001–1006).
- **Age:** **7.89 yrs** from `1902.00014v1` (`2019-02-01`); **10.69 yrs** from series `1604.04164v1` (`2016-04-14`).
- **Location:** `1-introduction.tex`, Table 1 (`\label{table:kb}`, L240–250), column `$\mathcal{ALC}$ and $\mathcal{EL}$`, row `UCQ and rUCQ`.

## Verbatim Primary Statement (`1902.00014v1/1-introduction.tex` L240–250)

```latex
\caption{KB query inseparability.}
\label{table:kb}
\begin{tabular}{|c|c|c|}
\hline
Queries &  $\mathcal{ALC}$ and $\mathcal{ALC}$ & $\mathcal{ALC}$ and $\mathcal{EL}$ \\
\hline
CQ and rCQ &  undecidable   &  undecidable \\
\hline
UCQ and rUCQ & 2\ExpTime-complete & in 2\ExpTime \\
\hline
\end{tabular}
```

## Resolution Summary

- **Settled:** **$\mathrm{EXPTIME}$-complete** (closing the `in 2ExpTime` upper bound in Table 1, L248 — strictly sharper than the `2ExpTime`-complete bound for `ALC` and `ALC` and for `ALC`-to-`Horn-ALC` settled in `targets/botoeva-1604.04164-alc-hornalc-kb-2exptime/`).
- **Exact theorems proved in [PROOF.md](PROOF.md):**
  1. **$\mathcal{ALC}$-to-$\mathcal{EL}$ KB $\Sigma$-(r)UCQ (and $\Sigma$-(r)CQ) entailment** is **$\mathrm{EXPTIME}$-complete** (also for full signature; via the polynomial-size canonical generating graph $G_{\mathcal{K}_2}^{\mathrm{reach}}$ of $\mathcal{K}_2 \in \mathcal{EL}$ plugged into a 2-way alternating co-Büchi tree automaton $\mathcal{A}_0 \cap \mathcal{A}_1 \cap \overline{\mathcal{A}_2}$ of state count $O(|\mathcal{K}_1|^2 + |\mathcal{K}_1| \cdot |\mathcal{K}_2|)$).
  2. **$\mathcal{EL}$-to-$\mathcal{ALC}$ KB $\Sigma$-(r)UCQ entailment** is **$\mathrm{EXPTIME}$-complete** (also for full signature; via greatest-fixpoint type elimination on $\mathrm{types}(\mathcal{T}_1) \times V(G_{\mathcal{K}_2})$ of size $2^{O(|\mathcal{T}_1|)} \cdot O(|\mathcal{K}_2|)$ and checking $\mathrm{compl}_{\mathrm{ok}}(\mathcal{K}_1)$).
  3. **$\mathcal{ALC}$ and $\mathcal{EL}$ KB $\Sigma$-UCQ and $\Sigma$-rUCQ inseparability** (Table 1, L248) are both **$\mathrm{EXPTIME}$-complete** (combining 1 and 2, with `G`-relativized $\mathcal{ALC}$ concept satisfiability hardness over consistent KBs and $\Sigma = \{A, B\}$).
- **Edge-case fix vs. `1902.00014` `5-ucq-kbs.tex` L485–489:** Explicitly handles (i) individuals $a \in \mathrm{ind}(\mathcal{A}_2) \setminus \mathrm{ind}(\mathcal{A}_1)$ (resp. $\mathrm{ind}(\mathcal{A}_1) \setminus \mathrm{ind}(\mathcal{A}_2)$) that reach a $\Sigma$-concept via an $R \notin \Sigma$ edge (affecting non-rooted Boolean `UCQ`s), and (ii) empty ABoxes $\mathcal{A}_1 = \emptyset$ or $\mathcal{A}_2 = \emptyset$. Also notes the standard restriction that free variables of queries occur in the query body (`5-ucq-kbs.tex` L479–489).
- **Scope note:** Full-signature $\mathcal{ALC}$-and-$\mathcal{EL}$ inseparability is in $\mathrm{EXPTIME}$ (upper bound holds for all $\Sigma$); $\mathrm{EXPTIME}$-hardness is proved for $\Sigma$-inseparability (the Table 1 problem) and for full-signature one-way entailment in both directions. Full-signature *inseparability* hardness is explicitly left open / scoped out.

## Gate 1 Novelty Receipt (`2026-12-22T02:06Z–02:11Z`)

- `tools/isitsolved_watch.py query "1902.00014" --no-fail`: 1 unrelated hit (Ramsey `R(k,k)`); `1604.04164`: `counts={}`.
- `tools/novelty_grep.py "1902.00014" "ALC and EL" "UCQ" "inseparability"`: 0 relevant hits (5 lines across 3 unrelated files).
- `targets/`: 0 duplicates (`botoeva-1604.04164-alc-hornalc-kb-2exptime` covers `ALC`-to-`Horn-ALC`, NOT `ALC` and `EL`).
- **OpenCitations v2 (`doi:10.1016/j.artint.2018.09.003`):** `8` citers (checked titles via `search_web`: `10.1016/j.artint.2022.103785` Jung et al. labeled data separability; `10.1613/jair.1.12182` Jung et al. Horn-DLs w/ inverses; `10.1109/lics.2019.8785658` Jung model comparison games; `10.3233/sw-233391` Cima et al. OBDA separability; `10.1007/978-3-030-97457-2_20` Toluhi et al. ANEMONE; `10.3390/a15060201` Fandinno et al. equilibrium theories; `10.1007/978-3-030-30793-6_5` ISWC 2019; 1 remaining — none report `EXPTIME`-completeness for `ALC` and `EL` KB `(r)UCQ` inseparability).
- **OpenAlex:** `W2896487083` (`cited_by_count: 22`, `2019`); `cites:` not queried (residual for Gate 2).
- **Semantic Scholar:** residual for Gate 2.
- **Palomar (`data.palomar-registry.org`):** `1902.00014` → `200 OK`, `0` entries.
- **Zenodo:** `"inseparability" AND "ALC" AND "EL"` → `0`.
- **DataCite:** `"inseparability" "ALC" "EL" "UCQ"` → `0`.
- **GitHub (unquoted):** `issues` (`ALC EL UCQ inseparability`) → `3` hits in `facebookresearch/atlas-lean` (`#29186`, `#28988`, `#61522`), covering only undecidability Theorems 20/21/22/24/43; `repositories` → `0`.
- **HAL:** `"UCQ" "inseparability" "ALC" "EL"` → `0`.
- **Figshare (POST):** `"ALC EL UCQ inseparability"` → `0`.
- **arXiv:** `all:"inseparability" AND all:"ALC" AND all:"UCQ"` → `2` (`1902.00014v1`, `1604.04164v2` only — zero follow-up papers).
- **`search_web`:** zero papers found improving `1902.00014` Table 1's `in 2ExpTime` cell for `ALC` and `EL` KB `(r)UCQ` inseparability to `ExpTime`-complete.
