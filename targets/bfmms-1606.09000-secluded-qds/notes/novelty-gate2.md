# Gate 2 Novelty Receipt — `bfmms-1606.09000-secluded-qds`

- **Timestamp (UTC):** `2026-12-13T09:37Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `W[1]`-hardness / `FPT` resolutions of `Small p-Secluded q-Dominating Set` with `2p > q` parameterized by `ell` found across `origin/main` & `RESULTS.md`, `hexagonmath` [`3,605`], `isitsolved`, `novelty_grep.py`, live arXiv `1606.09000v5`, `CR` `9`/`OC` `12`/ALL **`7` S2 citers** of *Disc. Opt.* 2018 `10.1016/j.disopt.2018.05.002`, `2` high-risk HTML scans [`2603.22818` Mar 2026, `2502.06048` Feb 2025], `gh api search/code`, and web search!)
- **Exact statement checked:** René van Bevern, Till Fluschnik, George B. Mertzios, Hendrik Molter, Manuel Sorge, & Ondřej Suchý, *The parameterized complexity of finding secluded solutions to some classical optimization problems on graphs*, `arXiv:1606.09000v5` / *IPEC 2016* / *Discrete Optim.* **30**:20–40 (2018, `doi:10.1016/j.disopt.2018.05.002`), Table 1 (`L317`) & `sec:summary`: **`Small p-Secluded q-Dominating Set` parameterized by `ell` is `W[1]`-hard for every fixed pair `1 <= p < q`** (in particular all `2p > q`, starting at `p = 2, q = 3`, ruling out `FPT` unless `FPT = W[1]`). *(`W[1]`-membership, `XP` status, and other Table 1 `?` cells explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`09:35Z`), `novelty_grep.py` (`306` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,605` works):** `0` relevant hits (unrelated `dominating`/`Fluschnik` entries only).
2. **Citation Tracking (`10.1016/j.disopt.2018.05.002`):**
   - `CR DO18`: **`9`**, `OC DO18`: **`12`**, `S2 DO18`: **`7` works** — ALL 7 titles inspected!
   - **Full-text HTML scanned (`2` highest-risk arXiv citers + `1606.09000v5`):**
     - **`2603.22818` (March 2026, *On the Complexity of Secluded Path Problems*):** `q-dominat: 0, p-secluded: 0`.
     - **`2502.06048` (Feb 2025, *A Parameterized Study of Secluded Structures in Directed Graphs*):** `q-dominat: 0, p-secluded: 0, 2p>q: 0`.
   - Remaining 5 S2 titles (`2610.27289` Cluster Editing, *K-Secluded Vertex Sets for Fuzzy Graph Partitioning*, `2309.11366` `F`-Free Subgraphs, `2206.09884` `k`-Secluded Trees, *temporal clique enumeration* 2020): none touch `q-Dominating Set`.
3. **GitHub Code Search (`gh api search/code`, `09:35Z`):** `"1606.09000"` (`9`, weekly arXiv/speech/cow-dataset noise), `"p-Secluded" "q-Dominating"` (`0`), `repo:open-goat/pequalnp-proofs "1606.09000"` (`0`).
4. **Web Search (`google_search`, `09:35Z`):** `"1606.09000" OR "secluded" "q-Dominating" OR "p-secluded" "W[1]-hard" OR "FPT"`, `"secluded" "dominating set" "open neighborhood" "W[1]" OR "FPT" 2018..2026`, `"2502.06048" OR "10.1016/j.disopt.2018.05.002" "dominating"` -> `0` prior resolutions (`Jour_secluded.pdf` confirms `2p > q` was only known `FPT` by `k` / `k + ell`, not `ell` alone!).

## Coverage Gaps (re-check at Gate 3)
- Elsevier-paywalled *Disc. Opt.* **30**:20–40 final PDF (vs. verbatim `arXiv:1606.09000v5` & author `Jour_secluded.pdf` snippet) and the 5 remaining `OC` citers beyond `S2`'s `7` were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
