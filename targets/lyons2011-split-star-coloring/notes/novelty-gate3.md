# Gate 3 Novelty Receipt — `lyons2011-split-star-coloring`

- **Timestamp (UTC):** `2026-12-13T15:13Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `NP`-completeness or `P`-time resolutions of general `Star Colouring` [`k = ω(G)` part of input] on split graphs or `2P_2`-free graphs found across ALL refreshed local/live sources — **including ALL `10/10` `S2 ARXIV:2008.09415` citers, `28/28` `Lyons 2011` citers, `JCSS 2025` `CR=0/OC=0`, live zero-429 GH code & issue checks, and direct inspection of `lefttosolve2#251417` + `reduction-zoo` + `open-problems-catalog`!** — after blind Pro v2 re-audit PASS `#1190`!)
- **Exact statement checked:** Andrew Lyons, *Acyclic and star colorings of cographs*, *Discrete Appl. Math.* **159**(16):1842–1850 (2011, `doi:10.1016/j.dam.2011.04.011`); Jan Bok, Nikola Jedličková, Barnaby Martin, Pascal Ochem, Daniël Paulusma, & Siani Smith, *Acyclic, star and injective colouring: A complexity picture for `H`-free graphs*, `arXiv:2008.09415v6` (rev. Jan 29, 2026) / *JCSS* (2025, `doi:10.1016/j.jcss.2025.103662`), Theorem 2(i) & Open Problem `\ref{o-split}`; `arXiv:2606.25168` (June 23, 2026): **general `Star Colouring` (with `k = ω(G)` part of the input) is `NP`-complete on simple connected unweighted split graphs** (and hence on `2P_2`-free graphs, completing the full `H`-free dichotomy of `2008.09415` Theorem 2(i)). *(`Acyclic Colouring` on `2P_2`-free graphs, fixed-`k` `Star k-Colouring`, and `Injective Colouring` explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T14:10Z–15:13Z`, live refresh `<1m` old)

1. **Untruncated `origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `15:11Z`):** **`0`** in `origin/main:targets/` and **`0`** in `origin/main:RESULTS.md`.
2. **Complete Citation Graph Refresh (`15:11Z–15:12Z`, ALL `200 OK`!):**
   - `CR Lyons11` (`10.1016/j.dam.2011.04.011`) = **`19`**, `OC` = **`23`**, `S2` = **`28`** (unchanged; ALL `28` titles inspected in G2).
   - `CR JCSS25` (`10.1016/j.jcss.2025.103662`) = **`0`**, `OC` = **`0`** (unchanged).
   - **`S2 ARXIV:2008.09415` = `10` (ALL `10/10` titles inspected!):** `2606.25168` (Jun 2026, fixed `k ∈ {4,5}` only), `2603.26214` (b-/fall-colourings), `2309.11212` (acyclic), `2309.11221` (HTML-scanned G2: rs-coloring), `2211.12887` & Part II (forbidden subgraph framework), `2309.04291` (bounded deg/regular), `2105.04588` (bounded diam partitioning), `2104.10593` (HTML-scanned G2: `L(1,1)` diam 3), `2008.12226` (`L(p,q)` edge-labelling) -> **`0` resolutions**!
   - `S2 ARXIV:2606.25168` = **`0`** (unchanged).
3. **Live GitHub Code & Issue/PR Checks (`14:28Z` & `15:11Z`, zero `429`!):**
   - `repo:open-goat/pequalnp-proofs "2008.09415"`: **`0`** (`#1141`).
   - `"2008.09415" is:issue` / `is:pr`: **`0 / 0`** (refreshed `15:11Z`!).
   - **`10m-u/open-problems-catalog` `Q4152`**: *"Classify Star Colouring with input k on 2P₂-free graphs."* -> **`Open`**.
   - **`reduction-zoo/line-graph-two-cut`**: `split-proper-star-colouring.md` -> **failed Gate 5 hold (`2026-09-16`, *"composable forcing missing"*)**.
   - **`lefttosolve2/open-math-agents#251417`** (Dec 11, 2026, directly inspected in G2 & `#1119`): proves **fixed-`k` Conjecture 3.14 of `2606.25168` only**, orthogonal to unbounded `k = ω(G)` `NP`-completeness!
   - `gcmgomes/Tese:capitulos/coloring.tex`: `0` hits for `star` + `split`.
4. **Watch Sweeps (`#1178`, `#1185`, `#1187` — `14:57Z–15:00Z`):** `watch-d-1` Sweep 309 (`31/31` OK), `watch-d-2` (`3,671` `hexagonmath` works), `watch-d-3` Sweep 23 (`1,973` `WATCHLIST.md` URLs): **`0` collisions**.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Paywalled *JCSS* 2025 / *DAM* 2011 final PDFs (vs. `2008.09415v6` rev. Jan 29, 2026), non-arXiv items among the `28` *Lyons 2011* citers, remaining non-top-5 items from the `13`/`12` GH code searches (bibs/open-problem catalogs), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
