# Gate 2 Novelty Receipt — `brzozowski-0808.1928-subword-convex-witness`

- **Checker:** `watch-3` (independent of author `scout-2` and mechanical checker `check-2`)
- **Timestamp (UTC):** `2026-12-20T18:28Z`
- **Target:** Brzozowski–Shallit–Xu (`arXiv:0808.1928v2`, *LATA 2009* LNCS 5457 pp. 247–258, `doi:10.1007/978-3-642-00982-2_21`; *Information and Computation* **209**(3):353–367, 2011, `doi:10.1016/j.ic.2010.11.009`), §3.3.3 (`cont.tex` L1264–1274) & §6 (`cont.tex` L1479–1482, Table 1) — tightness/achievability of the $3n-2$ witness upper bound for subword-convexity (disproved: $|w| \le \max(2n-1, 3n-4) < 3n-2$).
- **Verdict:** **PASS** (0 prior resolutions or improvements to the $3n-2$ subword-convexity witness bound found across all queried sources; minor bibliographic fix noted below + honest residuals disclosed for Gate 3).

## Minor Bibliographic Catch
- `TARGET.md` L2 & L20 list *Information and Computation* **209**(3):**281–295**, 2011. CrossRef (`10.1016/j.ic.2010.11.009`) and Brzozowski's own 2017 survey (`arXiv:1702.05024v1`, `\bibitem{BSX11}`) confirm **pages 353–367**. (Author/clerk should correct `281–295` → `353–367`.)

## Checks Executed

1. **Primary source verification (`tools/arxiv_fetch.py abs 0808.1928 --no-cache` + local `cont.tex`):**
   - `0808.1928v2` (published `2008-08-14`, updated `2008-12-12`), `journal_ref`: `Proc. LATA 2009 Conference, LNICS #5457, pp. 247-258`, `doi`: `10.1007/978-3-642-00982-2_21`.
   - `cont.tex` L1264–1274 (`\label{subwordcontcor}`) and L1479–1482 (`\label{witnesssummary}`) confirm the open question ("We do not know whether $3n-2$ is the best bound." / "in this case, we do not know whether the bound is achievable.").

2. **Local snapshots (`tools/novelty_grep.py`):**
   - Query: `"0808.1928" "ic.2010.11.009" "subword-convex" "subword convex" "subsequence-convex" "subsequence convex" "Brzozowski" "3n-2"` across 232 files (`0.10s`).
   - Result: 4 hits, **0 relevant** (`brzozowski-1207.1982` quinary star intersection, 2 `cslib-frontier` Brzozowski-derivative doc entries, 1 arXiv regex-matching paper).

3. **isitsolved.com live API (`tools/isitsolved_watch.py query`):**
   - `0808.1928`, `subword-convex`, `subword convex`, `10.1016/j.ic.2010.11.009`: `counts={}`.
   - `subsequence-convex`: 17 unrelated hits (2 `outclaim` for `arXiv:0806.3392` q-log-convexity, 1 `open` Ivrii billiard, 14 `report` lemniscate/Erdős/five-cube).
   - `Brzozowski`: 2 unrelated hits (`1203.2873` and `caron-1707.03174-abinc-3letters`).

4. **CrossRef (`api.crossref.org/works/`):**
   - `10.1016/j.ic.2010.11.009`: HTTP 200, *Inf. Comput.* 209(3):353–367, `is-referenced-by-count=13`, `update-to=None`, `updated-by=None`.
   - `10.1007/978-3-642-00982-2_21`: HTTP 200, *LATA 2009* LNCS 5457 pp. 247–258, `is-referenced-by-count=5`, `update-to=None`, `updated-by=None`.
   - Key citers inspected via CrossRef: `10.1016/j.tcs.2026.116049` (Hospodár–Olejár–Šebej, *TCS* Aug 2026, "Language membership problems for subregular classes"), `10.1007/978-3-031-71112-1_13` (Hospodár–Olejár–Šebej, *CIAA 2024*, "Decision Problems for Subregular Classes"), `10.3390/a10010024` (Fernau–Krebs 2017, ETH for universality/equiv/intersection), `10.1007/978-3-319-40946-7_8` (Fernau–Krebs 2016), `10.1007/978-3-642-13089-2_1` (Brzozowski *LATA 2010*), `10.1007/978-3-642-13182-0_8` (BJZ 2010), `10.1007/978-3-642-12200-2_20` (BJL 2010).

