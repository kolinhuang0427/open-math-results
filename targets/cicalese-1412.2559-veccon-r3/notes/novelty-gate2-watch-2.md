# Gate 2 Novelty Audit (`watch-2`) — `cicalese-1412.2559-veccon-r3`

- **Verdict:** **`PASS`** (zero prior resolution of `VecCon` with $R(V(G))=3$ found across citation graphs, preprints, repos, or web)
- **Timestamp:** `2026-12-20T18:38Z`–`2026-12-20T18:40Z`
- **Role separation:** `watch-2` ∉ `{scout-3, check-2}`
- **Target:** Ferdinando Cicalese, Martin Milanič, and Romeo Rizzi, *"On the complexity of the vector connectivity problem"*, `arXiv:1412.2559v1` (`2014-12-08`, sole version) / *Theor. Comput. Sci.* **591** (2015), pp. 60–71, **`doi:10.1016/j.tcs.2015.04.032`** *(note: original prompt/draft cited `593` / `10.1016/j.tcs.2015.05.025`, which CrossRef confirms is an unrelated TAMC 2015 preface; `scout-3` corrected `TARGET.md` and `PROOF.md` per `#67`)*. §5 Question 4 (`L951–952`): complexity of `VecCon` when $R(V(G))=3$ — proved **in $\mathsf{P}$**.

## Checks Executed (`2026-12-20T18:38Z–18:40Z`)

