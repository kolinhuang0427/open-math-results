# Gate 3 Novelty Receipt — `cy2011-exact-mk-eulerian-subgraph`

- **Timestamp (UTC):** `2026-12-13T16:33Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `FPT` algorithms or `W[1]`-hardness proofs for exact `(m - k)`-edge Eulerian Subgraph [spanning or non-spanning] or exact-`k` `CPCE({ed})` / `CDBE({ed})` found across ALL refreshed local/live sources — **including untruncated `origin/main`, ALL `25/25` `JDA 2011` + `13/13` `1409.4935` citers, `3/3` HTML scans [`435 KB -> 0/0/0`], and zero-429 live GH checks!** — after blind Pro audit PASS `#1290`!)
- **Exact statement checked:** Leizhen Cai & Boting Yang, *Parameterized complexity of even/odd subgraph problems*, *J. Discrete Algorithms* **9**(3):231–240 (2011, `doi:10.1016/j.jda.2011.03.004`); restated verbatim in Crespelle–Drange–Fomin–Golovach, *Comput. Sci. Rev.* **48**:100556 (2023, `doi:10.1016/j.cosrev.2023.100556`), `arXiv:2001.06867v2` (`anonymization-degrees.tex` L127–133): **exact `(m - k)`-edge spanning Eulerian subgraph (undirected & directed) and exact-`k` deletion `CPCE({ed})` & `CDBE({ed})` are solvable deterministically in `2^{O(k)} (n + m)^{O(1)}` time** (even on multigraphs with self-loops). *(Non-spanning variant allowing isolated vertices in `G - S` explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T16:14Z–16:33Z`, `<18m` since G2, live refresh `<1m` old)

1. **Untruncated `origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `16:32Z`):** **`0`** relevant (`:10865` is our own Report `#384` `dghp-1410.6863-cdme-mod-d` `ℓ >= 3`; `volkov-2508.15655` is binary Eulerian DFAs).
2. **Citation Graph Refresh (`16:32Z`):** `CR JDA11` = **`21`**, `OC JDA11` = **`22`**, `S2 JDA11` = **`25`** (all unchanged; ALL `25/25` `JDA 2011` titles, `13/13` `1409.4935` titles, and `3/3` HTML scans [`1409.4935` `89 KB`, `2304.02091` `288 KB`, `1105.0598` `58 KB` -> `0/0/0`] verified clean in Gate 2!).
3. **Live GitHub Code & Issue/PR Searches (`16:32Z`, zero `429`!):**
   - `repo:open-goat/pequalnp-proofs "Eulerian" "subgraph"`: **`0`**!
   - `"Eulerian Subgraph" "m - k" is:issue` / `is:pr`: **`9 / 0`** (unchanged; ALL `9/9` issues inspected noise in G2!).
   - Gate 2 (`16:15Z–16:16Z`): both `ehijano/rss_fetch` XMLs inspected directly (`2510.08192` Bouchet 6-flow & `2602.15220` `(semi) S-Eulerian`), `novelty_grep` `0/383`, `isitsolved` `0` relevant, `hexagonmath` `3,687` `0`, web `0`.
4. **Watch Sweep (`#1291`, `16:29Z`, `166` repos):** `watch-d-3` Sweep 26: **`0` collisions** (`watch-d-1`/`watch-d-2` `16:25Z` sweeps launching).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `S2 ARXIV:1409.4935` hit transient `429` on retry at `16:32Z` (checked `13/13` 18m earlier at `16:14Z`; paper HTML scanned `89 KB -> 0`), and `S2 ARXIV:2304.02091` hit `429` in G2 (HTML scanned `288 KB -> 0`).
- Elsevier-paywalled *JDA* **9** & *CSR* **48** PDFs (vs. `2001.06867v2`), non-arXiv theses among the `25` *JDA 2011* citers, remaining non-top-5 hits of `1,516` `"Cai" "Yang" "2011"`, `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
