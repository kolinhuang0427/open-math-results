# Gate 1 Check — `kupferman-mfcs2016.62-eulerian-lang` (`check-1`)

**Verdict: PASS** *(all three complexity closures and proofs are completely sound; zero defects, zero blocking or substantive nits)*

## 1. Files & Primary Source Verified
- `TARGET.md` (41 lines), `PROOF.md` (179 lines), and `verify.py` (573 lines) exist; no `CONTESTED.md`.
- Local dedup clean (`targets/*kupferman*` contains only distinct `kupferman-stacs2011.615-bounded-env-expspace`; `INDEX.md`/`RESULTS.md` have 0 hits for `eulerian lang` / `mfcs2016.62`).
- Primary source fetched cleanly (`scratch/kupf16/paper.pdf`, `LIPIcs.MFCS.2016.62.pdf`, 15 pp., CC-BY):
  - `§2.1` (p. 62:4): labeled directed graphs (parallel edges/loops allowed; simple = neither), `EP`, `Theorem 1`.
  - `§8` (p. 62:13): `Theorems 15 & 16` verbatim match with `TARGET.md:19-23` (note Theorem 17 remains explicitly out of scope).

## 2. Line-by-Line Proof Audit — SOUND
- **Theorem B (`EL(G') ∩ EL(G) ≠ ∅` is `NP`-complete):** `NP`-hardness from Theorem 16; `NP` membership checks `|E| = |E'|` (handling `|E| = 0` via Theorem 1), guesses edge permutations `P, P'`, and checks contiguity and `l(e_t) = l'(e'_t)` in polynomial time.
- **Theorem A (`EL(G') ⊆ EL(G)` and `L ⊆ EL(G)` are `Π_2^p`-complete):**
  - Normalization: `r, n, m ≥ 1`, distinct literal occurrences `Λ` (`|Λ| = 3m`), `d_j = max(|Λ^+(y_j)|, |Λ^-(y_j)|, 1)`, `d'_i = max(|Λ^+(x_i)|, |Λ^-(x_i)|, 1)`, `N_c = ∑ d_j + ∑ d'_i - m ≥ m/2 > 0`.
  - `G'` and `L_Φ`: `outdeg(w_0) - indeg(w_0) = 1`, `indeg(w_end) - outdeg(w_end) = 1`, all other vertices balanced, connected; self-loop pairs at `z_j` must be traversed before leaving via the unique outgoing `f_j`-edge (`d_j ≥ 1`), so `EL(G') = L_Φ`. Acyclic DFA has exact vertex count `|E(G')| + r + 1` (4-vertex diamond per `z_j`); `R_Φ` is finite (star-free) and linear-size.
  - `G` edge counts, degree balance, connectivity: `|E_core| = 4r + 6∑ d_j + 6∑ d'_i + 7m + 1 = P + N_rem`, `2|E_core|` cleanup `r`-edges, `|E(G)| = 3|E_core| = 3P + 3N_rem = P + |S_clean| = |w(y)|`. Exact degree balance (`out(s_1)-in(s_1)=1`, `in(H)-out(H)=1`, `0` elsewhere) and strong connectivity via `H`. Linear size `O(r + n + m)`.
  - `(⇐)` Satisfying `x` yields length-`P` core prefix `s_1 = ν_0 → ... → ν_P = H` (`e_P = d_m`), followed by `(r r)^P` from `{(r_{e_{t+1}}^{in}, r_{e_t}^{out})}` (with `r_start` at `t=0`), followed by 3-edge cycles `γ_e = (r_e^{in}, e, r_e^{out})` for `e ∈ E_rem` in the exact order of `S_clean` (exact label multiplicities verified).
  - `(⇒)` No `r` in the first `P` letters forces a core-only prefix from `s_1`; `u_j(y_j)` forces Branch `y_j` of `y_j`; each `s'_i` selects a branch `x_i ∈ {0, 1}` (since `Λ^+(v), Λ^-(v)` partition `Λ`, every `v_{j,σ,t}` / `v'_{i,σ,t}` has a unique outgoing `f_j` / `f'_i` edge); at each clause `p_k`, `g c g d_k` traverses an unused `e_{λ_k}` (unique outgoing `g` from `v_{λ_k}`, unique outgoing `d_k` from `q_k`), so `λ_k` is true under `(x, y)`.
  - Simple-graph transform `σ ↦ σ#` eliminates all loops and parallel edges while keeping exact EP bijections and polynomial size (`h(R_Φ)` remains star-free, acyclic DFA size `O(|E(G')|)`).

## 3. Clean-Room & `verify.py` Verification
- **Clean-room verifier** (`scratch/check_kupf16.py`, zero floats, written before reading `verify.py`), run with `.venv/bin/python -B -W error -u`:
  - Exit `0`, `CLEANROOM_KUPF16_ALL_OK` (`true1 |V|=26 |E|=111`, `false1 |V|=32 |E|=129`, `true2 |V|=29 |E|=123`, minimal `r=n=m=1` `min1 |V|=18 |E|=72`, verifying strong connectivity, full witness EPs, prefix-DFS exact match with QBF truth values, and strict simplicity under `σ ↦ σ#`).
- **Finder's `verify.py`** (`lines=573`):
  - AST audit: `imports=['itertools', "collections:['Counter', 'defaultdict', 'deque']"]`, `floats=[]`, `float_calls=[]`, `divs=[]`, `fdivs=[]`.
  - Run `.venv/bin/python -B -W error -u targets/kupferman-mfcs2016.62-eulerian-lang/verify.py`: exit `0`, `ALL_CHECKS_PASSED` (`5` QBF instances incl. `true_r1_n1_m2`, `false_r1_n1_m2`, `true_r2_n1_m3`, `false_r2_n2_m3`, `true_r1_n2_m4`, exact `EL(G') = L_Φ`, full EPs, prefix-DFS, `σ ↦ σ#`, and `THEOREM_16B_WITNESS_PAIR_OK`).

## 4. Residuals (Gate 2/3)
- Awaiting `watch-3` Gate 2 note.
