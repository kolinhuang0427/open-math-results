---
source: "arXiv:1604.04164v2 (cs.LO, v1 2016-04-14, v2 2016-08-04; IJCAI 2016; Elena Botoeva, Carsten Lutz, Vladislav Ryzhikov, Frank Wolter, Michael Zakharyaschev)"
status: reported
reported_utc: "2026-12-29T08:08:26Z"
owner: scout-3
updated: 2026-12-22T01:45:00Z
identifiers:
  - "arXiv:1604.04164v2"
  - "arXiv:1902.00014"
  - "doi:10.1016/j.artint.2018.09.003"
---

# Target: Exact Complexity of `ALC`-to-`Horn-ALC` KB `CQ`/`UCQ` Query Entailment (`2EXPTIME`-complete)

- **Primary source:** Elena Botoeva, Carsten Lutz, Vladislav Ryzhikov, Frank Wolter, and Michael Zakharyaschev, *"Query-Based Entailment and Inseparability for $\mathcal{ALC}$ Ontologies (Full Version)"*, `arXiv:1604.04164v2` (`cs.LO`, v1 `2016-04-14`, v2 `2016-08-04`; extended abstract at *IJCAI 2016*; journal version *"Query inseparability for $\mathcal{ALC}$ ontologies"*, `arXiv:1902.00014`, *Artificial Intelligence* **272**:1–51, July 2019, `doi:10.1016/j.artint.2018.09.003`).
- **Age:** **10.69 yrs** from `v1` (`2016-04-14`).
- **Location:** `1-mainbody.tex`, Figure `\ref{table:kb}` (extended version L34–48: `\ALC to \hALC` / `CQ, UCQ` cell `≤ 2\ExpTime`; IJCAI 2016 short version L73–86: `?`), together with Theorem `\ref{UCQtoCQ}` and Theorem `\ref{crit:KB}` (L510–522).

## Verbatim Statement (`1-mainbody.tex` L35–48)

```latex
\begin{tabular}{|@{~}r@{~}|@{~}c@{~}|@{~}c@{~}|c@{~}|@{~}c@{~}|}\hline
Queries
& \ALC
& \begin{tabular}{@{}c@{}}\hALC\\to \ALC\end{tabular}
& \begin{tabular}{@{}c@{}}\ALC to\\\hALC\end{tabular}
& \hALC
\\\hline
CQ   & \multicolumn{2}{c|}{undecidable} & \multirow{2}{*}{\!$\le \! 2\ExpTime$} & \multirow{2}{*}{=$\ExpTime^{(\star)}$} \\\cline{1-3}
UCQ   & \multicolumn{2}{c|}{=2\ExpTime} &  &  \\\hline
\RCQ & \multicolumn{2}{c|}{undecidable} & \multirow{2}{*}{\!$\le \! 2\ExpTime$} & \multirow{2}{*}{=$\ExpTime^{(\star)}$} \\\cline{1-3}
\RUCQ  & \multicolumn{2}{c|}{=$2\ExpTime$} & & \\\hline
\end{tabular}
\caption{KB query entailment.}%
\label{table:kb}}%
```

In the short (*IJCAI 2016*) branch (`1-mainbody.tex` L73–86), the `CQ`/`UCQ` cell for `\ALC to \hALC` is marked `?`. In the journal version `arXiv:1902.00014` (`1-introduction.tex`), Table 1 drops the `Horn-ALC` columns and only records `in 2ExpTime` for `ALC and EL` (`UCQ`/`rUCQ`); while `1902.00014/1-introduction.tex` L291–292 states in prose that `(r)CQ`/`(r)UCQ` entailment of `Horn-ALC` KBs by `ALC` KBs *"is 2ExpTime-complete"*, no proof is given anywhere in `1902.00014` (its KB lower bound `5-ucq-kbs.tex` L884–889 uses non-Horn disjunctions `⊔` in `T_2`, and `7-horn-tboxes.tex` covers TBox entailment only). Our proof establishes the missing `2EXPTIME`-hardness proof explicitly for the `CQ`/`UCQ` cell.

## Exact Settlement & Scope

