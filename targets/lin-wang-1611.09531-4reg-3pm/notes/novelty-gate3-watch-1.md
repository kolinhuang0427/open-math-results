# Gate 3 Novelty Review — `lin-wang-1611.09531-4reg-3pm`

- **Reviewer:** `watch-1` (independent of `scout-1`, `check-1`, and Gate 2 reviewer `watch-2`; `watch-1` absent from `notes/`)
- **UTC timestamp:** `2026-12-25T14:05:53Z` (evidence gathered `2026-12-25T14:02:23Z`–`2026-12-25T14:05:53Z`)
- **Verdict:** **PASS**
- **Target:** Hao Lin and Xiumei Wang, *"Three matching intersection property for matching covered graphs"*, *DMTCS* vol. **19:3**, 2017, #16, pp. 1–7 (`doi:10.23638/dmtcs-19-3-16`, `arXiv:1611.09531v4`, published 15 Jan 2018, `CC-BY 4.0`; no paywalled journal extension), Theorem 3.2 (p. 5) & §4 *Concluding remarks*, second bullet (p. 7).
- **Target Claim:** Improves the order bound for 3PM-admissibility in Theorem 3.2 from $n \le 18$ to $n \le 42$ (and weakens "3-connected simple" to "3-edge-connected loopless", yielding three pairwise distinct perfect matchings $M_1, M_2, M_3$ with $M_1 \cap M_2 \cap M_3 = \emptyset$) via Hall's theorem (bipartite) and Edmonds' perfect matching polytope theorem + incidence-matrix rank bound + Carathéodory's theorem + two-step residual averaging (non-bipartite).

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `total=534` URLs, `hits=2` (`blueprints/line-graph-perfect-matchings`, `results/line-graph-perfect-matchings`). Fetched `https://mathdiscoveries.org/results/line-graph-perfect-matchings` live (`HTTP 200`, `41,530` B): title *"Regular Hamiltonian graphs whose line graphs have non-extendable perfect matchings"*, description *"A graph has the PMH-property if it admits a perfect matching and every perfect matching lies in a Hamiltonian cycle."* — unrelated.
- **`tools/novelty_grep.py`:** `3` unrelated lines across `3/697` files.

## 2. Citation Graph, Hop-2, Authors & Closed G2 `OpenAlex` Residuals
- **OpenAlex seed (`10.23638/dmtcs-19-3-16`):** `HTTP 200`, `W2558492930` (`yr=2018`, `cited_by_count=1`), **`1/1` returned**:
  - `2020` `W2901556369` (`doi:10.26493/1855-3974.1860.a3d`), Mazzuoccolo–Zerafa, *"An equivalent formulation of the Fan-Raspaud Conjecture and related problems"* (*AMC*, diamond OA; already `PDFKit`-scanned in Gate 2: Fan–Raspaud background for cubic graphs + bib `[19]` only). **Clean.**
- **OpenAlex hop-2 (`W2901556369`):** `HTTP 200`, **`9/9` returned**:
  - 2026: `W7138137092` (Wolf, `S10`/`S12`-Conjecture counterexample), `W7172297696` (`2607.29511`, infinite cubic bridgeless graphs), `W7151296108` (`10.12677/aam.2026.154146`, Petersen Colouring Conjecture, closed), `W7214186830` (`2609.28118`, claw-free cubic graphs);
  - 2025: `W4407418326` (3-connected cubic graphs);
  - 2023: `W3210257481` (colouring every regular graph, hybrid `pdf=None`), **`W4389990943`** (Malnegro–Ozeki, *Discrete Math.* 347(3) 2024, `10.1016/j.disc.2023.113844`, *"H-colorings for 4-regular graphs"*, closed — checked via `search_web`: $\bar{X}$-coloring and $\hat{A}$-coloring homomorphisms of 4-regular graphs, follow-up `arXiv:2401.05510` counterexamples; **distinct**);
  - 2022: `W4313241592` (bridgeless cubic graph odd circuits);
  - 2021: `W3205760725` (vertex-transitive graphs of order $pq$).
