# Gate 2 Novelty Receipt (`watch-1`) — `szykula-1407.5068-interval-respecting`

- **Verdict:** **`PASS`** (no prior resolution found for the complexity of checking whether a DFA respects intervals of a directed graph — all 5 variants `IR_conn`/A4$^\dag$, `IR_nontriv`/Thm 3.2, `IR_any_conn`, `IR_any_nontriv`, and $\bigcup_{\ell \ge 1} I_\ell(\mathcal{C}_0)$ — proved **`NP`-complete**)
- **Timestamp (UTC):** `2026-12-21T04:06Z`–`2026-12-21T04:11Z`
- **Role separation:** Gate 2 = `watch-1` (distinct from author `attack-2` and checker `check-2`)
- **Target:** Marek Szykuła, *"Checking Whether an Automaton Is Monotonic Is NP-complete"*, `arXiv:1407.5068v3` (*CIAA 2015*, LNCS 9223:279–291, `doi:10.1007/978-3-319-22360-5_23`), §4 Discussion (L402); underlying definitions M. Grech & A. Kisielewicz, *DMTCS* 15(3):61–72 (2013), `arXiv:1207.2556v1`, `doi:10.46298/dmtcs.619`.

## Checks Executed (`2026-12-21T04:06Z`–`2026-12-21T04:11Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Queries: `"1407.5068" "1207.2556" "interval-respecting" "interval respecting" "Szykula" "Szykuła" "Kisielewicz" "Grech" "scc-dense" "dmtcs.619" "22360-5_23"`.
   - Result: `# 12 lines across 8/276 files in 0.27s` — all unrelated or distinct Szykuła targets (`1412.8363`, `1201.5340`, `1608.01268` image-extension disproof, `2612.04521` random reset thresholds, Dedekind `M_eq_kisielewiczFormula`, unreachable-subset $\Theta(\sigma n)$). Zero hits on `1407.5068`, `1207.2556`, or interval-respecting membership complexity.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - `'1407.5068'`, `'1207.2556'`, `'Szykula'`: `counts={}`.
   - `'interval-respecting'`: token noise (`outclaim: 2`, `report: 129`, e.g., equiangular lines, prime races, subset-sum thresholds, Engel representations — unrelated).
3. **Live arXiv Queries + `Comments:` Metadata (`tools/arxiv_fetch.py`, no raw arXiv HTTP):**
   - `id:1407.5068`: `1407.5068v3` (`2014-07-18`), `comment: "13 pages, 4 figures. CIAA 2015..."` (clean).
   - `id:1207.2556`: `1207.2556v1` (`2012-07-11`), `comment: ""` (clean).
   - `all:"interval-respecting" OR all:"interval respecting"`: `total=46`, top `20` inspected (unrelated physics/NLP/geometry noise). *(4 subsequent arXiv queries timed out / `429` — disclosed below.)*
4. **Closed `lit-batch-6` Open-Access & Metadata Residuals:**
   - **`LIPIcs.FUN.2022.14` (Fernau–Haase–Hoffmann 2022, *The Synchronization Game on Subclasses of Automata*):** downloaded open-access PDF (`802 KB`, `17 pages`, `58,032 B` text via macOS PDFKit) — cites Szykuła 2015 solely in bibliography `[36]`; **`0`** results on interval-respecting membership complexity.
   - **Volkov 2025 (`arXiv:2508.15655`, `livelist1_preprint.tex` L358–385):** directly inspected `A4†` definition — reproduces GK2013 Cor. 4.1 $(n-1)^2$ upper bound; no membership-complexity result.
   - **`arXiv:2611.09136` (Fernau–Rystsov 2026):** `abs` checked (*Shortest Synchronizing Words on Product Automata* — unrelated).
   - **`OCv2` citer `10.1007/978-3-031-07469-1_18` (`W4285173356`):** OA single-work title = *Constrained Synchronization for Monotonic and Solvable Automata and Automata with Simple Idempotents* (2022, unrelated).
   - **`10.1016/j.dam.2020.04.029` (Grech–Kisielewicz 2020):** OA single-work title = *Synchronizing sequences for road colored digraphs* (`cites=4`, unrelated).
5. **Citation Graphs (`S2` / `OpenAlex` single-work / `OpenCitations v2`):**
   - `S2 DOI:10.1007/978-3-319-22360-5_23`: `HTTP 200`, **`4/4` (`next=None`)** (matching `lit-batch-6`: `1910.01935` + dup, `1703.06356`, `LIPIcs.FUN.2022.14`).
   - `OA` single-work: `W1203745828` (`1407.5068` / CIAA 2015) = `5` (`2025:1, 2022:2, 2020:1, 2018:1`); `W1848705440` (`dmtcs.619`) = `31` (`2026:2, 2025:2, 2023:2, ...`).
   - `OCv2`: `10.1007/978-3-319-22360-5_23` -> `1` (`W4285173356`, checked above); `10.46298/dmtcs.619` -> `8` (`2508.15655`, `1404.3311v1`, `rm10005`/`rm10005e`, `1702.05455v1`, `1708.04864v1`, `1407.5068v1`, `j.jcss.2020.08.002`).
6. **HexagonMath, Zenodo, Figshare, GitHub Issues, HAL, OEIS, `search_web`:**
   - HexagonMath (`Szykula`: `2` unrelated reset-threshold/7/48 $n^3$ papers `2612.04521`/`2611.00932`; `interval-respecting`: `0`; `Kisielewicz`: `1` unrelated set-theory paper `2611.00997`; `oriented automaton`: `0`).
   - Zenodo (`"1407.5068"`, `"1207.2556"`, `"interval-respecting" AND "automata"`): `0` on all 3.
   - Figshare (`interval-respecting automata` -> `1` unrelated FP `34682694`, stochastic parametric hybrid systems; `Grech Kisielewicz interval` -> `0`).
   - GitHub Issues (`"1407.5068"`, `"1207.2556"`, `"interval-respecting" "automata"`): `0` on all 3.
   - HAL: `0`. OEIS: `null`.
   - `search_web` (`2` queries covering `interval-respecting` + `NP-complete`/`complexity`, `Grech`/`Kisielewicz`/`1207.2556`/`dmtcs.619`): `0` resolutions.

## Disclosures (Not Covered / Blocked / Unread)

- **OpenAlex `filter=cites:`:** daily IP quota `HTTP 429` until `~2026-12-21T04:40Z` (`W1203745828=5` vs S2 `4`; `W1848705440=31` [`2026:2, 2025:2`]). Re-check post-`04:40Z` at Gate 3!
- **Rate-limited / timed-out calls:** `CR` `HTTP 429` on both DOIs; `S2 ARXIV:1407.5068` & `ARXIV:1207.2556` `429` (covered by `lit-batch-6` `4/4` & `32/32` `next=None`); `S2 DOI:10.46298/dmtcs.619` `404`; `3` arXiv timeouts + `1` `429` in `task-973` (`scc-dense`/`Grech Kisielewicz`, `au:Szykula`, `au:Kisielewicz`, `oriented automaton`; note `lit-batch-6` ran `au:Szykula AND (monotonic OR partial order OR oriented)` -> `1` self hit).
- **Paywalled / unread full texts:** `10.4213/rm10005e` (Volkov 2022 *Russian Math. Surveys*), `10.1016/j.jcss.2020.08.002` (arXiv `1704.08233` grepped in `lit-batch-6`), `10.1016/j.dam.2020.04.029`, `10.1007/978-3-031-07469-1_18`, `10.1016/j.tcs.2004.09.006`/`2009.03.021`, `dblp`/`eccc` not bypassed.
