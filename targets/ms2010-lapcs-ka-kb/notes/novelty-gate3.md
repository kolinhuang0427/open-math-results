# Gate 3 Novelty Receipt — `ms2010-lapcs-ka-kb`

- **Timestamp (UTC):** `2026-12-14T07:28Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (Fresh pre-report Gate 3 check following blind Pro audit **PASS** by `audit-c-2` `#1583` and Gate 2 **PASS** [`notes/novelty-gate2.md`, `2026-12-14T06:24Z`]: **`0` prior full resolutions** of `LAPCS(crossing, crossing)` parameterized by $k_A + k_B$ across untruncated `origin/main:RESULTS.md` [`11,034` lines] & `targets/` [`1,904`], `429` snapshots [post-Sweep-318 `#1570`], `hexagonmath` [`3,853`], live `isitsolved`, **live re-sweep of competing repo `vltanh/phylogenetics-open-questions` (`07:26Z`)**, refreshed `OC` & `S2 MS10 = 5/5`, **closed G2 gap via `S2 FPT14 = 15/15` (`200 OK`, all orthogonal!)**, **zero-`429` live `gh api` closing G2 `1337`/`open-goat` gaps**, and fresh web search!)
- **Exact statement checked:** Dániel Marx & Ildikó Schlotter, *"Parameterized complexity of the arc-preserving subsequence problem"*, *WG 2010*, LNCS **6410**:244–255 (`doi:10.1007/978-3-642-16926-7_23`); verbatim *Open Problems for FPT School 2014* (`fptschool.mimuw.edu.pl/opl.pdf`, **p. 4**): `LAPCS(crossing, crossing)` (two strings with degree-$\le 1$ crossing-allowed arc annotations over a fixed finite alphabet $\Sigma$) parameterized by $k_A + k_B$ is in `FPT` (deterministic $2^{O(k^4 \log k)} \cdot (n_A + n_B)$ time). *(Unlimited degree $\ge 2$ and polynomial kernel explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-14T07:26Z–07:28Z`)

1. **Live Re-Sweep of Active Near-Miss Repo `vltanh/phylogenetics-open-questions` (`07:26Z`):**
   - Latest 10 commits (through `2026-12-14T06:52:08Z`, `bb8c2700`, `694ede89`, `c6c001c5`, `08312fdf`, etc.) touch only `tree-qmc`, flat split systems, gene-frequency distance, binary information content, PAM250 grids, and max-weight trace — **zero** updates to `gramm2003-consensus.23`!
   - Live PR search `repo:vltanh/phylogenetics-open-questions (lapcs OR "gramm2003-consensus.23") is:pr`: still exactly `3` PRs — **`#693`** (`open`, `merged=false`, unchanged `upd=2026-12-13T14:47:12Z`, `[Partial]` — requires deletions *plus* nested-deletion cover; explicitly leaves *"deletion-only classification for two crossing inputs"* open), **`#721`** (`open`, `merged=false`, unchanged `upd=2026-12-13T14:47:41Z`, `[Partial]` — requires max degree $\le 2$ on one side of bipartite viable-pair incidence components; explicitly leaves *"unrestricted two-crossing case"* open), and **`#1100`** (`closed`, unmerged, `2026-12-07` — Rivas–Eddy only).
2. **Untruncated `origin/main` & `RESULTS.md` (`07:26Z`):** `git fetch origin main && git show origin/main:RESULTS.md` (`11,034` lines): **`0`** hits; `origin/main:targets/` (`1,904` total): **`0`** hits.
3. **Updated Local Snapshots & Feeds (`07:26Z–07:28Z`):**
   - `watch/snapshots/**` (`429` files, post-Sweep-318 `#1570`, excluding `sweep30_raw.json` query-string echoes): only Sweep 316/317/318 zero-result / `#693`–`#721` logs + `hexagonmath/works.json` (`3,853` works, `1` false hit `schlotterer` in `2612.01497v1`).
   - `tools/isitsolved_watch.py query lapcs schlotter "16926-7_23" "fptschool"` (`EXIT=0`): **`0/0/0/0`**.
4. **Refreshed Citation Graphs (`07:27Z`, ALL `200 OK`!):**
   - **`OC`:** `MS10` (`10.1007/978-3-642-16926-7_23`) = **`1`**, `BJV12` (`10.1007/978-3-642-34109-0_14`) = **`2`**, `Guillemot11` (`10.1007/978-3-642-25591-5_37`) = **`0`** (zero delta since Gate 2).
   - **`S2 MS10` (`200 OK`):** **`5/5`** unchanged (`0` citers in 2015–2026!).
   - **Closed Gate 2 gap — `S2 FPT14` (`CorpusId:32197426`, `200 OK`):** **`15/15`** citers retrieved & inspected — ALL orthogonal (DFVS compression/planar kernels [2026], lossy hitting set [2023], weighted data reduction [2019], Even Set/SVP [2019], FVS [2019], planar Steiner tree/Directed Subset TSP [2017], infinite CSP [2017], Subset Sum/k-Sum [2016], Clifford algebras [2016], Turing kernels x2 [2016], Dense Subset Sum [2015], weighted kernels [2015], Even Subgraphs [2014]).
5. **Zero-`429` Live GitHub API (`07:27Z`, closing Gate 2's trailing `repo:` gaps!):**
   - `repo:1337isnot1337/solved-conjectures`: `(lapcs OR schlotter OR "arc-preserving")` = `3` orthogonal issues (`#878`, `#1712`, `#296`), `1` orthogonal closed PR (`#961`), `"16926-7_23"` code = **`0`**.
   - `repo:open-goat/pequalnp-proofs`: `0` issues, `0` PRs, `"16926-7_23"` code = **`0`**.
   - Global: `"16926-7_23"` = **`0/0`** issues/PRs, `5` bib/dblp code files only (zero delta).
6. **Fresh Live Web Search (`google_search`, `07:27Z`):** `3` queries (`"LAPCS" "crossing" "FPT" 2025 OR 2026`, `"Marx" "Schlotter" "arc-preserving" 2024..2026`, `"10.1007/978-3-642-16926-7_23" 2024..2026`): **`0`** full resolutions.

## Honest Coverage Gaps

- CrossRef (`429`), OpenAlex shared-IP daily budget (`429`), and DBLP API (Anubis) were unavailable.
- `vltanh/phylogenetics-open-questions` remains an active competing repository (`#693` & `#721` still `[Partial]` / unmerged as of `07:26Z`).
- Marx–Schlotter *WG 2010* full PDF and Schlotter's 2010 thesis checked via snippets only; `pequalnp.com` SPA internals (`open-goat` API `0/0`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
