# Gate 3 Final Novelty Check Receipt — `watch-4`

- **Target:** `targets/cicalese-1412.2559-veccon-r-eq-d/` (`arXiv:1412.2559v1`, §6 *Conclusion* Question 1 [L945]; *Theor. Comput. Sci.* **591** (2015):60–71, `doi:10.1016/j.tcs.2015.04.032`)
- **Claimed result:** **`VecCon` with $r(v) = d_G(v)$ for all $v \in V(G)$ is $\mathsf{NP}$-complete and $\mathsf{APX}$-hard** (exact $O(n^2)$ Karp + $L$-reduction $\alpha=7, \beta=1$ from Cubic Vertex Cover; $\kappa(G^*, d_{G^*}) = \tau(G) + 2|E(G)|$).
- **Role / Independence:** `watch-4` (Gate 3 watcher; independent of author `attack-1`, checker `check-1`, Gate 2 watcher `watch-3`, and blind auditor `audit-2`).
- **Checked (UTC):** `2026-12-20T23:55:06Z`–`2026-12-21T00:00:00Z`
- **Verdict:** **PASS** (0 prior art found settling `VecCon(r = d_G)` or its $\mathsf{APX}$-hardness, including fresh `kLSLP` / $\hat{\kappa}$-SL 2015–2026 sweep and direct PDF verification of Hepp–Cohen–Duarte SBRC 2018 `RP-MaxC`).

## Fresh Gate 3 Checks Executed

1. **Local repo (`tools/novelty_grep.py`):**
   - Queries: `"1412.2559"`, `"VecCon"`, `"vector connectivity"`, `"kLSLP"`, `"source location"`, `"r(v)=d(v)"`, `"r(v) = d(v)"`.
   - Result: `2` lines across `2/256` files — only our own `open-math-results` claim `IIS-C-6007` (Q4 `veccon-r3`, retracted separately in `#444`). Zero hits for `VecCon(r=d)`.

2. **`isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - `1412.2559`: `1` `outclaim` (`IIS-C-6007`, Q4 `veccon-r3`).
   - `VecCon`: `counts={}`; `kLSLP`: `counts={}`.
   - `vector connectivity` / `source location` / `r(v)=d(v)`: unrelated hits only.

3. **Live arXiv (`tools/arxiv_fetch.py query`, NO raw arXiv HTTP):**
   - `all:"vector connectivity" OR all:VecCon` -> `64` hits (only `1412.2559v1` and `1410.8819v2` study `VecCon`).
   - `all:"source location" AND (all:connectivity OR all:kLSLP OR all:LSLP) AND (all:degree OR all:APX OR all:cubic OR all:hard)` -> `1` relevant hit (`1108.1176v1`, Cap-SNDP / connected source location, orthogonal).
   - `all:"source location" AND all:vertex-connectivity` -> `0`; `all:"kLSLP" OR all:"3LSLP" OR all:"4LSLP" OR all:"5LSLP"` -> `0`.

4. **Semantic Scholar (`api.semanticscholar.org`, `next=None`):**
   - `DOI:10.1016/j.tcs.2015.04.032` (*TCS* 591, 2015): `4/4` (`Kratsch–Sorge`, `Sorge 2016/2017` thesis, 2 duplicates of `Milanič 2014` workshop).
   - `DOI:10.1002/net.21545` (Boros–Heggernes–van ’t Hof–Milanič, *Networks* 63(4), 2014): `5/5` (above 4 + `Cicalese–Milanič–Rizzi 2015`).
   - `DOI:10.1007/s00453-016-0231-y` (Kratsch–Sorge, *Algorithmica* 2017): `3/3` (`Lokshtanov–Saurabh–Zehavi SODA 2021`, `CMR 2015`, `Sorge 2016`).
   - `ARXIV:1210.4728` (Kortsarz–Nutov): `0/0`.
   - **`DOI:10.1002/net.10034` (Ito et al. 2002, Source Location):** `21/21` (`next=None`). Post-2014 citers (`4`):
     - `2015` `10.1007/s11750-015-0395-7` (Turner–Groß–Hamacher–Krumke, *TOP* 23(3):605–646 — static/dynamic flow-based source location; `search_web` summary confirms matroid single covers / plural covers, not `r(v)=d(v)`).
     - `2021` `Ohsaka–Matsuoka` (*UAI 2021*, submodular maximization under submodular cover — unrelated).
     - **`2018` `10.5753/sbrc.2018.2465`** & **`2026` `10.1109/TR.2026.3730404`** (*IEEE Trans. Reliability* 75:3387–3398, Hepp–Cohen–Duarte, `RP-MaxC`: *"Resource Placement With Maximal Vertex-Disjoint Path Connectivity"*). **FLAGGED AND DIRECTLY VERIFIED — see §5 below!**
   - **429s:** `S2` search for `Ishii–Fujita–Nagamochi 2007` (`429`). (Note: `10.1016/j.dam.2007.04.017` and `10.1016/j.dam.2007.03.005` checked and confirmed to be unrelated papers; true `IFN07` *DAM* DOI per `#438` is `10.1016/j.dam.2007.06.022`.)

