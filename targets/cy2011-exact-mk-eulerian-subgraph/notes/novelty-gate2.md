# Gate 2 Novelty Receipt — `cy2011-exact-mk-eulerian-subgraph`

- **Timestamp (UTC):** `2026-12-13T16:17Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1267`/`#1269`: **ZERO prior `FPT` algorithms or `W[1]`-hardness proofs for exact `(m - k)`-edge Eulerian Subgraph [spanning or non-spanning] or exact-`k` `CPCE({ed})` / `CDBE({ed})`** found across `10.1016/j.jda.2011.03.004` [`CR=21, OC=22, S2=25`, ALL `25/25` titles inspected!], `S2 ARXIV:1409.4935` [`13/13`], **`3/3` full-text arXiv HTML scans [`1409.4935` `89 KB`, `2304.02091` `288 KB`, `1105.0598` `58 KB` -> `0/0/0`]**, untruncated `origin/main` & `RESULTS.md`, `novelty_grep.py` [`0/383`], `hexagonmath` [`3,687`, `0`], `isitsolved`, **zero-429 live GH checks incl. ALL `9/9` issues & `2/2` RSS XMLs**, and web search!)
- **Exact statement checked:** Leizhen Cai & Boting Yang, *Parameterized complexity of even/odd subgraph problems*, *J. Discrete Algorithms* **9**(3):231–240 (2011, `doi:10.1016/j.jda.2011.03.004`); restated verbatim in Crespelle–Drange–Fomin–Golovach, *Comput. Sci. Rev.* **48**:100556 (2023, `doi:10.1016/j.cosrev.2023.100556`), `arXiv:2001.06867v2` (`anonymization-degrees.tex` L127–133): **exact `(m - k)`-edge spanning Eulerian subgraph (undirected & directed) and exact-`k` deletion `CPCE({ed})` & `CDBE({ed})` are solvable deterministically in `2^{O(k)} (n + m)^{O(1)}` time** (even on multigraphs with self-loops). *(Non-spanning variant allowing isolated vertices in `G - S` explicitly excluded.)*

## Sources & Exact Queries Run

1. **Untruncated `origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `16:14Z`):** **`0`** relevant (`volkov-2508.15655` is binary Eulerian DFAs).
2. **Snapshots & Feeds (`16:14Z–16:16Z`):** `novelty_grep.py` (`0/383`), `isitsolved_watch.py` (`0` relevant), `hexagonmath/works.json` (`3,687` works: `0`).
3. **Exhaustive Citation Tracking (`16:14Z`):**
   - `10.1016/j.jda.2011.03.004` (*JDA* 2011): `CR=21, OC=22, S2=25` — **ALL `25/25` S2 titles inspected** (`0` resolving exact `m - k`, spanning or non-spanning; `2025` `2304.02091` is *at most `k`* only, `2020` `2001.06867` restates open!).
   - `S2 ARXIV:1409.4935`: **`13/13`** titles inspected (`0` exact `m - k`).
   - **Full-text HTML scanned (`3` highest-risk papers — `435 KB` total):** `1409.4935` (`89 KB`), `2304.02091` (`288 KB`, *Determinantal Sieving* *TheoretiCS* Oct 2, 2025), `1105.0598` (`58 KB`, Cygan et al. *FOCS 2011*) -> **`0 / 0 / 0`** hits for exact `m - k` / `CPCE` / `CDBE`.
4. **Live GitHub Code & Issue/PR Searches (`16:15Z–16:16Z`, ALL `200 OK`, ZERO `429`!):**
   - `repo:open-goat/pequalnp-proofs "Eulerian" "subgraph"`: **`0`**!
   - `"Eulerian Subgraph" "m - k" is:issue` (**`9/9` inspected**: Berge–Fulkerson, `1107.1052`, Gillibert, Bouchet, ArXiv_MathNT x2, Erdős–Gyárfás, Campion Loth, `erdos-306` — 100% noise!); `is:pr`: **`0`**!
   - `"exact" "Eulerian subgraph" "FPT"`: `10` (both `ehijano/rss_fetch` XMLs inspected directly -> `2510.08192` Bouchet 6-flow & `2602.15220` `(semi) S-Eulerian`, unrelated!).
   - `"Cai" "Yang" "2011" "Eulerian" "exact"`: `1,516` (top 5: `pwc`, `dblp_vocab`, `3DGS`, author-disambig, `arxiv_meta` noise).
5. **Web Search (`google_search`, `16:14Z`):** 4 queries covering `Eulerian subgraph m-k FPT`, `Finding Even Subgraphs Even Faster`, `Cai Yang even/odd subgraph exact`, `Determinantal Sieving` -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- `S2 ARXIV:2304.02091` hit transient `429` at `16:14Z` (paper itself HTML-scanned `288 KB -> 0` hits).
- Elsevier-paywalled *JDA* **9** & *CSR* **48** PDFs (vs. `2001.06867v2`), non-arXiv theses among the `25` *JDA 2011* citers (e.g., *2011 Parameterized Complexity of Eulerian Deletion Problems*, *2013 Parameterized Counting and Randomization*, *2014 Parameterized complexity of connected even/odd subgraph problems*), remaining non-top-5 hits of `1,516`, `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