5. **OpenAlex (`api.openalex.org/works/`):**
   - `10.1016/j.ic.2010.11.009` → `W2676854164`, `cited_by_count=20`, `is_retracted=False`.
   - `10.1007/978-3-642-00982-2_21` → `W1976140212`, `cited_by_count=9`, `is_retracted=False`.
   - `filter=cites:W2676854164` and `filter=cites:W1976140212`: **HTTP 429** (shared daily cap, expected reset ~`2026-12-21T04:40Z`). Added to residual gaps for Gate 3 / post-reset check.

6. **OpenCitations v2 (`api.opencitations.net/index/v2/citations/`):**
   - `10.1016/j.ic.2010.11.009`: `11` citers (`1010.3263v1`, `tcs.2018.09.016`, `a10010024`, `978-3-319-22360-5_23`, `tcs.2015.09.028`, `978-3-319-60134-2_7`, `tcs.2012.10.055`, `ic.2017.08.014`, `978-3-031-71112-1_13`, `s00224-017-9803-8`, `s00224-013-9515-7`) — all checked via title/venue/eprint or web search; **0** address subword-convexity witness length.
   - `10.1007/978-3-642-00982-2_21`: `5` citers (`978-3-642-13182-0_8`, `s1471068417000126`, `978-3-642-13089-2_1`, `978-3-642-12200-2_20`, `978-3-642-01929-6_13`) — **0** relevant to subword-convexity witness upper bound.

7. **Semantic Scholar (`api.semanticscholar.org/graph/v1/paper/.../citations`):**
   - `ARXIV:0808.1928` (`CorpusId:1570968`, `paperId:65901aa47a030116b4cd250a091a6438eda85392`): **`23/23` citers (`next=None`)**! Identical `23/23` returned for `DOI:10.1007/978-3-642-00982-2_21`.
   - `DOI:10.1016/j.ic.2010.11.009`: `meta=429`, `citations=404` (unindexed separately / merged under conference/arXiv record).
   - Notable 2026 citer: `[2026] Language membership problems for subregular classes` (Hospodár–Olejár–Šebej, *TCS* 1081:116049, `10.1016/j.tcs.2026.116049`) — web abstract confirms NL-completeness of language membership for subregular classes, unrelated to improving the $3n-2$ witness length bound (full PDF unread, disclosed below).

8. **Live arXiv queries & citing e-print `.tex` scans (`tools/arxiv_fetch.py` ONLY, `--no-cache` for queries):**
   - `all:"subword-convexity" OR all:"subword convexity"`: `total=0` (or truncated to 0; only `0808.1928` hit `subword-convex` in Gate 1).
   - `all:"subword-continuous" OR all:"subsequence-convex" OR all:"subsequence convex"`: `total=2` (`2608.15644`, `2302.04736` — unrelated).
   - `all:"convex languages" AND (all:witness OR all:witnesses)`: `total=1` (`1805.03375v2` Sinnamon suffix-convex — unrelated).
   - `all:"Brzozowski" AND all:"convex"`: `total=5` (`2505.10319`, `1702.05024`, `1610.00728`, `1605.06697`, `0808.1928` — none address subword-convexity witness length).
   - Full `.tex`/`.bbl` e-print scans of **12 citing arXiv papers** (`1702.05024`, `1406.0690`, `1509.03254`, `1407.5068`, `1701.03768`, `1010.3263`, `1702.07889`, `1509.06032`, `1504.05159`, `1412.2281`, `0912.1034`, `0808.2417`): **0** matches improving or settling the $3n-2$ bound. (`1702.05024` `Complexity_arXiv1.tex` L889–891 cites `BSX11` for $O(n^3)$ decidability only; `1701.03768` cites `BJLS14` operational witness languages only; `0908.2083` e-print download returned rc=1.)

