# Gate 2 Novelty Audit — `kante-1508.04718-pwtd-lrw` (`watch-4`)

- **Verdict:** **PASS** (no prior resolution of Question 1 found; honest residuals listed below for Gate 3)
- **Role / Independence:** `watch-4` (independent of author `scout-4` and Gate 1 checker `check-2`; **`watch-4` is excluded from Gate 3** on this target)
- **Checked (UTC):** `2026-12-22T22:50:26Z` – `2026-12-22T22:53:57Z`
- **Primary Source Verified:** `tools/.arxiv_cache/eprint/1508.04718.src` (`v2`, SHA-256 `72b5aa6ac171326a02caecce9fa005614e6ee32490cbbd5a032fb435cbaec7ef`), `journalobs-arxiv.tex` (3,125 lines):
  - `L948–951` (`\begin{proposition}\label{prop:lrwpw}`): $\frac{1}{2}\mathrm{pw}(T_D) \le \mathrm{lrw}(G) \le \mathrm{pw}(T_D)+1$.
  - `L1009–1010, L1042–1044`: standard conventions ($\mathrm{pw}(K_1)=0$, $\mathrm{pw}(P_{\ge 2})=1$; $\mathrm{lrw}(K_1)=0$, $\mathrm{lrw}(K_n)=\mathrm{lrw}(K_{1,n-1})=1$ for $n\ge 2$).
  - `L1065–1069` (`\begin{QUE}`): *"We could not confirm that the lower bound in Proposition~\ref{prop:lrwpw} is tight. We leave the following as an open question. **Question:** Let $D$ be the canonical split decomposition of a connected distance-hereditary graph $G$. Is it true that $\mathrm{pw}(T_D) \le \mathrm{lrw}(G)$?"*
  - Note: companion Part I (`arXiv:1403.1081v3`) contains a commented-out earlier draft of the same proposition (`L3672–3689`, noting only that $\mathrm{lrw}(K_n)=1 > 0 = \mathrm{pw}(T_D)$ rules out equality).

## Citation Graph Coverage

- **OpenAlex (single-work, `200`):** `W2229418891` (`doi:10.1016/j.ejc.2018.07.009` and `doi:10.48550/arXiv.1508.04718`) — `cited_by_count: 22` (`2026:6, 2025:3, 2024:4, 2023:3, 2022:1, 2021:1, 2020:1, 2016:3`). **`filter=cites:` not queried** (standing daily `429` until `~2026-12-23T04:40:00Z`).
- **Semantic Scholar (`DOI:10.1016/j.ejc.2018.07.009/citations`, `200`, COMPLETE `17/17`, `next=None`), OpenCitations v2 (`12/12`), DataCite (`2/2`):**

