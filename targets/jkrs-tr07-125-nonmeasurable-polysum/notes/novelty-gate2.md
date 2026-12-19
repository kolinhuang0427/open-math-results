# Gate 2 Novelty Receipt — `jkrs-tr07-125-nonmeasurable-polysum`

- **Checked UTC:** `2026-12-12T01:16:00Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior ZFC / Davies-type non-measurable disproofs of `TR07-125` Theorem 17 / §6 found across all checked sources)
- **Exact Target:** Juma, Kabanets, Rackoff & Shpilka (`ECCC TR07-125` Thm. 17 p. 12 & §6 p. 14; *Comput. Complex.* 18(1):59–79, 2009, `DOI:10.1007/s00037-009-0263-7`): disproof in pure `ZFC` collapsing `k >= 2^n` to `k = 1` non-adaptive query (via generalized Davies 1963 network-tree decomposition over `D = 3^n` Vandermonde hyperplanes).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 452 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "TR07-125" "0263-7" "Juma" "Rackoff" "non-measurable" "Davies" "polynomial summation" --max-per-file 5 --max-total 15`
   - Result: `0` relevant hits (unrelated Jason Davies peaceable queens, Davies 2022 triangle-free Ramsey, Davies–Marigliano).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"TR07-125"`, `"Juma Kabanets"`, `"non-measurable polynomial"` -> `0` relevant hits.
3. **Published Version & Citation Tracking (`DOI:10.1007/s00037-009-0263-7`):**
   - `OA W1205694693 c=13`, **`OC n=8` — ALL `8/8` OC citers resolved via Crossref:**
     - `2025-12` `10.1007/978-3-032-12290-2_2` (Baweja–Chiesa–Fedele, *Time-Space Trade-Offs for Sumcheck*).
     - `2024-06` `10.1145/3618260.3649698` (Gur–O'Connor–Spooner, *Perfect Zero-Knowledge PCPs for #P*).
     - `2023` `10.1007/978-3-031-30617-4_13` (Chen–Chiesa–Gur, *Proof-Carrying Data from Arithmetized Random Oracles*).
     - `2018/2022` `10.1109/focs.2018.00077` / `10.1145/3511100` (Chiesa–Forbes–Gur, *Spatial Isolation Implies Zero Knowledge*).
     - `2017` `10.1007/978-3-319-43669-2_10` (Kolokolova, *Complexity Barriers as Independence*).
     - `2016-12` `10.1145/2940323` (Hrubeš, *Multilinearization and VNP-Completeness*).
     - `2016-02` `10.1016/j.ipl.2015.08.004` (Mahajan–Saurabh–Tavenas, *VNP = VP in the multilinear world*).
   - **0 prior non-measurable / Davies / AC disproofs.**
4. **GitHub (`gh search code "TR07-125"`):** only *TOCT 2009* / `1802.09025v3` bibliography citations.
5. **Web Search (`google_search`, 3 queries):** `"Juma" "Kabanets" "Rackoff" "Shpilka" "non-measurable" OR "measurable" OR "axiom of choice"`, `"polynomial summation" "Davies" OR "non-measurable" OR "axiom of choice" "query"`, `"Roy O. Davies" OR "Davies 1963" "polynomial" OR "Vandermonde" OR "hyperplane" "countable"` -> `0` prior disproofs.

## Uncovered Gaps

- `5` non-OC citers of `W1205694693` (`OA=13` vs `OC=8`) not listed individually (check `OA cites:W1205694693` during Gate 3 if rate limit clears).
- Full text of paywalled `Kolokolova (2017)` (`10.1007/978-3-319-43669-2_10`) not read in full.
- X/Twitter not directly browsed (web search only).