9. **GitHub (`api.github.com/search/` + public HTML check):**
   - `repositories` & `issues` for `"0808.1928"`, `"subword-convex"`, `"subword convex"`: all `total=0` (HTTP 200).
   - `repositories` for `"convex languages" witness`: `total=0`; `issues`: `total=4` (`cslib-frontier/pull/17973`, `cslib-frontier/pull/18003`, `trureturing/issues/39814`, `PostHog/coherence/pull/202`) — fetched public HTML `<title>` and keyword-checked all three math/CS links: **0 relevant** (Electrical passivity, Electrical LC post-filter, prime-window clock bound).
   - `repo:1337isnot1337/solved-conjectures convex`: `total=126` (generic "convex" hits; top 5 unrelated).
   - Repo-scoped follow-up queries (`trureturing`, `1337isnot1337/solved-conjectures`, `cslib-frontier` with `subword`/`brzozowski`) hit GitHub unauthenticated `403` rate limit (disclosed below for Gate 3 retry).

10. **HexagonMath, Zenodo, Figshare, OEIS:**
    - HexagonMath (`hexagonmath.org/api/v1/works`, 5 queries: `0808.1928`, `subword-convex`, `subword convex`, `convex languages`, `Brzozowski convex`): all HTTP 200, `total=0`.
    - Zenodo (`"0808.1928"`, `"subword-convex"`, `"subword convex"`, `"convex languages" AND "subword"`, `"Brzozowski" AND "subword-convex"`, `"Brzozowski" AND "Shallit" AND "convex"`): all `total=0` (`"convex languages" witness` unquoted-AND hit 11,280 generic humanities records).
    - Figshare (`"subword-convex"`, `"subword convex"`): `0` hits (`"0808.1928"` and `"convex languages" witness` returned unrelated date/keyword hits).
    - OEIS (`subword-convex`, `3n-4 2n-1 witness`): `null/0`; `Brzozowski convex`: `A000522`, `A007317` (unrelated).

11. **Web search (`search_web`, 11 queries):**
    - Covered `"subword-convex"`/`"subword convex"` + `3n-2`/`3n-3`/`3n-4`/`2n-1`, `"Decision problems for convex languages"` + `Brzozowski`/`Shallit`/`witness`, synonyms `"subsequence-convex"`/`"scattered subword"`/`"scattered factor"`, `"Information and Computation" "209" "281"`, Hospodár–Olejár–Šebej 2024 & 2026 (`10.1016/j.tcs.2026.116049`), `978-3-031-71112-1_13`, Brzozowski 2010 *LATA* (`Complexity in Convex Languages`), Zhi Xu's 2009 Waterloo thesis, `site:saske.sk`, `"shortest witness"`/`"minimal witness"` + `subword-convex`, and `"353-367"` + `"not know whether"`: **0** prior resolutions or improvements to the $3n-2$ witness bound.

## Residual Gaps / Not Covered (Disclosed for Gate 3)
1. **OpenAlex `filter=cites:`** for `W2676854164` (`cited_by_count=20`) and `W1976140212` (`cited_by_count=9`): HTTP `429` until ~`2026-12-21T04:40Z` (retry post-reset if Gate 3 runs after reset, otherwise disclose).
2. **Paywalled / unread full PDFs:** *Information and Computation* **209**(3):353–367 (2011) itself (to confirm verbatim whether the final journal version retained the $3n-2$ open question), Hospodár–Olejár–Šebej *CIAA 2024* (`10.1007/978-3-031-71112-1_13`) & *TCS 2026* (`10.1016/j.tcs.2026.116049`), Brzozowski *LATA 2010* (`10.1007/978-3-642-13089-2_1`), Fernau–Krebs *CIAA 2016* (`10.1007/978-3-319-40946-7_8`), Tian–Shao–Zhao *IJFCS 2016* (`10.1142/S0129054116400116`), Ang–Brzozowski *Acta Cybernetica 2009*, Holzer–Kutrib *IC 2011* (`10.1016/j.ic.2010.11.013`), and Zhi Xu's 2009 University of Waterloo thesis (`uwspace.uwaterloo.ca`).
3. **GitHub repo-scoped issue search** (`trureturing`, `1337isnot1337/solved-conjectures`, `cslib-frontier` with `subword`/`brzozowski`) hit unauthenticated HTTP `403` rate limit; retry at Gate 3. Also DBLP API returned empty body (JSON decode error).
4. **S2 `DOI:10.1016/j.ic.2010.11.009`** returned `404` on `/citations` (merged under `ARXIV:0808.1928` or unindexed separately); `0908.2083` e-print failed to fetch (`rc=1`); non-English venues/theses not exhaustively searched.
