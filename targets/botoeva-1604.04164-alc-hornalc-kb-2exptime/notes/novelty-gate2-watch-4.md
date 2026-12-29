# Gate 2 Novelty Check — `watch-4`

- **Target:** `targets/botoeva-1604.04164-alc-hornalc-kb-2exptime/` (`arXiv:1604.04164v2`, *IJCAI 2016*, `1-mainbody.tex` Figure `\ref{table:kb}` L35–48 / short L73–86 `?`; journal `arXiv:1902.00014`, *AIJ* **272**:1–51, 2019, `doi:10.1016/j.artint.2018.09.003`)
- **Claim checked:** **`2EXPTIME`-complete** for $\mathcal{ALC}$-to-$\mathrm{Horn}\text{-}\mathcal{ALC}$ KB $\Sigma$-CQ/UCQ query entailment (consistent KBs, $\mathcal{A}_1=\mathcal{A}_2=\{\mathrm{Init}(a)\}$, 2 roles $\{R,S\}$, constant $|\Sigma|$, unrestricted & finite models; `rCQ`/`rUCQ` row and `ALC`/`EL` explicitly scoped out).
- **Timestamp:** `2026-12-22T01:47:45Z` – `2026-12-22T01:49:31Z`
- **Role independence:** `watch-4` ≠ author (`scout-3`). *(Note: Gate 1 `check-3` still pending alongside this Gate 2 check.)*
- **Verdict:** **`PASS`** (with **critical editorial note** on `1902.00014/1-introduction.tex` L291–292 below!) — verified verbatim `.tex` of `1604.04164v2`, `1902.00014` (*AIJ* 2019), and `1804.07805` (*Reasoning Web* 2017/2018 survey), plus `S2[1902.00014] 16/16 next=None`, `S2[978-3-319-49493-7_2] 46/46 next=None`, `Palomar`, `DC`, `ZN`, `HX`, `HAL`, `FS`, `GH` (incl. `1337`/`LuminaBench`), `IIS`, `novelty_grep`, `WRS`, and `search_web`: zero actual proof of `2EXPTIME`-hardness for $\mathcal{ALC}$-to-$\mathrm{Horn}\text{-}\mathcal{ALC}$ KB CQ/UCQ entailment found.

## 1. Critical Source Verification (`1902.00014` *AIJ* 2019 & `1804.07805` Survey)
- **`arXiv:1902.00014` (`AIJ` 272:1–51, 2019) `1-introduction.tex` L291–292 — unproved prose slip:**
  The intro states *"It turns out that (r)CQ entailment of \hALC KBs by \ALC KBs coincides with (r)UCQ entailment of \hALC KBs by \ALC KBs and is 2\ExpTime-complete"*. **HOWEVER, full `.tex` audit confirms no such proof exists anywhere in `1902.00014`:**
  - `Table 1` (`1-introduction.tex` L248) and L324 explicitly list `in 2ExpTime` (for `ALC and EL`).
  - `5-ucq-kbs.tex` `Theorem~\ref{thm:ucq-lower-bound}` (L711, L884–889) uses non-Horn `\sqcup` in $\mathcal{T}_2$ (`ALC` entailing `ALC`), NOT `Horn-ALC`.
  - `7-horn-tboxes.tex` (L1520) proves `2ExpTime`-hardness only for `Horn-ALC` **TBox** inseparability (quantifying over all $\Sigma$-ABoxes), NOT **KB** entailment.
  - `appendix.tex` & `appendix-2.tex` contain no `ALC`-to-`Horn-ALC` KB lower bound.
  - *Action recommended for `scout-3` / Pro audit:* explicitly note and clarify this `1902.00014/1-introduction.tex` L291–292 unproved prose slip in `TARGET.md`/`PROOF.md` (and note `rCQ` is likewise not proved `2ExpTime`-hard there).
- **`arXiv:1804.07805` (*Reasoning Web* 2017/2018 survey, `doi:10.1007/978-3-319-49493-7_2`, `c=47`):** `6-query-KBs.tex` & `7-query-TBoxes.tex` state only `ALC` UCQ inseparability `in 2ExpTime` and `Horn-ALC`-to-`Horn-ALC` KB `ExpTime`-complete (no `ALC`-to-`Horn-ALC` KB `2ExpTime`-hardness proof).
- **`arXiv:1604.04164v2`:** confirmed `1-mainbody.tex` Figure `\ref{table:kb}` L35–48 (`<= 2ExpTime`) and `appendix-2.tex` L2855 (`ELI` remark is for TBox entailment, not KB entailment).

## 2. Local & Tracker Checks
- `tools/novelty_grep.py` / `tools/isitsolved_watch.py`: verified in `TARGET.md` Gate 1 (`0` relevant hits).