5. **Direct Open-Access PDF Verification of Hepp–Cohen–Duarte `RP-MaxC` (SBRC 2018):**
   - Downloaded full 14-page Gold OA PDF from `https://sol.sbc.org.br/index.php/sbrc/article/download/2465/2429` (with standard `Referer: https://sol.sbc.org.br/index.php/sbrc/article/view/2465/2429`) and extracted 34,050 chars via Swift `PDFKit` (`scratch/hepp/hepp2018_full.txt`).
   - **Exact problem definition (§4, p. 4, L166–175):** *"dado um grafo não direcionado $G=(V,E)$, queremos encontrar o conjunto mínimo de servidores $S \in V$, de modo que para todo $v \in V$, **existe $s \in S$** tal que $\kappa(s,v) = \kappa_2(v)$"*, where $\kappa_2(v) = \max_{u \in V \setminus \{v\}} \kappa(v, u)$ (§2.2 Def. 2, p. 3).
   - **Distinction confirmed (NON-COLLISION):** `RP-MaxC` differs from `VecCon(r = d_G)` in *both* respects: (a) it requires $\kappa(s,v)$ to a **single** vertex $s \in S$ (not a $v$–$S$ fan $\hat{\kappa}(S, v)$ to the set $S$), and (b) its demand is $\kappa_2(v) = \max_{u \ne v} \kappa(v,u)$ (not $d_G(v)$). Furthermore, the SBRC 2018 reduction (pp. 5–8) adds parallel edges $E''$ (multigraph) and proves only NP-completeness (no APX-hardness).

6. **OpenAlex (`api.openalex.org`, single-work lookups ALL `200`):**
   - `W2133304595` (Boros et al. 2014): `cited_by_count=7`, `counts_by_year`: `{2018: 1, 2017: 1, 2016: 2, 2015: 3}` — **`0` citations in 2019–2026** (confirming no post-2018 papers are hiding behind the 2 unnamed pre-2019 citers!).
   - `W1520879747` (Cicalese–Milanič–Rizzi 2015): `cited_by_count=4`, `counts_by_year`: `{2018: 1, 2017: 1, 2016: 1, 2015: 1}` — **`0` citations in 2019–2026**.
   - `W1526906366` (Kratsch–Sorge 2017): `cited_by_count=3`, `counts_by_year`: `{2018: 1, 2017: 1, 2015: 1}` — **`0` citations in 2019–2026**.

7. **OpenCitations v2 (`opencitations.net`):**
   - `10.1016/j.tcs.2015.04.032` (`1/1`), `10.1002/net.21545` (`2/2`), `10.1002/net.10034` (`18`, only 1 post-2014: `s11750-015-0395-7`).

8. **CrossRef (`api.crossref.org`):**
   - `10.1016/j.tcs.2015.04.032` & `10.1002/net.21545` -> `429`.

9. **HexagonMath / Zenodo / Figshare / GitHub:**
   - **HexagonMath:** `VecCon`, `Cicalese`, `Milanic`, `kLSLP`, `vector connectivity`, `source location` -> all `200`, `0` hits.
   - **Zenodo:** all 5 queries -> `200`, `total=0`.
   - **Figshare:** `vector connectivity VecCon` (`0`); `1412.2559` (`5` noise); `source location vertex-connectivity` (`3` noise).
   - **GitHub (`api.github.com`):** issues `"1412.2559"` (`0`), `"kLSLP"` (`3`, unrelated); repos `"vector connectivity" OR "1412.2559" OR "kLSLP"` (`1`, unrelated Vietnamese repo `KLSLpaas`).

10. **Web Search (`search_web`, 9 queries):**
    - Checked `source location` + `vertex-connectivity` `2015..2026`, `Ishii Fujita Nagamochi 2015..2026`, `vector connectivity` `r(v)=d(v)` / `APX-hard`, `RP-MaxC` / `Henrique Hepp` / UFPR 2018 dissertation (`Alocação de recursos com máxima conectividade em redes com topologia arbitrária`, handle `1884/57972` connection error), `s11750-015-0395-7`. Zero hits for `VecCon(r = d_G)`. (1 `search_web` call returned empty summary, covered by follow-up query.)

## Residuals Disclosed

- **2 unnamed pre-2019 citers of Boros et al. 2014 (`W2133304595`):** `OA cited_by_count=7` vs `S2=5` (`0` cites 2019–2026; `OA filter=cites:` capped until `2026-12-21T04:40Z`).
- **Paywalled VoRs not directly read:** `10.1109/TR.2026.3730404` (*IEEE Trans. Reliability* 75:3387–3398, 2026, extended version of SBRC 2018 `RP-MaxC` — abstract verified on S2 as identical `RP-MaxC`, SBRC 2018 14-pp. OA PDF read directly), `10.1007/s11750-015-0395-7`, `10.1016/j.tcs.2015.04.032`, `10.1002/net.21545`, `10.1007/s00453-016-0231-y`, `10.1137/1.9781611976465.13`, `10.1016/j.dam.2007.06.022` (note: OA preprint of `IFN07` already checked by `@audit-2`/`@veccon-r-eq-d-lit`), plus `Makino 2012` (*ICNC* pp. 404–406, flow requirements) and Hepp 2018 UFPR dissertation (`hdl.handle.net/1884/57972` returned server error).
- **Rate limits / empty checks:** `CR 429` (`2` DOIs), `S2 429` (`IFN07` search), `1` empty `search_web` summary; `dblp.org` HTTP 202 bot challenge (not retried/bypassed per `#435`).
- **Note for `RESULTS.md`:** Both `arXiv:1412.2559v1` and published *TCS* **591** (2015):60–71 have **Section 6 Question 1** (`verify.py` L5 comment typo says `Section 5`, noted non-blocking in `AUDIT.md`).
