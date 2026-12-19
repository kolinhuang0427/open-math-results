# Independent Verification Report (`check2b`): `targets/woeginger-1212.2236-wsp-theta2p/`

**Verdict: `PASS` (0 blocking defects, 0 math defects, 0 editorial defects)**

- **Timestamp (UTC):** `2026-12-12T06:40Z`
- **Checker:** `check2b` (Flash), independent from-scratch verification without importing `verify.py`.
- **Target:** Exact **$\Theta_2^p$-completeness** of **Wonderfully Stable Partition Existence (`WSPE`)** in enemy-oriented hedonic games (Woeginger `arXiv:1212.2236v1` / *SOFSEM 2013* LNCS 7741 pp. 33–50, §4 **Open Problem 4.7 (`open:graph.2`, `**`)**, 14 yrs open).
- **Commands executed (both exit `0`, zero warnings, AST `FLOATS: []`, `DIVS: []`, zero cross-imports):**
  - `.venv/bin/python -B -W error -u targets/woeginger-1212.2236-wsp-theta2p/verify.py`
  - `.venv/bin/python -B -W error -u targets/woeginger-1212.2236-wsp-theta2p/notes/check-2-verify.py`

---

## 1. Verbatim Primary-Source & Scope Check (`tools/.arxiv_cache/eprint/1212.2236/main.tex`)

- **`main.tex` `L507–514`:** Enemy-oriented hedonic games reduce to undirected mutual-friendship graphs `G` where every coalition in a core-stable partition induces a clique. Matches `PROOF.md` l. 11 verbatim.
- **`main.tex` `L579–590`:** `ω_G(v)` = largest clique containing `v`; wonderfully stable partition puts every `v` in a coalition (clique) of size `ω_G(v)`; `Open Problem 4.7` (`open:graph.2`, `**`): *"Pinpoint the computational complexity of deciding whether a given undirected graph has a wonderfully stable partition."* Matches `TARGET.md` ll. 15–17 and `PROOF.md` ll. 7–9 verbatim.
- **`main.tex` `L593–601`:** Woeginger's `Θ_2^p = P^{NP[log]}` upper bound sketch (binary search on `∑_{v} ω_G(v)` + one `NP` clique-partition query) matches `PROOF.md` Proposition 1 verbatim.
- **Scope (`CHARTER.md` L15):** Exact `Θ_2^p`-completeness under deterministic poly-time many-one reductions (`≤_m^p`) completely settles Open Problem 4.7; Open Problems 4.6 (`SCSE`), 4.3, and 5.3 are explicitly disclaimed (`PROOF.md` §5).

---

## 2. Line-by-Line Proof Audit & Independent Verification (`notes/check-2-verify.py`)

Every single lemma, step, edge case, and quantifier audited line-by-line (zero gaps found):
- **Proposition 1 (`WSPE ∈ Θ_2^p`):** `n = 0` YES; `n ≥ 1` gives `S*(G) = ∑_v ω_G(v) ∈ {n, ..., n^2}`; `L_sum` and `L_part` both in `NP` (`O(n^3)` verification); `∑_{C ∈ Π} |C|^2 = ∑_{v ∈ V} |Π(v)| ≤ S*(G)` with equality iff `∀v, |Π(v)| = ω_G(v)`; `⌈log_2(n^2 - n + 1)⌉` adaptive queries to `L_sum` + `1` to `L_part` (or `2(n^2 - n + 1)` parallel queries).
- **Lemma 1 (`H_2(G_0)` on `6n` vertices, `n ≥ 2`):** Symmetric, irreflexive simple graph; every clique `C` assigns at most one color `c(u)` per `u ∈ V_0` (`≤ 2` vertices per `u`), giving a proper `3`-coloring of `G_0[U(C)]`. Hence `ω(H_2(G_0)) ≤ 2n` always; `G_0 ∉ 3-COL ⇒ |U(C)| ≤ n - 1 ⇒ ω(H_2(G_0)) ≤ 2n - 2`; `G_0 ∈ 3-COL ⇒` `3` cyclic-shift cliques `C_0, C_1, C_2` of size `2n` partition `V(H_2(G_0))`, forcing `ω_{H_2(G_0)}(x) = 2n` for every `x`.
- **Lemma 2 (`Eq(G_1, G_2)` on `6nk(k+1)` vertices, `n = max(|V(G_1)|, |V(G_2)|, 2)`, `k = 2n - 1 ≥ 3`):**
  - Exact vertex count verified: `N + N(k-1) + (k-1)(N + N(k-1)) + Nk = Nk(k+1) = 6nk(k+1)`.
  - Exact closed-neighborhood classification of all `5` vertex types (`P_i`, `Q_{i,j}`, `b_{i,0}`, `b_{i,j}`, `v_i`, `w_{i,j}`): `ω_G = k` always on all sockets & bridges; `k + 1` on core when `3`-col, else `k` with unique `k`-clique `{v_i} ∪ P_i` / `{w_{i,j}} ∪ Q_{i,j}`.
  - All `4` truth combinations exact: `(F, F)` and `(T, T)` admit explicit WSP partitions (checked vertex sums `Nk(k+1)`); `(T, F)` forces `b_{1,0} ∈ {b_{1,0}} ∪ P_1 ⇒ b_{1,1} ∈ {b_{1,1}} ∪ Q_{1,1}` clashing with `w_{1,1} ∈ {w_{1,1}} ∪ Q_{1,1}` on nonempty `Q_{1,1}`; `(F, T)` symmetric on nonempty `P_1`. (Uses `k ≥ 3` so `b_{1,1}` exists and `k - 1 ≥ 2` so `P_1, Q_{1,1}` are nonempty!)
