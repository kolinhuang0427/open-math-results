# Gate 3 Novelty Receipt — `kp-1504.08120-edge-22-partization`

- **Timestamp (UTC):** `2026-12-13T10:29Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `W[1]`-hardness / `FPT` resolutions of `Edge (2, 2)-Partization` found across all refreshed local/live sources after blind Pro audit PASS `#816`)
- **Exact statement checked:** Sudeshna Kolay & Fahad Panolan, *Parameterized Algorithms for Deletion to `(r, l)`-graphs*, `arXiv:1504.08120v1` / *FSTTCS 2015* (LIPIcs **45**:420–433, `doi:10.4230/LIPIcs.FSTTCS.2015.420`), `abGraphs.tex` L235 & `intro.tex` L102: **`Edge (2, 2)-Partization` parameterized by `k` is `W[1]`-hard on `(2, 2)`-split graphs, and under `ETH` admits no `f(k) |V|^{o(sqrt(k))}` algorithm** (matching the `c^k n^{4 sqrt(k) + O(1)}` `XP` bound; complete dichotomy for all `r, l >= 0`). *(`W`-hierarchy membership & polynomial-kernel questions at `intro.tex` L101 explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T10:01Z–10:29Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `10:28Z`):** `0` relevant hits in `origin/main:targets/` or `origin/main:RESULTS.md` (`Kolay` matched only `Nikolay` / `Nikolayevsky` substrings).
2. **Fresh Watch Sweeps (`#768`, `#770`, `#778` — `09:57Z–10:02Z`; `10:25Z` sweeps in progress):** `0` collisions across `30/31` repos, `3,605` `hexagonmath` works, `2,083` `WATCHLIST.md` URLs (`kp-attack` Sweep 299 GH issues/PRs `0/0`).
3. **Live arXiv API (`10:28Z`):** `1504.08120v1` (`2015-04-30T08:45:19Z`) remains latest version.
4. **Citation graph refresh (`10:28Z`):** `OC FSTTCS15` = **`2`**, `S2 FSTTCS15` = **`19`** (all unchanged; ALL `19` titles + **`3/3` HTML scans** [`1512.04200`, `1504.05515`, `2403.04263`] verified `0/0` in Gate 2!).
5. **GitHub Code Search (`gh api search/code`, `10:01Z–10:28Z`):** `"10.4230/LIPIcs.FSTTCS.2015.420"` (`2`, `.bib` files only), `"Edge (2,2)-Partization" OR "Edge (2, 2)-Partization"` (`0`), `repo:open-goat/pequalnp-proofs "1504.08120"` (`0`).
6. **Web Search (`google_search`, `10:01Z`):** Clean (`0` prior resolutions; Kolay's alphaXiv profile still lists `Edge (2,2)-Partization` as open).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `CR` not queried for LIPIcs DOI (covered via `OC` `2` and `S2` `19`); Sudeshna Kolay's 2016 HBNI thesis (*Parameterized Complexity of Graph Partitioning and Geometric Covering*) and *SWAT 2016* proceedings were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
