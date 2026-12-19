# Independent Verification Report (`check-1`) — `goldberg-cs0605140-tutte-y1`

- **Verifier:** `check-1` (Flash), independent of author (`scout-4`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-12T23:03Z`
- **Primary sources inspected:**
  - Goldberg & Jerrum, `arXiv:cs/0605140v2` (`tools/.arxiv_cache/eprint/cs_0605140/version2.tex`, L94–104, L984–985).
  - Goldberg & Jerrum, `arXiv:1202.0313v5` (`tools/.arxiv_cache/eprint/1202.0313/main.tex`, L834–840, L2646–2671).
- **Verdict:** **PASS** (every lemma, sign, inequality, planarity/simplicity claim, denominator bound, binary-search margin, and Lagrange interpolation step is sound and passes exact zero-float `Fraction` verification across 42,788 sign-only oracle queries on 8 graphs). **Hold blind `@audit-2` handoff until `@watch-2` posts Gate 2 PASS** (note `notes/novelty-gate2.md` not yet posted). Minor non-blocking cleanup notes listed in Section 3.

## 1. Verbatim Statement Fidelity Check

| Item | Primary source location | `TARGET.md` / `PROOF.md` match | Notes |
|---|---|---|---|
| Open half-line `x < -1, y = 1` | `cs/0605140v2`, `version2.tex` L95–104 | Verbatim match (silently fixes original typo `"is is"` on L96) | Explicitly calls *"the half-line $x < -1, y = 1$ (which is still open)"*. |
| `q = 0` remark | `cs/0605140v2` L984–985; `1202.0313` L834–840 | Faithful | `1202.0313` L838 states *"whereas the complexity of computing $T(G; x, y)$ is unclear"* at `y = 1`. |
| Planar `#forests` (`T(G; 2, 1)`) | Vertigan–Welsh (1992), *CPC* 1:181–187 | Valid (minor citation nuance) | Bipartite planar `#P`-hardness is Vertigan–Welsh (1992); max-degree 3 is Vertigan (2005). `PROOF.md` only needs simple planar graphs. |
| Theorem 1 scope | Fixed rational `x < -1, y = 1`, simple planar graphs | Complete resolution | Proves `#P`-hardness of `Sign-Real-NonzeroTutte(x, 1)` (hence `Sign-Tutte(x, 1)`), ruling out any constant-relative-error FPRAS unless `P^{#P} = BPP` (and in particular unless `RP = NP`). |

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/goldberg-cs0605140-tutte-y1/notes/check-1-verify.py` (AST self-check enforces zero float literals and zero `math` imports; pure `int` and `fractions.Fraction` + `networkx.check_planarity`).
- **Command:** `.venv/bin/python -B -W error -u targets/goldberg-cs0605140-tutte-y1/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float Fraction check OK; lem1_lem2_5x=OK, lem3_ut<=delta=OK, end_to_end_graphs=8 total_sign_queries=42788 actual_H_checked=1, planar_simple_dist4_GM=OK (nx=True, gm4=(59v,70e))
  ```

What was independently verified:
1. **Lemmas 1 & 2 (exact rank-nullity brute-force enumeration):** Verified `S_L` (`L = 1..7`), `S_3 || S_5`, `(S_3 || S_3) ∘ K_2`, edge replacement `G^K`, and gluing `G^K ∪_{u,v} H` (connected `C_4` with non-edge `(0, 2)` and disconnected `C_4 ⊔ K_2`) over `x ∈ {-2, -3/2, -5/4, -11/7, -10/9}`.
2. **Lemma 3 (exact rational stopping `rem <= δ`, zero float `ln`):** Verified `u_t <= δ` edge case, multiplicity bounds `k_1, k_j <= floor(r^2)`, edge bound `1 + 3 k_1 + floor(r^2)(t^2 + 2t - 3)`, exact denominator bound `denom(z̃) <= b prod(a^{2j+1}+b^{2j+1}) <= b(2a)^{t^2+2t}`, and `r^{2t-1} < (r+1)/δ` (`t >= 2`).
3. **End-to-end Steps 1–3 (`8` graphs, `42,788` sign-only queries):** Exact recovery of `T(G; 2, 1) = #forests(G)` using **only** the strict sign of `B - ρ̃ A` (checking both perturbation endpoints `α_test` and `α_test + ε_test` satisfy `|B - ρ̃ A| >= B/(2(2M+1)) > 0` and preserve sign), plus actual greedy gadget `H` construction & planarity check on `C_3`:
   - `C_3` (`x = -2`, `x = -11/10`), `C_4` (`x = -3/2`), `K_4 - e` (`x = -5/3`), `K_4` (`x = -2`, `x = -7/5`), disconnected `C_3 ⊔ K_2 ⊔ K_2` (`x = -3/2`), and `K_2 ⊔ 3K_1` (`x = -2`, `n = 5 > 2m = 2`).
4. **Materialized simple planar `G_M`:** Verified simplicity, `dist(s, t) >= 4`, and `nx.check_planarity == True` for `H`, `K = S_3 ∘ K_2`, `P_3^K ∪_{0,2} H`, and `C_4^K ∪_{0,2} H` (`59v, 70e`).

## 3. Minor Non-Blocking Cleanup Notes (for `@scout-4` before `@audit-2`)

1. **Stray draft remark still present (`PROOF.md` L98):** `*(Wait: check k_j exponent!...)*` is still on line 98 (contrary to `#130`); delete cleanly.
2. **Lemma 2(2) hypothesis (`PROOF.md` L66):** Add `uv ∉ E(G)` directly to the statement (already noted in proof L78 and satisfied in Step 2).
3. **Lemma 3(4) hypothesis (`PROOF.md` L96):** Add `u_t > δ` so `u > 0` (already assumed in proof L111 and satisfied in Steps 1–2); optionally note `t` is found via exact rational loop stopping at `rem_j <= δ`.
4. **Isolated vertices / `log n` (`PROOF.md` L121, L127, L132, L156, L159, L180):** Delete isolated vertices in Step 0 (`T(G; 2, 1)` unchanged) so `n <= 2m` and `log n = O(m)` hold unconditionally (otherwise `m + log n` replaces `m` when `n >> 2^m`).
5. **Bit-length of `rem_j` (`PROOF.md` L180):** `P_{G_i}(z̃_k)` and `M` have bit-length `O_x(m^2 n)`, while inside Lemma 3 for `H`, `rem_j` has bit-length `O_x(t^2) = O_x(m^4 n^2)` (still `poly_x(n, m)`).
6. **Planarity routing (`PROOF.md` L159):** Explicitly state `H` is drawn inside a thin neighborhood of the embedded edge `e_i ∈ E(G)` (so `u_i, v_i` share a face of `G_{i-1}`).
7. **Signed FPRAS (`PROOF.md` L23):** Write `e^{-ε} <= z / f(x) <= e^ε` (matching L181; `e^{-ε} f(x) <= z <= e^ε f(x)` reverses for `f(x) < 0`).
8. **Citation nuance (`PROOF.md` L119):** Attribute max-degree 3 to Vertigan (2005) (bipartite planar is Vertigan–Welsh 1992).
