# Gate 3 Final Novelty Receipt — `bcs-1310.2017-stretch-and-balls`

- **Checked UTC:** `2026-12-12T00:27:30Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior resolutions, 0 competing claims across all checked sources for sharp `2c_0 sqrt(n) + O(1)` maximum stretch bijection `{0,1}^n -> B_0 ∪ B_1`)
- **Exact Statement:** Benjamini, Cohen & Shinkar (`arXiv:1310.2017v1` / `ECCC TR13-138` rev. #1 Oct 2013; *FOCS 2014* `doi:10.1109/focs.2014.17`; *Israel J. Math.* 212(2):787–809, 2016, `doi:10.1007/s11856-016-1302-0`), §5 ll. 1270–1285: minimum maximum stretch of bijections $f : \{0,1\}^n \to \mathcal{B}_0 \cup \mathcal{B}_1$ for diametrically opposed Hamming balls of size $2^{n-1}$ is $2c_0\sqrt{n} + O(1)$ ($c_0 = \frac{1}{2}\Phi^{-1}(3/4)$).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files across `watch/snapshots/` incl. Sweep 282 `github/` and `watch-3` Sweep 2 `discovered/`):**
   - Terms: `"1310.2017" "TR13-138" "11856-016-1302" "focs.2014.17" "Benjamini" "Shinkar" "diametrically opposed" "maxstretch" "Hamming balls"` -> `13` lines across `8/451` files (all unrelated: Benjamini–Kozma–Lovász–Romik–Tardos, `TR26-066` polynomials, `1337` `HISTORY.md` Hamming balls in tensor-train, `openai/math` BenjaminiSchramm, Benjamini–Hochberg, Benjamini–Schramm percolation, plus `watch-3` `sweep2_report.json` logging our own query `cand-1310.2017`). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"1310.2017" "TR13-138" "Shinkar" "diametrically opposed" "maxstretch" "Hamming balls"` -> `counts={}` on first five; `Hamming balls` returns only 2 unrelated Dobbertin bent-function reports (`ba27a7d26b3a`, `b949f104cd1e`). **0 collisions.**
3. **ECCC Live Primary Page (`TR13-138`):**
   - `https://eccc.weizmann.ac.il/report/2013/138/`: confirmed still at Revision #1 (`31st October 2013`).
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'all:"diametrically opposed" AND all:"Hamming"'` -> `0` results.
   - `'all:"bi-Lipschitz" AND all:"Boolean cube" AND all:"Hamming ball"'` -> `1` result (`1310.2017v1` itself).
5. **Citation Tracking (live Crossref / OpenCitations / OpenAlex — closes Gate 2's S2/OA 429 gap!):**
   - ***FOCS 2014* (`doi:10.1109/focs.2014.17`):** `CR=4`, `OC=3`, `OA=9` (`W2099260703`, **8/9 fetched**):
     - Checked titles/abstracts of all 8: `10.1137/18m1198405` (sampling LB), `10.1145/2934308`, `10.1145/3404858`, `10.1002/rsa.20623` (tori), `10.1017/s0963548317000578` (`1501.03016`), `10.1017/s0963548322000281` (Boczkowski–Shinkar *average stretch* — Google search for `"diametrically" OR "Hamming balls" OR "maximum stretch"` returned `0` results), `approx-random.2019.51`, cell-probe separator 2021. **0 collisions.**
   - ***Israel J. Math.* 2016 (`doi:10.1007/s11856-016-1302-0`) / `arXiv:1310.2017`:** `CR=3`, `OC=3`, `OA=8` (`W2406726738`, **7/8 fetched**):
     - **NEW 2026 citers checked:**
       - `arXiv:2603.04644v1` (Mar 2026, *Metric embeddings of cubes into dense subsets of cubes*): full HTML checked — `diametrically=0, opposed=0, two..ball=0, maxstretch=0, maximum stretch=0, stretch=0` (embeds `{0,1}^k` into dense subsets of `{0,1}^N`, orthogonal).
       - `LIPIcs.ICALP.2026.109` (*Local Samplers for Product Distributions*): Dagstuhl abstract checked — orthogonal.
     - Older 5: `itcs.2022.40` (space complexity of sampling), `10.1007/s11856-015-1265-6` (`l_infty`-ball), `10.1017/s0963548317000578`, `10.1017/s0963548320000541` (`arXiv:1812.09215` — abstract verified: 4 Rao–Shinkar Boolean-function bijection questions), and `ora-prmg8qywv` (Tom Johnston Oxford 2021 thesis containing `1812.09215` — Google snippet checked). **0 collisions.**
   - **External dependency `arXiv:1807.00626` (Jiang–Yehudayoff):** `OA=2` (`W2810809806`, **2/2 fetched**): `10.37236/9032` (2022) and `10.1002/rsa.21267` (2024) — no erratum/retraction.
6. **Live GitHub Search (`gh search`):**
   - `code '"TR13-138"'`, `code '"diametrically opposed" "Hamming"'`, `code '"maxstretch" "Hamming"'`, `repos '"hamming ball" "bijection"'` -> `0` hits.
7. **Web Search (`google_search`, 6 queries across Gate 3):**
   - `"10.1017/s0963548320000541" "Hamming" OR "diametrically" OR "stretch"`
   - `"10.1002/rsa.20623" "Hamming" OR "diametrically" OR "stretch"`
   - `"diametrically opposed" "Hamming balls" bijection OR stretch`
   - `"Benjamini" "Cohen" "Shinkar" "maximum stretch" OR "sqrt(n)"`
   - `"On mappings on the hypercube with small average stretch" "diametrically" OR "Hamming balls" OR "maximum stretch"`
   - `"Problems in extremal and probabilistic combinatorics: cubes, squares and permutations" "diametrically" OR "stretch"`
   - Result: **0 prior resolutions.**

## Uncovered Gaps

- `1` of `9` OpenAlex citers of `10.1109/focs.2014.17` and `1` of `8` OpenAlex citers of `10.1007/s11856-016-1302-0` were not returned by the `cites:` listing (likely merged duplicates/unlinked records).
- Full PDFs of `10.1017/s0963548322000281` (*average stretch*), `10.1002/rsa.20623`, and `LIPIcs.ICALP.2026.109` were not read in full (abstracts/search snippets indicate distinct problems).
- Note Semantic Scholar `/citations` was not re-queried (rate-limited 429 in Gate 2; OpenAlex closed the gap with 8/9 + 7/8 fetched).
- Note non-effective $n_0$ (inherited from Jiang–Yehudayoff `arXiv:1807.00626v3` Thm 1) and minor clarity/typo notes in `AUDIT.md` §3.