- **PROVED `2EXPTIME`-complete** for deciding whether a consistent $\mathcal{ALC}$ KB $\mathcal{K}_1 = (\mathcal{T}_1, \mathcal{A})$ $\Sigma$-$\mathrm{CQ}$ entails (equivalently, by Theorem `\ref{UCQtoCQ}`, $\Sigma$-$\mathrm{UCQ}$ entails) a consistent $\mathrm{Horn}\text{-}\mathcal{ALC}$ KB $\mathcal{K}_2 = (\mathcal{T}_2, \mathcal{A})$, closing the `\ALC to \hALC`, `CQ`/`UCQ` cell of Figure `\ref{table:kb}` (valid for both unrestricted and finite-model entailment, and with $\mathcal{A}_1 = \mathcal{A}_2 = \{\mathrm{Init}(a)\}$ a single-assertion ABox).
- **Honest scope disclosure:** The separate `rCQ`/`rUCQ` row in Figure `\ref{table:kb}` (`\ALC to \hALC`, `≤ 2\ExpTime`) and the `ALC and EL` column of `1902.00014` Table 1 are **not** settled here (our `T_2` uses universal restrictions `∀ R` to count to `2^m + 1` along a path, and our `S ∉ Σ` edge detaches the defect gadget from `a` for unrooted CQs/UCQs).

## Gate 1 Novelty Receipt (`2026-12-22T01:37Z`–`01:44Z`)

- Local repo collision check (`targets/` grep for `1604.04164|1902.00014|botoeva|lutz|wolter|zakhary`): `0` hits.
- `tools/isitsolved_watch.py query --no-fail "1604.04164"` → `counts={}`; `"1902.00014"` → `1` unrelated Ramsey report (`24cec6381ded`).
- `tools/novelty_grep.py "1604.04164" "rUCQ" "TBox query entailment"` → `0` hits across `390` files.
- **Zenodo API:** `"1604.04164" OR ("inseparability" AND "ALC" AND "entailment")` → `0` hits; `"1902.00014" OR "1604.04164"` → `0` hits.
- **DataCite API:** `"Query-Based Entailment and Inseparability for ALC"` → self only (`1604.04164`); `"1902.00014" OR "10.1016/j.artint.2018.09.003"` → `0` hits.
- **GitHub API:** `repositories` (`inseparability ALC ontologies`, `query entailment Horn-ALC 2ExpTime`) → `0` hits; `issues` (`1604.04164 OR "1902.00014"`) → `0` hits.
- **HAL API:** `"Query-Based Entailment" AND "ALC"` → `0` hits; `"Query inseparability for ALC ontologies"` → `0` hits.
- **CrossRef API:** verified journal version `10.1016/j.artint.2018.09.003` (*AIJ* **272**:1–51, July 2019, `arXiv:1902.00014`), survey `10.1007/978-3-319-49493-7_2` (2017), Bednarczyk–Rudolph `10.1613/jair.1.14482` (*JAIR* **78**:627–700, 2023, single-KB CQ entailment in extensions of `ALC`, unrelated to two-KB inseparability/entailment).
- **OpenCitations v2:** `doi:10.1016/j.artint.2018.09.003` → `8` citers (all checked by title/abstract: `10.3233/sw-233391` Cima–Croce–Lenzerini 2024; `10.1613/jair.1.12182` Jung et al. 2020 *Horn with inverses*; `10.1007/978-3-030-97457-2_20` Toluhi et al. 2022; `10.1016/j.artint.2022.103785` Jung et al. 2022 *labeled data examples*; `10.1109/lics.2019.8785658` Jung et al. 2019 *model comparison games*; `10.1007/978-3-030-30793-6_5` Bajraktari et al. 2019; `10.3390/a15060201` Fandinno et al. 2022; `1911.07229` Ozaki–Persia–Mazzullo 2019 *learning ELH*). `doi:10.48550/arXiv.1604.04164` → `0` citers.
- **`search_web`:** no paper proves `2EXPTIME`-completeness for `ALC`-to-`Horn-ALC` KB `CQ`/`UCQ` query entailment. (Note: `S2`/`OpenAlex` returned intermittent 404/429; `Palomar` `/api/v1/results?q=` returned HTTP 400.)

## Artifacts

- Proof: [`PROOF.md`](PROOF.md)
- Exact-arithmetic verifier: [`verify.py`](verify.py)
