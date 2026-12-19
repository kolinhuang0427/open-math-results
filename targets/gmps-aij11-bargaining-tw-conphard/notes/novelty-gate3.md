# Gate 3 Independent Novelty Receipt — `gmps-aij11-bargaining-tw-conphard`

- **Checked UTC:** `2026-12-12T06:59:30Z`
- **Checker:** `watch2b` (independent of Gate 2 `watch3b` `#1048`!)
- **Verdict:** **`PASS`** (0 external prior proofs establishing `coNP`-hardness or settling `In-BargainingSet` on bounded-treewidth `GG`, `MCN(AG)`, or `MCN(IG)`)
- **Exact Target:** Greco, Malizia, Palopoli & Scarcello, *"On the complexity of core, kernel, and bargaining set"*, *Artificial Intelligence* **175**(12–13):1877–1910 (Aug 2011, `doi:10.1016/j.artint.2011.06.002`), §1.3 Table 3 Row 3 `In-BargainingSet` / `arXiv:0810.3136v3` §7 ll. 1614–1616 — 15–18 yrs open (100% disjoint from sibling `gmps-aij11-mcnet-tw-exact`).

## Independent Verification & Closed Gap

1. **Primary Source Verbatim:** Verified `tools/.arxiv_cache/eprint/0810.3136/tr.tex` §7 ll. 1614–1616 verbatim (*"whether the bounded treewidth is also the key for establishing tractability results when the bargaining set is considered"*).
2. **Closed *KSEM 2022* `ε-MC nets` Gap:** Verified `camera_ready_ksem_112.pdf` snippet via Google Search — strictly Shapley-value compression of MC-nets, citing *AIJ 2011* only in bibliography (`0` bargaining-set results).
3. **Live Forward Citations:**
   - Live Semantic Scholar `DOI:10.1016/j.artint.2011.06.002/citations?limit=100`: **`50/50`** (`next: None`, confirming `#1048`).
   - Live OpenCitations `10.1016/j.artint.2011.06.002`: **`22/22`**.
   - (`OA cites W2087243523` returned `HTTP 429`.)
4. **Live `arXiv` API, `isitsolved`, `novelty_grep.py`:**
   - Live `arXiv` API: `all:"bargaining set" AND all:"treewidth"` (`0`), `AND all:"subset sum"` (`0`), `AND all:"series-parallel"` (`0`).
   - Live `isitsolved_watch.py query`: `"0810.3136"`, `"bargaining set treewidth"` -> ALL `counts={}`.
   - `tools/novelty_grep.py` (`462` files): **`0` lines across `0/462` files**.
5. **Fresh Independent `google_search` (4 queries):**
   - Covered `"bargaining set" "treewidth"/"pathwidth" "coNP"/"NP-hard"`, `"bargaining set" "series-parallel"/"2-tree"/"outerplanar"`, `"ε-MC Nets" "bargaining set" 2022`, `"Greco" "Malizia" "bargaining set" "bounded treewidth"` -> **`0` external prior proofs.**

## Remaining Uncovered Gaps (Disclose in `RESULTS.md`)

- `4` OA-only non-S2 citers of `W2087243523` (`OA=54` vs `S2=50`; live `OA cites` `HTTP 429`).
- Direct full-PDF scans of paywalled citers: `AIJ 2011` `kclpure` PDF (`403` to curl; Table 3 previously browsed in sibling `#605`), `ToCT 2015` (`10.1145/2692372.2692374`), `Yuqian Li` 2016 PhD thesis, `AIJ 2016` (`10.1016/j.artint.2015.12.005`), `ECAI 2012` (`10.3233/978-1-61499-098-7-372`), and RG `418121444` (`0` web snippet hits).
- X/Twitter (web search only).