| # | Year | Paper / ID | Check performed | Result |
|---:|---:|---|---|---|
| 1 | 2026 | Choi–Oum, *Excluding a forest vertex-minor*, `arXiv:2612.13111` | `.src` `.tex`-scanned | `0` hits for Q1 / `pw(T_D)` |
| 2 | 2026 | Brignall–Opler–Vatter, *Linear clique-width and modular decomposition*, `arXiv:2602.22089` | `.src` `.tex`-scanned | `0` hits for Q1 / `pw(T_D)` |
| 3 | 2025 | Ahn–Hendrey–Kwon, *Unavoidable Pivot-Minors in Graphs of Large Rank-Depth*, `arXiv:2507.12697` | `.src` `.tex`-scanned (`L131`) | Cites `KK2015` only for tree vertex-minor conjecture |
| 4 | 2024/26 | Campbell–Guillon–Kanté, *CMSO-transductions for tree-like graph decompositions*, `arXiv:2412.04970` (`LMCS 22(4:29)2026`) | `.src` `.tex`-scanned | `0` specific hits |
| 5 | 2024 | Kim–Oum, *Vertex-minors of graphs: A survey*, `10.1016/j.dam.2024.03.011` | `search_web` verified; IBS PDF `404` | **Residual** (VoR paywalled) |
| 6 | 2023/26 | Dabrowski et al., *Computing Pivot-Minors*, `arXiv:2311.04656` (`Algorithmica 2026`) | `.src` `.tex`-scanned (`L244`) | Cites `KK18` only for tree vertex-minor conjecture |
| 7 | 2022/24 | Morelle–Sau–Stamoulis–Thilikos, `arXiv:2210.02167` (`10.4230/LIPIcs.ICALP.2023.93`, `Theoretics 24:19`) | `.src` `.tex`-scanned (`L458`) | Lagergren obstruction-size citation only |
| 8 | 2021/23 | Kanté–Kim–Kwon–Oum, `arXiv:2109.12291` (`10.4230/LIPIcs.STACS.2022.40`, `JCTB 160`) | `.src` `.tex`-scanned | `0` hits for Q1 / `pw(T_D)` |
| 9 | 2021/23 | Sau–Stamoulis–Thilikos, `arXiv:2103.00882` (`JCTB 2023`) | `.src` `.tex`-scanned (`L593`) | Lagergren technique citation only |
| 10 | 2020/21 | Dabrowski et al., *Tree pivot-minors and linear rank-width*, `arXiv:2008.00561` (`SIDMA 35(4)`) | `.src` `.tex`-scanned (`L959–961`) | Still quotes Prop. `prop:lrwpw` as-is ($\frac{1}{2}\mathrm{pw}(T_D)\le\mathrm{lrw}(G)\le\mathrm{pw}(T_D)+1$); no Q1 resolution |
| 11 | 2018/20 | Kwon–Oum, *Scattered Classes of Graphs*, `arXiv:1801.06004` (`SIDMA 34(1)`) | `.src` `.tex`-scanned (`L397–399`) | Tree vertex-minor conjecture only |
| 12 | 2016/17 | Oum, *Rank-width: Algorithmic and structural results*, `arXiv:1601.03800` (`DAM 2017`) | `.src` `.tex`-scanned (`L478, L541`) | Tree VM & obstruction-set citation only |
| 13 | 2015/17 | Kanté–Kim–Kwon–Paul, `arXiv:1504.05905` (`Algorithmica 2017`) | `.src` `.tex`-scanned (`L600, L828`) | $\mathrm{lrw}\le 1$ recognition only |
| 14 | 2014/17 | Adler–Kanté–Kwon, Part I, `arXiv:1403.1081` (`Algorithmica 78`) | `.src` `.tex`-scanned (`L3672–3689`) | Commented-out draft of Prop. `prop:lrwpw` only |
| 15 | 2026 | Paul–Protopapas–Thilikos, *An overview of universal obstructions...*, `10.1016/j.dam.2026.05.029` | `search_web` verified; overview of #16 | **Residual** (VoR paywalled) |
| 16 | 2023 | Paul–Protopapas–Thilikos, *Universal Obstructions of Graph Parameters*, `arXiv:2304.14121` | `.src` `.tex`-scanned (`L703, L2769`) | Tree vertex-minor conjecture only |
| 17 | 2015/16 | Kanté, HDR *Studying Graphs: Structure via Rank-Width...* (`CorpusId:253114994`) | `search_web` + `HAL` | Predates `1508.04718v2` / *EJC* 2018; PDF not located |
| OC1 | 2021/23 | Fomin–Golovach–Sau–Stamoulis–Thilikos, `arXiv:2111.02755` (`10.4230/LIPIcs.ICALP.2023.61`) | `.src` `.tex`-scanned | Bib entry `L40701` only (`0` body hits for Q1/`T_D`) |
| OC2 | 2025 | Bojańczyk–Ohlmann, *Graphs of unbounded linear cliquewidth must transduce all trees*, `10.1109/lics65433.2025.00058` | Preprint `arXiv:2501.17556v5` `.src` `.tex`-scanned (24 files) | `0` hits (IEEE VoR paywalled) |

*(Note: `CrossRef` returned `429` on all 6 DOIs in this run; the two `LIPIcs` DOIs (`404` in Step 0 due to lowercase) and the other 3 DOIs were identified via `search_web` and matched to their arXiv preprints above.)*

## Additional Databases & Scans