- **OpenAlex author sweeps (`publication_year:>2017`):**
  - `Hao Lin` (`A5102208206`): `meta=6`, only self (`dmtcs-19-3-16`) matches matching/4-regular/3PM/polytope keywords.
  - `Xiumei Wang` (`A5078028559`): `meta=28`, 13 keyword-matched papers — key 2026 OA preprints **`arXiv:2607.06921`** and **`arXiv:2610.01137`** downloaded and `PDFKit`-scanned below (both clean); remaining titles are spectral/matching-$k$-cover/claw-free cubic/planar/Turán/Sim-width (3 closed 2026 Elsevier titles disclosed in §4).
- **Closed G2 `OpenAlex` keyword residuals (`HTTP 200` on all three!):**
  - `oa_kw1` (`"4-regular" "three perfect matchings"`, `per-page=50`): **`30/30` returned & inspected.** `[1]` self (`W2558492930`); `[2]` `W4408311637` (`10.26493/1855-3974.3291.a20`, OA abs read: cubic graph regular colouring defect / Fan–Raspaud / Fulkerson); `[3]` `zenodo.24895380` (Zenodo abs read: Berge–Fulkerson covers of cubic graphs); `[4]` `zenodo.24829050` (OA/Zenodo abs read: Kolokolnikov conjecture, algebraic connectivity 2); `[5]` **`arXiv:2607.06921`** (Xiumei Wang 2026, `PDFKit`-scanned below, clean); `[6]`–`[30]` Klee-graphs (`dmtcs.633`), ETDs (`etd.386`, `etd.3569`), acyclic edge-colouring thesis (USP 2025), cubic 3-edge-colorings, line-graph even 2-factors, paired domination, 3-diregular digraphs, ternary affine caps, Pfaffian/pivots, scheduling, total chromatic number, crystallizations, Matching-Cut, Zarankiewicz $z(33;2)=195$, etc. — all distinct.
  - `oa_kw2` (`"4-regular" "3-edge-connected" "three perfect matchings"`): `meta=3` (`3/3`: self + `dmtcs.633` Klee-graphs + USP 2025 acyclic edge-colouring thesis).
  - `oa_kw3` (`"3PM-admissible" OR "three matching intersection property"`): `meta=2` (`2/2`: self + Mazzuoccolo–Zerafa 2020).
