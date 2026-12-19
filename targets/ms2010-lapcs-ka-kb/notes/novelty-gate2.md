# Gate 2 Novelty Receipt — `ms2010-lapcs-ka-kb`

- **Timestamp (UTC):** `2026-12-14T06:24Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** *(with **active competing-repo WATCHLIST flag**: `vltanh/phylogenetics-open-questions` PRs `#693` & `#721` are active partial results updated `2026-12-13T14:47Z` — both explicitly leave unrestricted `LAPCS(crossing, crossing)` by deletion budget open! Must re-check that repo at Gate 3!)*
- **Exact statement checked:** Dániel Marx & Ildikó Schlotter, *"Parameterized complexity of the arc-preserving subsequence problem"*, *WG 2010* (`LNCS 6410:244–255`, `doi:10.1007/978-3-642-16926-7_23`); verbatim *Open Problems for FPT School 2014* (`fptschool.mimuw.edu.pl/opl.pdf`, p. 3): given two strings with arcs `(A, M_A)`, `(B, M_B)` over fixed finite alphabet $\Sigma$ (every letter incident to at most one arc; crossing arcs allowed, i.e. `LAPCS(crossing, crossing)`), and integers $k_A, k_B$, decide whether deleting $k_A$ letters from $A$ and $k_B$ from $B$ yields equal arc-annotated strings — **is this `FPT` parameterized by $k_A + k_B$?** *(Unlimited degree $\ge 2$ and polynomial kernel explicitly excluded.)*

## Sources & Exact Queries Run

1. **Untruncated `origin/main` & `RESULTS.md` (`06:17Z–06:18Z`):**
   - `git fetch origin main && git show origin/main:RESULTS.md` (`10,975` lines): regex `marx.{0,20}schlotter|\bschlott|\blapcs\b|arc.?preserv|strings? with arcs|16926-7_23|fptschool|guillemot|linear matching` = `1` orthogonal hit (`L6472`, proof-complexity linear matching width).
   - `git ls-tree --name-only origin/main targets/` (`marx|schlotter|lapcs|arc`): `0` collisions.
2. **Local Snapshots (`06:17Z–06:19Z`):**
   - Strict regex scan over `407` files in `watch/snapshots/**` (incl. `1337isnot1337/solved-conjectures`): **`0`** hits.
   - `watch/snapshots/hexagonmath/works.json` (`3,712` works): `1` false hit (`schlotterer`).
3. **Live `isitsolved` API (`tools/isitsolved_watch.py query`, `06:17Z`):**
   - `lapcs`, `schlotter`, `16926-7_23`, `fptschool`: `0` each. `arc-preserving` (`2` open, `33` outclaim, `78` report) & `strings with arcs` (`13` report): unrelated token matches (`IIS-O-5223` highly arc-transitive digraphs, `IIS-C-3598` arch walk, etc.).
4. **Forward Citation Graphs (`06:18Z–06:22Z`):**
   - **Marx–Schlotter *WG 2010* (`10.1007/978-3-642-16926-7_23`):** `OC=1` (Guillemot 2011), OpenAlex `cited_by_count=4` (`W29789891`, before shared-IP `429`), **`S2=5/5` paginated (ZERO citers in 2015–2026!)**:
     1. Schlotter (2010), *Parameterized Complexity of Graph Modification and Stable Matching Problems* (PhD thesis).
     2. Guillemot (*ISAAC* 2011, `10.1007/978-3-642-25591-5_37`, *Parameterized Algorithms for Inclusion of Linear Matchings* — pattern inclusion `k_B = 0`; `OC=0`, `S2=1/1` = Guillemot–Marx 2013 permutation patterns).
     3. Gorbenko–Popov (2011, `arXiv:1104.4433`, *Arc-preserving subsequences of arc-annotated sequences* — NP-c of 1-frag crossing/chain; `S2=1/1` pre-2013).
     4. Gorbenko–Popov (*IJCS* 2012, *The c-Fragment Longest Arc-Preserving Common Subsequence Problem*).
     5. *Open problems for FPT School 2014* (`CorpusId:32197426`).
   - **Blin–Jiang–Vialette (2012, `10.1007/978-3-642-34109-0_14`, crossing-free / `nested, nested`):** `OC=2/2`, `S2=6/6` (2013–2017: `LCSk`, white-matter fiber bundles, *Bull. EATCS* 2014 survey) — zero `crossing, crossing` `k_A + k_B` `FPT`.
5. **`tools/arxiv_fetch.py` (`06:19Z–06:24Z`):**
   - `all:"arc-preserving"`: `4/4` orthogonal (`2310.07227v2` pushable homomorphisms, `1702.00318v1` evolutionary heuristic for LAPCS, `1104.4433v1`, `0911.0577v2` nested APS in linear space).
   - `all:"LAPCS"`: `3/3` (`2507.21481v1` & `2301.11085v2` pancreatic cancer, `1104.4433v1`).