- **Local repo (`targets/`):** `grep -rliE "1508\.04718|ejc\.2018\.07\.009|pw\(T_D\)|canonical split decomposition"` → only `targets/kante-1508.04718-pwtd-lrw/`.
- **`tools/novelty_grep.py`:** only `2612.29324v1` (`.src` `.tex`-scanned: 1 unrelated split-decomp sentence) and unrelated Kwon hits (Lee–Hhan–Cho–Kwon, Choi–Yoo–Kim–Kwon–Won, Kawarabayashi–Kreutzer–Kwon–Xie).
- **`tools/isitsolved_watch.py query --no-fail`** (ID, DOI, all author surnames, topic terms): `1508.04718` (`0`), `10.1016/j.ejc.2018.07.009` (`0`), `Kante` (`3` unrelated), `Kanté` (`3` unrelated), `Kwon` (`2` unrelated), `distance-hereditary` (`2` unrelated), `linear rank-width` (`15` unrelated), `canonical split decomposition` (`13` unrelated), `pw(T_D)` (`1` unrelated).
- **`tools/arxiv_fetch.py query` (broader):** `all:"1508.04718"` (`0`); `all:"linear rank-width" AND (split decomposition | distance-hereditary | path-width | counterexample)` (`12`, incl. `2607.10594`, `2111.00282`, `1812.06653` — all `.src` `.tex`-scanned, `0` Q1 hits); `au:Kwon AND all:"linear rank-width"` (`8`, all accounted for); `au:Kante AND all:"linear rank-width"` (`6`, all accounted for).
- **DataCite:** `1508.04718` (`0`); `10.1016/j.ejc.2018.07.009` (`2/2`: `LIPIcs.ICALP.2023.93`, `LIPIcs.STACS.2022.40`, both `.tex`-scanned); `linear rank-width distance-hereditary` (`12`, top 5 checked unrelated); `canonical split decomposition path-width` (`110` broad-token hits, top 5 unrelated).
- **Zenodo (quoted/`AND`):** `"1508.04718"` (`0`), `"linear rank-width" AND "distance-hereditary"` (`0`), `"split decomposition" AND "path-width"` (`0`), `"pw(T_D)"` (`5/5` unrelated).
- **HAL (`fl=docid,label_s,producedDateY_i,...`):** `"1508.04718"` (`0`), `"split decomposition" AND "path-width"` (`0`), `"linear rank-width" AND "distance-hereditary"` (`5/5` = Part I/II/WG'14/IPEC'15), `"distance-hereditary" AND "Kwon"` (`5/5`, same set).
- **Palomar CC0 (`?q=` only, `entries` inspected):** `1508.04718` (`0`), `distance-hereditary` (`0`), `Kante` (`0`), `linear rank-width` (`4/4` unrelated), `split decomposition` (`4/4` unrelated), `Kwon` (`2/2` unrelated).
- **HexagonMath (`/api/v1/works?q=...`):** `1508.04718` (`0`), `distance-hereditary` (`0`), `linear rank-width` (`0`), `split decomposition` (`0`), all `next_cursor=None`.
- **Figshare (POST):** `"linear rank-width" "distance-hereditary"` (`0`), `"canonical split decomposition"` (`0`), `"pw(T_D)"` (`0`), `10.1016/j.ejc.2018.07.009` (`10` fuzzy hits, top 5 unrelated).
- **GitHub (unquoted `search/issues` & `search/repositories`, stopped on `403`):**
  - `issues:1508.04718` (`0`), `repos:1508.04718` (`0`), `repos:distance-hereditary split decomposition` (`0`), `repos:linear rank-width` (`1`: `kim-renaud/dcs-rankwidth`, unrelated).
  - `issues:Kante Kwon distance-hereditary` (`1`: `facebookresearch/atlas-lean/pull/2965`, NP-completeness of pathwidth of DH graphs, unrelated); `issues:distance-hereditary path-width` (`6`, titles checked, incl. `FlareZ123/sniper#3985` inspected, unrelated); `issues:linear rank-width split decomposition` (`372` broad-token hits, top 6 incl. `derekblair/math-proofs/pull/182` checked, unrelated); `issues:pw T_D lrw` (`1`, unrelated).
  - `repo:the-omega-institute/trureturing distance-hereditary` (`22/22` all inspected, unrelated); `LuminaBench/solved-conjectures rank-width` (`0`); `Toolbloxindex/solved-problems rank-width` (`0`); `org:lean4human distance-hereditary` (`0`); `org:PalomarArchive distance-hereditary` (`0`).
  - `search_web` `site:github.com` (`0` hits) and `site:github.com/1337isnot1337/solved-conjectures` (`0` hits).
- **`search_web`:** 8 queries across arXiv/DOI/author/title/counterexample terms — `0` prior resolutions of Question 1 found. (AI summaries were not relied upon; primary `.src` files were inspected directly.)

## Honest Residuals for Gate 3

1. **OpenAlex `filter=cites:` `429`** (daily cap until `~2026-12-23T04:40:00Z`): `W2229418891` reports `22` citers (`2026:6, 2025:3`), leaving up to `5` citing works beyond `S2` (`17`) unenumerated.
2. **CrossRef `429`** in this run (Step 0 recorded `10.1016/j.ejc.2018.07.009` `is-referenced-by-count: 9`).
3. **GitHub `403` rate limit** halted enumeration of: `trureturing rank-width` (`281`, top 3 URLs only), `trureturing split decomposition`, `1337isnot1337/solved-conjectures distance-hereditary` (`13`, top 3 URLs only), `1337isnot1337/solved-conjectures rank-width`, `lean4human rank-width` (`9`, top 3 titles unrelated), `PalomarArchive rank-width`.
4. **Inaccessible / paywalled full texts (not bypassed):** `10.1016/j.ejc.2018.07.009` (*EJC* 2018 VoR), `10.1016/j.dam.2024.03.011` (Kim–Oum 2024 *DAM* VoR; IBS PDF URL `404`), `10.1016/j.dam.2026.05.029` (Paul–Protopapas–Thilikos 2026 *DAM* VoR; preprint `2304.14121` scanned), `10.1109/lics65433.2025.00058` (*LICS 2025* VoR; preprint `2501.17556v5` scanned), Kanté 2015 HDR (`CorpusId:253114994`, PDF not found), and `DBLP` (standing Anubis PoW gate).
