# Gate 3 Final Novelty Receipt — `bfn-tr96-044-rooted-product-search`

- **Checked UTC:** `2026-12-12T01:36:00Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior disproofs of additive $O(1)$ tightness of $w(P_1 \times P_2) \le w(P_1) + w(P_2)$ for rooted posets/trees across all checked sources)
- **Exact Statement:** Yosi Ben-Asher, Eitan Farchi & Ilan Newman (`ECCC TR96-044`, 1996, §5 Claim 5.1 & §6 Open Problem 3 p. 10; Rev. 1 `1997-03-20` §6 Open Problem 4 p. 13; *SIAM J. Comput.* 28(6):2090–2102, 1999, `doi:10.1137/S009753979731858X`): explicit rooted trees $T_k$ with $w(T_k) = k^2 + 3k + 3$ and $w(T_k \times T_k) \le 2w(T_k) - (k + 1)$ (gap $\ge k + 1 = \Omega(\sqrt{w(T_k)}) \to \infty$; concrete witnesses $T_1$ gap $\ge 2$ on 21 nodes, $T_2$ gap $\ge 3$ on 404 nodes).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 452 files across `watch/snapshots/`):**
   - Terms: `"TR96-044" "9731858" "Ben-Asher" "Farchi" "Newman" "rooted poset" "edge ranking" "search in trees" "Cartesian product" "2610.12438"` -> `0` relevant hits (unrelated `Erdos806`, `WilfArchive`, `NewmanConfluence`, `2612.00866` metric dimension, `2612.00350` Bermond, sibling `lachish-newman-tr05-152`). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"TR96-044" "9731858" "Ben-Asher" "rooted poset" "search in trees"` -> first two empty `{}`; last three return unrelated entries (`IIS-O-1267` Splay Trees, `4cdd2225dccb` bond-poset, etc.). **0 collisions.**
3. **ECCC Live Primary Page & 2026 Index:**
   - `https://eccc.weizmann.ac.il/report/1996/044/`: confirmed unchanged (`Revision #1, 20th March 1997`).
   - `watch/snapshots/eccc/*` (369 reports through `TR26-370`): regex `ben-asher|farchi|tr96-044|31858|rooted poset|search in trees` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'all:"poset" AND all:"search" AND (all:"Cartesian product" OR all:"product of" OR all:"rooted product")'` -> `5` total results; top hits unrelated (`2608.14434v1` Kelly–Trotter poset *dimension*, `2311.06033v4` cluster-algebra $F$-polynomials). **0 collisions.**
5. **Citation Counts & Closing Gate 2 Gaps:**
   - ***SICOMP* 1999 (`doi:10.1137/S009753979731858X`):** `CR=44`, `OC=46` (unchanged since Gate 2, which resolved all `2018+` & keyword-matched OC citers + `arXiv:2610.12438` glued product `T ⊙ T`). `OA`/`S2` endpoints returned HTTP `429`.
   - **`LIPIcs.STACS.2025.29` (DROPS checked directly):** *Noisy (Binary) Searching: Simple, Fast and Correct* — unrelated.
   - **`LIPIcs.MFCS.2017.20` (DROPS checked directly):** *Binary Search in Graphs Revisited* — unrelated.
   - **`Dereniowski (2008)` (`10.1016/j.dam.2008.03.007`, OA PDF snippet on `mostwiedzy.pl`):** $O(\log n / \log\log n)$-approx algorithm for general poset search via edge ranking — orthogonal.
6. **Live GitHub Search (`gh search code`):**
   - `'"TR96-044" "product"'`, `'"S009753979731858X" "product"'`, `'"Ben-Asher" "Farchi" "product"'` -> `0` hits.
7. **Web Search (`google_search`, 4 queries):**
   - `"searching in posets" "Cartesian product" OR "product poset" "queries"`
   - `"10.1016/j.dam.2008.03.007" "product" OR "poset" OR "Ben-Asher"`
   - `"10.1016/j.tcs.2006.10.027" "product" OR "tight" OR "Ben-Asher"`
   - `"w(P_1" OR "w(P1" "w(P2)" "poset" OR "trees"`
   - Result: **0 prior disproofs.**

## Uncovered Gaps

- `OA cites:W322156364` and `S2` `/citations` returned HTTP `429` (`~33` non-OC citers beyond Gate 2's `46` OC entries remain unlisted).
- Paywalled `Cheng–Chen–Yin (2007)` (`10.1016/j.tcs.2006.10.027`, division poset) was not read in full (title/search hits show distinct problem).
- Note `AUDIT.md` PASS (`0` blocking, `0` math minor defects); remember `TARGET.md` should replace its stale screening verdict block when flipping to `audited`/`reported`.
