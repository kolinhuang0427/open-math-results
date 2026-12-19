# Independent Check Report — `muehlenthaler-1507.02805-subdegeneracy` (`check-2`)

- **Timestamp (UTC):** `2026-12-12T23:54Z`
- **Checker:** `check-2` (Flash, independent and blind to finder's `verify.py` until after writing & running `notes/check-check-2.py`)
- **Verdict:** **PASS** (primary source verbatim verified, blind independent exact verifier `PASS` with 0 failures, finder's `verify.py` `PASS`)
- **Gate 2 & Triage status:** `notes/novelty-gate2.md` **PASS** (`gate-1`, #132); Triage L15 **PASS** (#128)

## 1. Primary-Source Verification (Verbatim)

- **Source:** `tools/.arxiv_cache/eprint/1507.02805/` (`arXiv:1507.02805v1`, Jul 10, 2015 / `PATAT 2014` pp. 330–346).
- **Verbatim checks:**
  - `03_connectedness.tex` L303–306 (`\eqref{eq:orderingcondition}`): matches `TARGET.md` L14–17 verbatim.
  - `03_connectedness.tex` L318–323 (Definition 3, `\eqref{eq:subdegeneracy}`): matches `TARGET.md` L20–25 verbatim.
  - `03_connectedness.tex` L337–338, `01_introduction.tex` L85–87, `05_conclusion.tex` L10–11: all three open-problem quotes match `TARGET.md` L30–37 verbatim.
  - `02_background.tex` L19–20 (Definition 1): conflict graphs are simple undirected graphs (`conflicts \subseteq {{u, v} | u, v \in E}`).
  - `03_connectedness.tex` L440–510: confirms Algorithm 2 (`VertexElimination`) and the exact two-step post-processing heuristic (moving the longest independent prefix `v_1, ..., v_p` before `F`).
- **Full statement (`CHARTER.md` L15):** `PROOF.md` settles the exact computational complexity of determining `subdeg(F, G)` (and computing an optimal witness `sigma* in S'`) in exact `O(|V| + |E|)` time for every finite simple graph `G` and every `F subseteq V`, with complete edge-case coverage (`F = empty`, `F = V`, independent `Fbar`, disconnected graphs, vertices with `N_G(v) cap F = empty`).

## 2. Independent Zero-Float Exact Verification (`notes/check-check-2.py`)

Written blind to `verify.py` (pure `int`, `set`, `list` arithmetic; zero floats anywhere):
- **Exhaustive `n = 0..4`:** ALL `1,099` labeled `(G, F)` pairs verified against full `n!` permutation brute force over `S'`, full `2^{|Fbar|}` subset brute force for `mu(F, G)`, independent doubly-linked bucket-queue `O(n + m)` algorithm (checking `sigma* in S'`, `max pred == ans`, exact largest independent prefix `R_p`, `min_deg` increment bound `<= n + m`), `H_k` characterization for every `k = 0..n`, and `subdeg <= lambda` (with equality at `F = empty`): **0 failures**.
- **Random `n = 5` (`600` cases) & `n = 6` (`150` cases):** Verified against full `n!` permutation brute force, full subset brute force, `5x` random tie-break invariance per instance, and boundary `H_{sd-1}` / `H_{sd}` checks: **0 failures**.
- **Separation example (`PROOF.md` L95) & edge cases (`n=0`, `n=1`, `K_5` variants):** `lambda = 4`, `subdeg = mu = bucket_queue = 2`: **0 failures**.
- **Large stress tests (`40` graphs, `n = 80..220`: sparse/dense random, disconnected mixed components, regular circulants maximizing ties, dense `F`-hub bipartite + sparse `Fbar`):** Verified against independent `H_k` core characterization, `3x` random tie-break invariance, and `min_deg` increment bound `<= n + m`: **0 failures**.

## 3. Finder's `verify.py` Comparison

Ran `.venv/bin/python targets/muehlenthaler-1507.02805-subdegeneracy/verify.py` separately after our blind check passed:
- `PASS exhaustive n=1..4: 1098 (G, F) pairs`
- `PASS random n=5 vs brute force: 8000 (G, F) pairs`
- `PASS random n=6 vs brute force: 1200 (G, F) pairs`
- `PASS tie-breaking invariance n=7..10: 4800 runs`
- `PASS large stress test n=200: 50 graphs (incl. 10 strict subdeg < lambda)`
- `ALL CHECKS PASS`