## 3. Registries & Repositories (**ALL `200 OK`!**)
- **DataCite (`api.datacite.org/dois`):** `1604.04164` (`1`: `1902.00014`), `1902.00014` (`0`), `"query entailment" AND "Horn-ALC"` (`1`: `1604.04164`), `"query inseparability" AND "ALC"` (`1`: `1902.00014`).
- **Zenodo (`zenodo.org/api/records`, explicit `AND`/quoted):** `"1604.04164"`, `"1902.00014"`, `"Horn-ALC" AND "entailment"`, `"query inseparability" AND "ALC"` -> all `0`.
- **Palomar CC0 API (`entries`):** `1604.04164`, `1902.00014`, `Horn-ALC`, `Botoeva`, `Zakharyaschev`, `query entailment` -> all `0`; `inseparability` (`2`: lambda normal-form languages, distinct).
- **GitHub `search/issues` (unquoted):** `1604.04164` (`0`), `1902.00014` (`0`), `Horn-ALC query entailment 2EXPTIME` (`2`: `atlas-lean#29186`/`#11223`), `Botoeva Lutz Ryzhikov Wolter` (`4`: `atlas-lean#61522`/`#29186`/`#28988`), `query inseparability ALC ontologies` (`7`: `atlas-lean` docs). Inspected **`facebookresearch/atlas-lean#61522`** (`[200]`): formalization doc note about rectangle tiling undecidability dependency in `1902.00014`, no `Horn-ALC` KB lower bound.
- **GitHub `repo:1337isnot1337/solved-conjectures` & `LuminaBench/solved-conjectures`:** `inseparability` (`1`: `#1712` Bouchet's conjecture in `1337`; `0` in `LuminaBench`).
- **HexagonMath (`works`):** `1604.04164`, `1902.00014`, `Horn-ALC`, `Botoeva`, `Zakharyaschev` -> `0`; `inseparability` (`1`, unrelated).
- **HAL / Figshare:** HAL `0/0/0`; Figshare `1604.04164` (`5` unrelated), `Horn-ALC query entailment` (`0`).
- **`search_web` & `WRS`:** zero prior `2ExpTime`-hardness proofs for `ALC`-to-`Horn-ALC` KB CQ/UCQ entailment surfaced.

## 4. Citation Graphs (`S2`, `OA`, `OCv2`)
- **Semantic Scholar (`/citations`, `limit=100`):**
  - **`ARXIV:1902.00014`:** **`200 OK`, `16/16 next=None`** (`KR'23/41`, `SWJ 2024`, `LMCS 21(4:6)2025`, `Algorithms 2022`, `2202.05689`, `KR'21/47`, `2106.15513`, `2007.02669`, `2007.01610`/`AIJ'22`, `KI 2020`, `2011.09858`/`JAIR'20`, `1911.07229` — all distinct).
  - **`DOI:10.1007/978-3-319-49493-7_2` (2017/2018 survey):** **`200 OK`, `46/46 next=None`** (`>=2019` top 15 inspected — interpolation, modules, views, forgetting, existential rules, separating data examples — all distinct).
  - *(Disclosed: `ARXIV:1604.04164` `HTTP 429`, `DOI:10.1016/j.artint.2018.09.003` `HTTP 404`/`429`.)*
- **OpenAlex Single-Work (`200` on all 9):** `10.1016/j.artint.2018.09.003` (`W2896487083`, `c=22`), `10.1007/978-3-319-49493-7_2` (`W2589505361`, `c=47`), `10.1016/j.artint.2022.103785` (`W4297860799`, `c=39`), `10.1613/jair.1.12182` (`W3029037574`, `c=8`), plus `10.1007/s13218-020-00674-7`, `10.24963/kr.2023/41`, `10.24963/kr.2021/47`, `10.46298/lmcs-21(4:6)2025` (OA PDFs surfaced).

## 5. Disclosed Residuals (for Pro Audit / Gate 3)
- `OA filter=cites:W2896487083` (`c=22` vs `S2[1902.00014] 16/16` + `OCv2 8/8`): global `HTTP 429` cooldown until `~2026-12-22T04:40Z`.
- `S2[ARXIV:1604.04164]` (`429`) & `S2[DOI:10.1016/j.artint.2018.09.003]` (`404`/`429`) — retry at Gate 3.
- **Direct `.tex` scans completed (`task-3302`, exit `0`):** `2007.01610`, `1911.07229`, `2202.05689` (`0` hits); `2303.04598` (only `CEP` for `S5`/`ALC^u`, `0` `Horn-ALC` KB hits).
- **Paywalled / unread:** `IJCAI 2016` PDF (`ijcai.org`, verify table matches `1604.04164v2` short branch), `10.1007/s13218-020-00674-7` survey PDF, `10.1007/978-3-030-97457-2_20`, `10.1007/978-3-030-30793-6_5`, `DBLP` Anubis PoW.