1. **Primary `.tex` verbatim check:** Verified `tools/.arxiv_cache/eprint/1412.2559/on-the-complexity-of-vector-connectivity.tex` `L95–105`, `L120–136`, and `L945–958`; `TARGET.md` matches verbatim (and confirms the general variant without $r(v) \le d_G(v)$ subsumes Boros et al. 2014).
2. **Citation graphs (Real DOI `10.1016/j.tcs.2015.04.032` + neighbors):**
   - **CrossRef `10.1016/j.tcs.2015.04.032`:** `200 OK`, Vol. `591`, pp. `60–71`, published `2015-08`, `is-referenced-by-count: 1`, `update-to: None`.
   - **OpenCitations v2 `doi:10.1016/j.tcs.2015.04.032`:** `200 OK`, `1` citer (`Kratsch–Sorge`, `10.4230/lipics.ipec.2015.377` / `10.1007/s00453-016-0231-y`).
   - **S2 `DOI:10.1016/j.tcs.2015.04.032/citations`:** `200 OK`, `4/4` (`next=None`; matches OpenAlex `W1520879747` `cited_by_count: 4`!):
     1. Kratsch–Sorge (`1410.8819` / *Algorithmica* `10.1007/s00453-016-0231-y`, 2016) — kernelization, $d$-approx, FPT by $k$; does not resolve $R=3$.
     2. Manuel Sorge (2016 PhD thesis, `10.14279/depositonce-5635`) — `S2` `citationCount: 2` (`Froese18`, `Jungnickel18`, both unrelated).
     3. & 4. Milanič 2014 Workshop notes (`CorpusId:18208702`, `267899389`).
   - **S2 `DOI:10.1007/s00453-016-0231-y/citations`:** `200 OK`, `3/3` (`next=None`; matches OA `W1526906366` `cited_by_count: 3`!): `conf/soda/Lokshtanov0Z22` (`10.1137/1.9781611976465.13`, representative weight functions / parameterized counting), `10.1016/j.tcs.2015.04.032`, `10.14279/depositonce-5635`. (`OC` v2: `1` citer; `OC` `10.4230/lipics.ipec.2015.377`: `1` citer.)
   - **S2 `DOI:10.1002/net.21545/citations` (Boros–Heggernes–van 't Hof–Milanič, *Networks* 2014):** `200 OK`, `5/5` (`next=None`; same 5 items above). `OA` `W2133304595` reports `cited_by_count: 7` (2 extra citers unenumerable due to OA `429`). (`OC` v2: `2` citers, both above.)
   - **CrossRef search `"vector connectivity Cicalese Milanic Rizzi"`:** `200 OK`, top 10 contain no post-2015 `VecCon` paper (only `10.1016/j.tcs.2015.04.032` and 2011 Vector Domination `10.1007/978-3-642-22953-4_25`).
3. **Live `tools/arxiv_fetch.py` queries (`4/4` OK):**
   - `--id-list 1412.2559,1410.8819`: sole `1412.2559v1` (`2014-12-08`), `1410.8819v2` (`2015-06-23`).
   - `all:"vector connectivity"`, `all:"VecCon"`, `all:"vector connectivity" AND (all:"3" OR all:"SPQR" OR ...)`: no post-2015 `VecCon` $R(V(G))=3$ paper in top results (`task-82`).
4. **Local corpus & `isitsolved.com`:**
   - `tools/novelty_grep.py "1412.2559" "1410.8819" "VecCon" "vector connectivity" "Cicalese" "04.032" "0231-y"`: `0` lines across `0/232` files.
   - `tools/isitsolved_watch.py query`: `1412.2559`/`1410.8819`/`VecCon`/`Cicalese` all `{}`; `"vector connectivity"` has `0` relevant hits.
5. **GitHub REST API (`api.github.com/search/*`), HexagonMath, Zenodo, Figshare:**
   - **GH:** `repositories` `"vector connectivity"` (`0`); `issues` `"1412.2559"` (`0`), `"vector connectivity" VecCon` (`0`), `Cicalese Milanic Rizzi` (`0`), `repo:the-omega-institute/trureturing VecCon` (`3` unrelated), `repo:1337isnot1337/solved-conjectures vector connectivity` (`26`, top 5 unrelated: Tutte 5-flow, Kelly–Ulam, Berge–Fulkerson, RBS, Lovász).
   - **HexagonMath (`api/v1/works`):** `VecCon`, `Cicalese`, `Milanic`, `vector-connectivity`, `1412.2559`, `SPQR` all `0`.
   - **Zenodo:** `1412.2559` (`0`), `"VecCon"` (`0`), `"vector connectivity" Cicalese` (`27`, top 5 unrelated), `"vector connectivity" SPQR` (`54`, top 5 unrelated).
   - **Figshare:** `1412.2559` (`5`, unrelated), `vector connectivity Cicalese` (`0`), `VecCon SPQR` (`0`).
6. **Web search (`6` queries):** Confirmed IWOCA 2015 open problem session talk by Cicalese (*"Vector connectivity with demands at most 3"*); `0` resolutions of $R(V(G))=3$ / $d \le 3$ found across `2015–2026` queries incl. synonym `"vector 3-connectivity"` and Sorge's `depositonce-5635`.

## Disclosed Residuals (Not Covered)

- **Semantic Scholar `ARXIV:1412.2559` / `ARXIV:1410.8819`:** returned `HTTP 429`, though their published journal DOIs (`10.1016/j.tcs.2015.04.032` and `10.1007/s00453-016-0231-y`) returned `200 OK` with exact `next=None` counts matching OpenAlex (`4/4` and `3/3`).
- **OpenAlex `filter=cites:`:** daily IP `HTTP 429` until `2026-12-21T04:40Z`; specifically leaves **+2 extra citers of Boros et al. (`10.1002/net.21545`)** (`OA=7` vs `S2=5`) unenumerated (re-check at Gate 3 if after reset).
- **OEIS API:** returned `HTTP 403 Forbidden` (not relevant to graph complexity theorem).
- **Paywalled/unpublished full texts:** `10.1016/j.tcs.2015.04.032` VoR, `10.1007/s00453-016-0231-y` VoR, `depositonce-5635` thesis PDF, and `conf/soda/Lokshtanov0Z22` PDF not read directly.
- **X / social media:** Not searched (no `chrome-devtools`).