6. **Live GitHub API (`gh api`, `06:18Z–06:22Z`):**
   - `search/code`: `"16926-7_23"` (`5` bibliography files), `repo:open-goat/pequalnp-proofs lapcs` (`0`), `repo:1337isnot1337/solved-conjectures "arc-preserving"` (`0`), `"arc-preserving" schlotter` (`9`: `5` bibliography + `4` in `vltanh/phylogenetics-open-questions`, inspected below).
   - `search/issues`: `lapcs is:issue` (`3`, LoongArch ABI noise), `16926-7_23 is:issue` (`0`), `marx schlotter is:issue` (`1`: `the-omega-institute/trureturing#40557`, Bouvel–Fertin–Vialette §5.1, unrelated), `(lapcs OR "arc-preserving") is:pr` (`3,368` — top hits inspected below); `repo:vltanh/phylogenetics-open-questions` (`lapcs is:pr` = `2`, `gramm2003-consensus.23 is:pr` = `1`, `lapcs is:issue` = `0`).
7. **Web Search (`google_search`, `06:17Z–06:20Z`):** `10` queries (`"LAPCS" "crossing" "FPT"`, `"arc-preserving subsequence" "Marx" "Schlotter" "crossing"`, `"strings with arcs" "FPT"`, `"longest arc-preserving common subsequence" 2014..2026`, `"10.1007/978-3-642-16926-7_23"`, `"LAPCS" "parameterized" "deletion"`, `"Open problems" "FPT School" "strings with arcs"`, `"LAPCS" "UTVPI"`, `"arc-preserving subsequence" 2020..2026`, `"2010" "Marx" "Schlotter" "k_A"`): **`0`** full resolutions.

## Near Misses Verified NOT to Settle Exact Statement

- **`vltanh/phylogenetics-open-questions` (active AI campaign, Dec. 1–13, 2026 — ADD TO WATCHLIST!):**
  - **PR `#693` (`open`, updated `2026-12-13T14:47Z`, `gramm2003-consensus.23`):** `REPORT.md` read verbatim — solves `crossing/nested` and solves `crossing/crossing` parameterized by deletions **plus** minimum arcs whose removal makes either input nested. **Explicitly states:** *"The deletion-only classification for two crossing inputs remains open."* (Also independently confirms via their own PR/literature search that no earlier complete answer exists.)
  - **PR `#721` (`open`, updated `2026-12-13T14:47Z`):** stacked partial extension — proves $O^*(2.3146^K)$ **only** when each bipartite incidence component of viable pairs has a side of max degree $\le 2$. **Explicitly states:** *"The unrestricted two-crossing case remains open."*
  - **PR `#1100` (`closed`, unmerged, `2026-12-07`):** Rivas–Eddy / 2-run binary arc-complete parse on the first input; does NOT handle general `crossing, crossing`.
  - **PR `#1245` (`open`, updated `2026-12-13T14:57Z`):** `gramm2003-consensus.26` ladder patterns — orthogonal.
- **`facebookresearch/atlas-lean#3386` (merged `2026-11-23`):** formalizes classic Evans (*CPM* 1999) `NP`-completeness statement (`theorem_wanted`).
- **Quadrini et al. (`PMC9382659`, 2021):** $O(nm)$ restricted RNA structural pattern matching (APS variant with no arcs deleted if last paired nucleotide is inside substructure), not dual-deletion `LAPCS(crossing, crossing)`.
- **Blum et al. (`arXiv:1702.00318` / `ac-tr-20-003.pdf`, 2020):** ILP / evolutionary / max-clique solvers, no `FPT` algorithm.

## Honest Coverage Gaps (re-check at Gate 3)

- **`vltanh/phylogenetics-open-questions` is actively publishing `LAPCS` PRs (last updated `2026-12-13T14:57Z`)** — must be re-swept immediately before Gate 3 and added to `watch/WATCHLIST.md`.
- CrossRef API returned `429`; OpenAlex returned `cited_by_count=4` for *WG 2010* before hitting shared-IP daily quota `429` on `filter=cites:`.
- DBLP API returned `500`/empty HTML (Anubis challenge; not bypassed).
- S2 returned `429` on *FPT School 2014* (`CorpusId:32197426`) citers and S2 keyword searches.
- `gh api search/issues` hit rate limit on trailing `repo:1337isnot1337/solved-conjectures` & `repo:open-goat/pequalnp-proofs` issue queries (`1337` snapshot = `0`, `open-goat` `code_search = 0`).
- Also note: Marx–Schlotter *WG 2010* full PDF (`marx-schlotter-wg2010.pdf` / `annot_seq.pdf`) and Ildikó Schlotter's 2010 thesis were checked via snippets, not full PDF download.
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