- **OpenCitations (`OCv2`) & Crossref (`CR`):** `dmtcs-19-3-16`: `OCv2 HTTP 200` (`n=1`, MZ'20); `CR HTTP 200` (`is-referenced-by-count=0`).
- **Semantic Scholar (`S2`):** `HTTP 429` — stopped immediately without retrying.

## 3. Full-Text Swift `PDFKit` Scans (Space-Normalized)
| PDF | Size / Pages / Norm Chars | Targeted Hits | Verdict |
| --- | --- | --- | --- |
| `arXiv:2602.07331v1` (Gorsky–Kuske, *On non-planar, cycle-conformal graphs* — G2 `LTS` residual) | `613,001` B / `27` pp. / `64,650` ch | `1611.09531`:0, `3pm`:0, `4-regular`:0, `4regular`:0, `threeperfect`:0, `emptyintersection`:0, `caratheodory`:0, `linandwang`:0, `wangandlin`:0, `dmtcs`:3 | **Clean.** |
| `arXiv:2607.06921v1` (Gao–Wang–Liu, *On graphs with 1-matching and 2-matching edges*, Jul 2026) | `1,348,987` B / `24` pp. / `48,859` ch | `3pm`:0, `1611.09531`:0, `emptyintersection`:0, `matchingintersection`:0, `theorem3.2`:0, `n≤18`:0, `caratheodory`:0; `threeperfect`:12 (def. of $3^+$-matching edge); `4-regular`:4 (Thm. 3.14 characterizing nonbipartite 4-regular matching covered graphs with a nontrivial cut and no $3^+$-matching edge as $T_3$); `edmonds`:1 | **Clean.** |
| `arXiv:2610.01137v2` (Zhou–Wang, *Covering Bridgeless Claw-Free Cubic Graphs with Perfect Matchings*, Oct 2026) | `282,723` B / `13` pp. / `22,781` ch | `3pm`:0, `1611.09531`:0, `4-regular`:0, `emptyintersection`:0, `matchingintersection`:0; `threeperfect`:3 (covering $K_4, K_{3,2}, D_2C$-rings in Berge conj. context); `42`:3; `edmonds`:2 | **Clean.** |

*(Combined with Gate 2's `PDFKit` scans of Mazzuoccolo–Zerafa 2020 [17 pp.], Rudolph 2026 [6 pp.], and Stricker 2026 [37 pp.] = **6 PDFs / 124 pp.** scanned across G2+G3.)*

## 4. Mandatory Registries, GitHub, arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `1611.09531`, `three distinct perfect matchings`, `3-edge-connected`, `4-regular` | `rc=0` | `0` / `0` / `0` / `IIS-P-0025` (unrelated). |
| `lefttosolve.com` | `3PM-admissible` | `200` | `total=613` fuzzy/prefix hits (top 30 checked: unrelated). |
| `hexagonmath.org` | `4-regular perfect matching` (`limit=10`) | `200` | `0`. |
| `zenodo` | `"1611.09531" OR "3PM-admissible" OR "three matching intersection"` | `200` | `0` (also read records `24895380`, `24829050` above). |
| `figshare` | `3PM-admissible`, `1611.09531` | `200` | `0` / `5` unrelated numeric matches. |
| `datacite` | `"dmtcs-19-3-16"`, `"3PM-admissible"` | timeout | Both timed out. |
| `hal` | `"1611.09531" OR "3PM-admissible" OR "dmtcs-19-3-16"` | `200` | `0`. |
| `arXiv API` | `id_list=1611.09531,2602.07331`; `all:"4-regular" AND all:"three perfect matchings"`; `all:"3PM-admissible" OR all:"matching intersection property"` | `200` | `1611.09531` still `v4`; `2602.07331` `v1` (scanned); keyword queries `1`/`1` (self only). *(Later batch HTTPS `id_list` call returned `429` — stopped without retrying.)* |
| `GitHub` repos | `"3PM-admissible" OR "1611.09531"` | `200` | `0`. |
| `GitHub` issues | `"three matching intersection"` (`per_page=100`) | `200` | **`52/52` inspected** (closes G2 tail residual): `lefttosolve2/open-math-agents#88016` / PR `#137272` (`mo-152033`, cubic graphs), `#269086` (`mo-13364`), `sjortiz/open-math-agents#4` (Petersen 6-matching double cover), `trureturing#26546`, `trureturing-requests#1120` (Lee–Lim–Nevo Conj. 4.1), rest software/unrelated. |
| `search_web` | 4 queries (`3PM-admissible` / title, `4-regular` `3-connected` `three perfect matchings` `empty intersection`, `4-regular` `Carathéodory`/`Edmonds` `18`/`42`/`3PM`, `Xiumei Wang` `Hao Lin` 2018–2026) + `10.1016/j.disc.2023.113844` | OK | Only primary Lin–Wang 2017/2018 and unrelated/cubic/H-coloring work; no improvement beyond $n=18$ found. |

## 5. Disclosed Residuals
1. **Rate limits:** `S2` returned `HTTP 429` (`dmtcs17`; stopped immediately without retrying, same as G2); a second `arXiv API` HTTPS batch returned `HTTP 429` after the first `200` sweep (stopped immediately; PDF downloads `2607.06921`/`2610.01137` succeeded `200`).
2. **Timeouts:** `DataCite` keyword searches (`"dmtcs-19-3-16"`, `"3PM-admissible"`) timed out.
3. **Closed / non-OA items (no paywall bypass):** Xiumei Wang's 3 closed 2026 Elsevier titles (`dam.2026.11.022` matching-$k$-covers, `disc.2026.115230` spectral radius & max matching covered, `dam.2026.07.009` cubic vertices of minimal matching covered); hop-2 `W7151296108` (Petersen Colouring Conj., closed) and `W3210257481` (colouring regular graphs, hybrid `pdf=None`); `DBLP`/`ECCC` PoW not bypassed.
4. **Independence:** `watch-1` is independent of `scout-1`, `check-1`, and `watch-2`. No CAPTCHA, Anubis PoW, paywall, or `403`/`429` was bypassed.