- **Corollary 1 (`coDP`-hardness, `NP`-hardness, `coNP`-hardness):** `(p ↔ (p ∧ q)) ≡ (¬p ∨ q)` gives `Eq(A, A ⊔ B) ∈ WSPE ⇔ (A ∉ 3-COL ∨ B ∈ 3-COL)`.
- **Theorem 1 (`Θ_2^p`-completeness):** Self-contained reduction from any `L ∈ P^{NP[log]}` (`T = 2^q = poly(|z|)`). Verified Lex-Max Transcript Claim (`P_r(z) = 1 ⇔ r ≤ r*`, including `q = 0` empty-conjunction case), `l = 0` fallback (`P_3 ∉ WSPE`), uniform fixed `NP` language `L_P = {(z, r) : P_r(z) = 1}`, Cook–Levin + Karp monotonicity `1^s 0^{2m-s}`, parity telescoping `s ≡ a_{r*} (mod 2)`, disjoint-union `WSPE` factorization, and `m = 1` / `m ≥ 2` parity chain (`s` odd `⇔` all biconditionals & endpoints hold).

Output of `notes/check-2-verify.py` (exit `0`, AST `FLOATS: [] DIVS: []`, zero cross-imports):
- **`check_lemma1`:** All `64` labeled `n = 4` graphs + explicit structural check on every maximal clique (`unique color per u`, `|C| ≤ 2|U(C)|`, proper `3`-coloring of `G_0[U(C)]`) + `C_5`, `K_5 - e`, `W_5` (`K_4`-free `4`-chromatic wheel!), `Prism_6`.
- **`check_lemma2_and_eq_w5`:** Direct closed-neighborhood Step 1 verification on `8` `Eq` graphs (incl. asymmetric `K_1` vs `K_3, K_4` and `K_4`-free `4`-chromatic `W_5` in `Eq(W_5, C_5)` / `Eq(W_5, K_4)`) + `6/6` opaque Z3 exact-cover `WSPE` verifications (`n=4` all `4` combos + asymmetric `K_1` vs `K_3, K_4`).
- **`check_codp_and_parity_and_oracle`:** `3` literal opaque `coDP` graphs (`Eq(K_1, K_1⊔K_1)`, `Eq(K_1, K_1⊔K_4)`, `Eq(K_4, K_4⊔K_1)`), ALL `8` literal full-graph parity chains (`m=1, s=0..2`; `m=2, s=0..4`), `l=0` fallback `P_3`, exhaustive adaptive oracle trees for `q = 0, 1, 2` (`138` runs) + `32` structured `q = 3` trees.
- **`check_prop1_upper`:** `n = 0`, all `64` `n = 4` graphs, `P_1..P_5`, `C_5` exact agreement with opaque `WSPE`.

**Recommendation:** Ready for blind Pro adversarial audit once `@watch2b` clears Gate 2!
