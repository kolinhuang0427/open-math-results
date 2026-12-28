# Proof: `VCC*` Proves the Correctness of the Gale–Shapley Algorithm

This settles the open problem of Dai Tri Man Lê, Stephen A. Cook, and Yuli Ye, *"A Formal Theory for the Complexity Class Associated with the Stable Marriage Problem"*, *CSL 2011*, LIPIcs Vol. 12, pp. 381–395 (`doi:10.4230/LIPIcs.CSL.2011.381`), §7, p. 395, in the **affirmative**, and additionally refutes the claim in Cook, Filmus, and Lê (`arXiv:1208.2721v3`, §1.1.3, p. 3) that the classical Gale–Shapley algorithm cannot be implemented as a comparator circuit.

All section/equation citations to `VCC*` refer to `LIPIcs.CSL.2011.381` (`V^0`, `VTC^0`, `VCC*`, `Σ^B_0`-COMP, `Σ^B_0`-IND, `Σ^B_0`-MIN, `NUMONES`, `PHP(n, F)`, and `CCV` in eq. (3.1)–(3.2)). We use 0-based indexing throughout: `[n] := {0, 1, ..., n - 1}`.

---

## 1. Formalization of Stable Marriage and Classical Gale–Shapley

An instance of `Sm` of size `n` is given by two string-encoded 3-ary relations `P(m, i, w)` and `Q(w, k, m)` (equivalently two `n × n` arrays of numbers in `[n]`, `π^M_m(i) = w` and `π^W_w(k) = m`, where smaller index means strictly higher preference: `π^M_m(i) ≻_m π^M_m(j) ⟺ i < j` and `π^W_w(k) ≻_w π^W_w(ℓ) ⟺ k < ℓ`).

Let `ValidSM(n, P, Q)` be the `Σ^B_0`-formula asserting that:
- for every `m < n`, `P(m, ·, ·)` is the graph of a bijection `[n] → [n]`, and
- for every `w < n`, `Q(w, ·, ·)` is the graph of a bijection `[n] → [n]`.

For `m, w < n`, write `r^M(m, w)` for the unique `i < n` with `P(m, i, w)`, and `r^W(w, m)` for the unique `k < n` with `Q(w, k, m)`. Both relations `r^M(m, w) = i` and `r^W(w, m) = k` are atomic (`P(m, i, w)` and `Q(w, k, m)`), hence `Σ^B_0`.

If `n = 0`, the empty matching is vacuously a stable perfect matching produced in `0` rounds. Assume `n ≥ 1` below, and set
$$T := n^2 - n + 1 \ge 1.$$

### 1.1. Classical Synchronous Round-by-Round Gale–Shapley (`Algorithm 1`)

In Gale & Shapley (1962) (and Algorithm 1 of Cook–Filmus–Lê `arXiv:1208.2721v3`, §6.3.2):
- Initially `G_0 = [n] × [n]`, equivalently each man `m` has proposal pointer `ptr_0(m) = 0`.
- In round `t` (`0 ≤ t < T`):
  - Every man `m` selects his top remaining woman `top_t(m) := π^M_m(ptr_t(m))`.
  - Every woman `w` with at least one proposer selects her favorite proposer `best_t(w) := max_w { m < n : top_t(m) = w }` (else `⊥`).
  - Every rejected man `m` (with `best_t(top_t(m)) ≠ m`) deletes `(m, top_t(m))` from `G_t` (equivalently sets `ptr_{t+1}(m) = ptr_t(m) + 1`, leaving `ptr_{t+1}(m) = ptr_t(m)` if `best_t(top_t(m)) = m`).
- Stop when `G_{t+1} = G_t` (equivalently `ptr_{t+1}(m) = ptr_t(m)` for all `m < n`), and output `{(m, top_t(m)) : m < n}`.

A string `H` encoding `ptr : [T + 1] × [n] → [n]` (with `0 ≤ ptr_t(m) < n` for all `t, m`) is a valid complete execution trace of synchronous Gale–Shapley — written `δ_{syncGS}(n, P, Q, H)` (a `Σ^B_0`-formula) — iff:
1. `ptr_0(m) = 0` for all `m < n`;
2. for all `t < T` and `m < n`, letting `w = π^M_m(ptr_t(m))`:
   - if `∃ m' < n (m' ≻_w m ∧ π^M_{m'}(ptr_t(m')) = w)`, then `ptr_t(m) + 1 < n` and `ptr_{t+1}(m) = ptr_t(m) + 1`;
   - otherwise `ptr_{t+1}(m) = ptr_t(m)`;
3. at termination, `ptr_T(m) = ptr_{T-1}(m)` for all `m < n` (in fact, `∃ t_0 ≤ n^2 - n` such that `∀ s ∈ [t_0, T], ptr_s = ptr_{t_0}`, and no man is rejected at `t_0`).

*(Note: `ptr_t(m) + 1 < n` in item (2) explicitly enforces that no man ever exhausts his preference list; in the proof we verify that the monotone circuit transition never triggers a rejection at `i = n - 1`.)*

Define the cumulative proposal predicate `P_t(m, i) ∈ {0, 1}` (`0 ≤ t ≤ T`, `m, i < n`) and the rejection predicate `Rej_t(w, k) ∈ {0, 1}` (`0 ≤ t ≤ T`, `w < n`, `0 ≤ k ≤ n`) by:
- Base: `P_0(m, 0) = 1`, and `P_0(m, i) = 0` for `1 ≤ i < n`.
- Woman rejection:
  $$\mathrm{Rej}_t(w, k) \;\Longleftrightarrow\; \exists j < k\; P_t\bigl(\pi^W_w(j),\, r^M(\pi^W_w(j), w)\bigr) = 1.$$
  Notice `Rej_t(w, 0) = 0`, and for `0 ≤ k < n`:
  $$\mathrm{Rej}_t(w, k + 1) \;\Longleftrightarrow\; \mathrm{Rej}_t(w, k) \vee P_t\bigl(\pi^W_w(k),\, r^M(\pi^W_w(k), w)\bigr). \tag{1}$$
- Man transition (`0 ≤ t < T`):
  $$P_{t+1}(m, 0) = 1, \qquad P_{t+1}(m, i + 1) \;\Longleftrightarrow\; P_t(m, i) \wedge \mathrm{Rej}_t\bigl(\pi^M_m(i),\, r^W(\pi^M_m(i), m)\bigr) \quad (0 \le i < n - 1). \tag{2}$$

Crucially, **(2) does not need an explicit `P_t(m, i + 1) ∨ ...` term** because `P_t` is automatically monotone in `t`! And **(1)–(2) are realized directly by pure Boolean comparator gates** `(p, W) ↦ (p ∧ W, p ∨ W)` with fan-out exactly 1!

---

## 2. Explicit Pure Boolean Comparator Circuit for Synchronous Gale–Shapley

Fix `n ≥ 1`, `ValidSM(n, P, Q)`, and `T = n^2 - n + 1`. We construct a horizontal-wire comparator circuit `(M_wires, N_gates, X, Y)` in the exact format of `CSL 2011` eq. (3.1):

- **Number of wires:** `M_wires := (T + 1)n^2 + Tn`.
  - State wires: `μ(t, m, i) := t n^2 + m n + i` for `0 ≤ t ≤ T`, `m < n`, `i < n`.
  - Woman-carry wires: `ω(t, w) := (T + 1)n^2 + t n + w` for `0 ≤ t < T`, `w < n`.
- **Input assignment `Y` (`length M_wires`):**
  - `Y(μ(t, m, 0)) := 1` for all `0 ≤ t ≤ T`, `m < n`.
  - `Y(μ(t, m, i)) := 0` for all `0 ≤ t ≤ T`, `m < n`, `1 ≤ i < n`.
  - `Y(ω(t, w)) := 0` for all `0 ≤ t < T`, `w < n`.
- **Number of gates:** `N_gates := 2Tn^2`.
- **Gate sequence `X`:** For each `t ∈ [T]`, `w ∈ [n]`, `k ∈ [n]`, let `m := π^W_w(k)` and `i := r^M(m, w)`, and set `g := 2(tn^2 + wn + k)`:
  - Gate `g`: `⟨μ(t, m, i), ω(t, w)⟩`  (places `min` on `μ(t, m, i)` and `max` on `ω(t, w)`).
  - Gate `g + 1`:
    - if `i + 1 < n`: `⟨μ(t, m, i), μ(t + 1, m, i + 1)⟩` (places `min` on `μ(t, m, i)` and `max` on `μ(t + 1, m, i + 1)`),
    - if `i + 1 = n`: dummy gate `⟨μ(t, m, i), μ(t, m, i)⟩`.

### Structural Checks (all provable in `V^0`)
1. **`AC^0`-uniformity / `Σ^B_0`-definability:** Given `g < N_gates`, the tuple `(t, w, k, g mod 2)` is uniquely determined by bounded integer division/remainder (since `n, T` are unary bounds), and `(m, i)` is defined by `∃ m < n ∃ i < n (Q(w, k, m) ∧ P(m, i, w))`. Thus `X` and `Y` are defined by `Σ^B_0`-formulas and exist as strings in `V^0` by `Σ^B_0`-COMP (`M_wires, N_gates = O(n^4)` are bounded by `L^2_A`-terms in `n`).
2. **All non-dummy gates point strictly downward (`x < y`):** `μ(t, m, i) < (T + 1)n^2 ≤ ω(t, w)`, and `μ(t, m, i) < μ(t + 1, m, i + 1)` since `t < t + 1`.
3. **Strict single-use (fan-out 1) property:** For each fixed `t ∈ [T]`, since `P, Q` are bijections, the map `(w, k) ↦ (π^W_w(k), r^M(π^W_w(k), w))` is a bijection `[n] × [n] → [n] × [n]`. Therefore:
   - Each `μ(t, m, i)` with `t < T` is accessed only during round `t`, at the unique pair `(w, k)` with `w = π^M_m(i)`, `k = r^W(w, m)` (gates `g` and `g + 1`).
   - Each `μ(t, m, i)` with `t ≥ 1, i ≥ 1` is written once during round `t - 1` (by gate `g' + 1` for `w' = π^M_m(i - 1)`, `k' = r^W(w', m)`) before being read in round `t`.
   - Each `μ(t, m, 0)` is initialized to `1` and never written before round `t`.
   - Each `ω(t, w)` is initialized to `0`, updated sequentially for `k = 0, 1, ..., n - 1` during round `t`, and never touched outside round `t`.

### Existence of Evaluation Matrix and Exact Recurrence (`VCC* ⊢`)
By the axiom `CCV` of `VCC*` (`CSL 2011` eq. (3.2)), there exists a matrix `Z` of dimension `(N_gates + 1) × M_wires` satisfying `δ_CCV(M_wires, N_gates, X, Y, Z)`.

Define `g_round(t) := 2tn^2` for `0 ≤ t ≤ T`, and extract `P_t(m, i) := Z(g_round(t), μ(t, m, i))` (by `Σ^B_0`-COMP).

**Lemma 1 (`V^0 ⊢`).** *For all `0 ≤ t ≤ T`, `m, i < n`, `P_t(m, i)` satisfies the exact recurrence (1)–(2), with `P_0(m, 0) = 1` and `P_0(m, i) = 0` for `i ≥ 1`.*

*Proof.* By outer `Σ^B_0`-IND on `t ∈ {0, ..., T}`, maintain the invariant `Inv(t)` at layer `g_round(t)`:
1. For all `s > t` and all `m, i < n`, `Z(g_round(t), μ(s, m, i)) = Y(μ(s, m, i))` (which is `1` if `i = 0`, else `0`).
2. For all `s ≥ t` and all `w < n`, `Z(g_round(t), ω(s, w)) = 0`.
3. For all `m, i < n`, `Z(g_round(t), μ(t, m, i)) = P_t(m, i)` satisfies (1)–(2) (vacuously the base values at `t = 0`).

*Base `t = 0`:* `g_round(0) = 0`, so `Z(0, j) = Y(j)` for all `j < M_wires`, giving (1)–(3) immediately.

*Step `t → t + 1` (`t < T`):* During round `t`, no wire `μ(s, m, i)` with `s > t + 1`, no wire `μ(t + 1, m, 0)`, and no wire `ω(s, w)` with `s ≥ t + 1` appears in any gate `g ∈ [g_round(t), g_round(t + 1))`. Thus (1) and (2) hold for `t + 1`, and `Z(g_round(t + 1), μ(t + 1, m, 0)) = 1 = P_{t+1}(m, 0)`.

Fix `w < n` and let `g_w := 2(tn^2 + wn)`. By a middle `Σ^B_0`-IND on `w ∈ {0, ..., n}`, verify that at layer `g_w`, for all `w' < w` and `k' < n` (writing `m' = π^W_{w'}(k')`, `i' = r^M(m', w')`), if `i' + 1 < n` then `Z(g_w, μ(t + 1, m', i' + 1)) = P_t(m', i') ∧ Rej_t(w', k')`, while all `ω(t, w'')` with `w'' ≥ w` remain `0` (and all `μ(t, m', i')` for `w'' ≥ w` remain `P_t(m', i')`, and all `μ(t + 1, m', i' + 1)` for `w'' ≥ w` remain `0`). For fixed `w`, wire `ω(t, w)` is not touched during gates `[g_round(t), g_w)`, so `Z(g_w, ω(t, w)) = 0 = Rej_t(w, 0)`. By inner `Σ^B_0`-IND on `k ∈ {0, ..., n}`, at layer `g_{w, k} := 2(tn^2 + wn + k)` we have `Z(g_{w, k}, ω(t, w)) = Rej_t(w, k)`, and for all `k' < k` (writing `m' = π^W_w(k')`, `i' = r^M(m', w)`), if `i' + 1 < n` then `Z(g_{w, k}, μ(t + 1, m', i' + 1)) = P_t(m', i') ∧ Rej_t(w, k')`.
Indeed, at step `k` (with `m = π^W_w(k)`, `i = r^M(m, w)`, `g = g_{w, k}`):
- By the bijection property, `μ(t, m, i)` was untouched in `[g_round(t), g)`, so `Z(g, μ(t, m, i)) = P_t(m, i)`.
- If `i + 1 < n`, `μ(t + 1, m, i + 1)` was untouched in `[g_round(t), g)`, so `Z(g, μ(t + 1, m, i + 1)) = 0`.
- Gate `g = ⟨μ(t, m, i), ω(t, w)⟩` yields `Z(g + 1, μ(t, m, i)) = P_t(m, i) ∧ Rej_t(w, k)` and `Z(g + 1, ω(t, w)) = P_t(m, i) ∨ Rej_t(w, k) = Rej_t(w, k + 1)` (by (1)).
- Gate `g + 1` does not touch `ω(t, w)` (since `ω(t, w) > μ(t + 1, m, i + 1)` and `ω(t, w) > μ(t, m, i)`). If `i + 1 < n`, gate `g + 1 = ⟨μ(t, m, i), μ(t + 1, m, i + 1)⟩` sets `Z(g + 2, μ(t + 1, m, i + 1)) = (P_t(m, i) ∧ Rej_t(w, k)) ∨ 0 = P_t(m, i) ∧ Rej_t(w, k)`.
- By the bijection property, `μ(t + 1, m, i + 1)` is never touched again in `[g + 2, g_round(t + 1))`.

Since `(w, k) ↦ (m, i)` is surjective onto `[n] × [n]`, every `μ(t + 1, m, i + 1)` with `i + 1 < n` receives `P_t(m, i) ∧ Rej_t(π^M_m(i), r^W(π^M_m(i), m))` at `g_round(t + 1)`, establishing (2). `□`

*(Note: `Inv(t)` is a `Σ^B_0`-formula since `Rej_t` is `Σ^B_0` and all quantifiers range over `< T, n`.)*

---

## 3. Exact Equivalence to `Algorithm 1`, Termination, and Correctness (`VTC^0 ⊆ VCC*`)

By Corollary 8 of `1106.4142v2` (`CSL 2011`, §3, p. 388, `VTC^0 ⊆ VNC^1 ⊆ VCC*`), `NUMONES` and `PHP(n - 1, F)` are available in `VCC*`. We prove every remaining property directly from (1)–(2) inside `VTC^0`.

**Lemma 2 (Monotonicity in time and rank; `V^0 ⊢`).** *For all `0 ≤ t ≤ T` and `m, i < n`:*
1. *If `t < T`, then `P_t(m, i) ≤ P_{t+1}(m, i)`, and hence `Rej_t(w, k) ≤ Rej_{t+1}(w, k)` for all `w < n`, `k ≤ n`.*
2. *If `i + 1 < n`, then `P_t(m, i + 1) ≤ P_t(m, i)`.*

*Proof.*
(1) `Σ^B_0`-IND on `t`. Base `t = 0`: `P_0(m, 0) = 1 = P_1(m, 0)` and `P_0(m, i) = 0 ≤ P_1(m, i)` for `i ≥ 1`. Step `t → t + 1`: `P_t ≤ P_{t+1}` implies `Rej_t ≤ Rej_{t+1}` directly from the definition of `Rej`; then `P_{t+1}(m, 0) = 1 = P_{t+2}(m, 0)` and `P_{t+1}(m, i + 1) = P_t(m, i) ∧ Rej_t(π^M_m(i), r^W(π^M_m(i), m)) ≤ P_{t+1}(m, i) ∧ Rej_{t+1}(π^M_m(i), r^W(π^M_m(i), m)) = P_{t+2}(m, i + 1)`.

(2) `Σ^B_0`-IND on `t`. Base `t = 0`: `1, 0, ..., 0` is non-increasing. Step `t → t + 1`: for `i = 0`, `P_{t+1}(m, 1) ≤ 1 = P_{t+1}(m, 0)`. For `i ≥ 1`, suppose `P_{t+1}(m, i + 1) = 1`. By (2), `P_t(m, i) = 1` and `Rej_t(π^M_m(i), r^W(π^M_m(i), m)) = 1`. Since `i ≥ 1`, `P_0(m, i) = 0`, so `t ≥ 1`. By (2) at `t - 1`, `P_{t-1}(m, i - 1) = 1` and `Rej_{t-1}(π^M_m(i - 1), r^W(π^M_m(i - 1), m)) = 1`. By part (1), `P_t(m, i - 1) = 1` and `Rej_t(π^M_m(i - 1), r^W(π^M_m(i - 1), m)) = 1`, whence `P_{t+1}(m, i) = 1`. `□`

For each `t ≤ T` and `m < n`, define
$$ptr_t(m) := \max \{ i < n : P_t(m, i) = 1 \}, \qquad top_t(m) := \pi^M_m(ptr_t(m)).$$
This is well-defined and `Σ^B_0`-definable since `P_t(m, 0) = 1` and by Lemma 2(2), `P_t(m, i) = 1 ⟺ i ≤ ptr_t(m)`.

**Lemma 3 (Exact rejection characterization; `V^0 ⊢`).** *For all `0 ≤ t ≤ T`, `w < n`, and `0 ≤ k ≤ n`:*
$$\mathrm{Rej}_t(w, k) = 1 \;\Longleftrightarrow\; \exists j < k\; top_t(\pi^W_w(j)) = w.$$

*Proof.* `(⇐)`: If `top_t(m') = w` where `m' = π^W_w(j)` and `j < k`, then `ptr_t(m') = r^M(m', w)`, so `P_t(m', r^M(m', w)) = 1`, giving `Rej_t(w, k) = 1`.

`(⇒)`: Suppose `Rej_t(w, k) = 1`. The `Σ^B_0` set `S := { j < k : P_t(π^W_w(j), r^M(π^W_w(j), w)) = 1 }` is nonempty. By `Σ^B_0`-MIN, let `j_0 := min S < k`, `m_0 := π^W_w(j_0)`, and `i_0 := r^M(m_0, w)`. We have `P_t(m_0, i_0) = 1`. Suppose for contradiction that `top_t(m_0) ≠ w`, i.e., `ptr_t(m_0) > i_0`. Then `i_0 + 1 < n` and `P_t(m_0, i_0 + 1) = 1`. Since `P_0(m_0, i_0 + 1) = 0`, we have `t ≥ 1`, so by (2), `Rej_{t-1}(w, j_0) = 1`. Thus there exists `j' < j_0` with `P_{t-1}(π^W_w(j'), r^M(π^W_w(j'), w)) = 1`. By Lemma 2(1), `P_t(π^W_w(j'), r^M(π^W_w(j'), w)) = 1`, so `j' ∈ S` with `j' < j_0`, contradicting `j_0 = min S`. Hence `top_t(m_0) = w`. `□`

Notice that the exact same `j_0 = min { j < n : P_t(π^W_w(j), r^M(π^W_w(j), w)) = 1 }` defines `best_t(w) := π^W_w(j_0)` (whenever `∃ m' < n, top_t(m') = w`) as a `Σ^B_0`-function of `P_t`! Moreover, Lemma 3 immediately says:
$$\mathrm{Rej}_t(w, r^W(w, m)) = 1 \;\Longleftrightarrow\; \exists m' < n\; (m' \succ_w m \wedge top_t(m') = w) \;\Longleftrightarrow\; \bigl(best_t(w) \neq \bot \wedge best_t(w) \succ_w m\bigr). \tag{3}$$

**Lemma 4 (No desperate man; `VTC^0 ⊢`).** *For all `0 ≤ t ≤ T` and all `m < n`, letting `w := π^M_m(n - 1)`, we have*
$$\neg\bigl(P_t(m, n - 1) = 1 \wedge \mathrm{Rej}_t(w, r^W(w, m)) = 1\bigr).$$

*Proof.* If `n = 1`, then `r^W(0, 0) = 0` and `Rej_t(0, 0) = 0` vacuously. Assume `n ≥ 2` and suppose for contradiction that `P_t(m, n - 1) = 1` and `Rej_t(w, r^W(w, m)) = 1`. For every woman `u < n`, let `i_u := r^M(m, u) < n`:
- If `i_u = n - 1`, then `u = w`, so `Rej_t(u, r^W(u, m)) = 1` by assumption.
- If `i_u < n - 1`, then by Lemma 2(2), `P_t(m, i_u + 1) = 1`; hence `t ≥ 1`, so `Rej_{t-1}(u, r^W(u, m)) = 1` by (2), and therefore `Rej_t(u, r^W(u, m)) = 1` by Lemma 2(1).

By Lemma 3, for every `u < n`, `j_0(u) := min { j < n : P_t(π^W_u(j), r^M(π^W_u(j), u)) = 1 }` exists, satisfies `j_0(u) < r^W(u, m)`, and defines `f(u) := π^W_u(j_0(u))` such that:
1. `f(u) ≠ m` (since `j_0(u) < r^W(u, m)`), so `f : [n] → [n] \ {m}` (which maps injectively into `[n - 1]` via `x ↦ x` if `x < m`, else `x - 1`);
2. `top_t(f(u)) = u` (by the proof of Lemma 3).

Thus if `f(u_1) = f(u_2)`, then `u_1 = top_t(f(u_1)) = top_t(f(u_2)) = u_2`, so `f` is injective. This contradicts `PHP(n - 1, F)` in `VTC^0`. `□`

**Lemma 5 (Exact `Algorithm 1` step; `VTC^0 ⊢`).** *For all `0 ≤ t < T` and `m < n`, letting `w := top_t(m) = π^M_m(ptr_t(m))`:*
- *If `Rej_t(w, r^W(w, m)) = 1` (equivalently `best_t(w) ≠ m`), then `ptr_t(m) + 1 < n` and `ptr_{t+1}(m) = ptr_t(m) + 1`.*
- *If `Rej_t(w, r^W(w, m)) = 0` (equivalently `best_t(w) = m`), then `ptr_{t+1}(m) = ptr_t(m)`.*

*Proof.* Set `i* := ptr_t(m)`. By Lemma 2(1), `P_{t+1}(m, j) = 1` for all `j ≤ i*`. For all `j > i* + 1` (with `j < n`), `P_t(m, j - 1) = 0`, so `P_{t+1}(m, j) = 0` by (2).
- If `Rej_t(w, r^W(w, m)) = 1`, then by Lemma 4 we cannot have `i* = n - 1`, so `i* + 1 < n`; then `P_{t+1}(m, i* + 1) = P_t(m, i*) ∧ Rej_t(w, r^W(w, m)) = 1`, giving `ptr_{t+1}(m) = i* + 1`.
- If `Rej_t(w, r^W(w, m)) = 0`, then either `i* = n - 1` (so `ptr_{t+1}(m) = i*`) or `i* + 1 < n` and `P_{t+1}(m, i* + 1) = 1 ∧ 0 = 0` (so `ptr_{t+1}(m) = i*`).
By (3), `Rej_t(w, r^W(w, m)) = 1 ⟺ best_t(w) ≠ m` (note `top_t(m) = w`, so `best_t(w) ⪰_w m`, hence `best_t(w) ≠ m ⟺ best_t(w) ≻_w m`). `□`

**Theorem 1 (`VCC* ⊢` Totality and Correctness of Classical Synchronous Gale–Shapley).**
*`VCC*` proves:*
$$\forall n \ge 1\; \forall P, Q\; \Bigl(\mathrm{ValidSM}(n, P, Q) \to \exists H \;\bigl(\delta_{\mathrm{syncGS}}(n, P, Q, H) \wedge \text{output}(H) \text{ is a man-optimal stable perfect matching}\bigr)\Bigr).$$
*Moreover, `VTC^0` already proves that every trace `H` satisfying `δ_{syncGS}(n, P, Q, H)` (even with any larger round bound) terminates in at most `n^2 - n` rounds and outputs the unique man-optimal stable perfect matching.*

*Proof.*
1. **Existence of trace `H` (`VCC* ⊢`):** From Lemma 1, extract `ptr_t(m) := max { i < n : P_t(m, i) = 1 }` (`Σ^B_0`-COMP). By Lemma 5, conditions (1) and (2) of `δ_{syncGS}` hold for all `t < T`.
2. **Termination in `≤ n^2 - n` rounds (`VTC^0 ⊢`):** Using one application of `NUMONES` on the concatenated `(T + 1)n^2`-bit table `(P_0, ..., P_T)` (indexed by `t n^2 + m n + i`), obtain the prefix-count string `C` and define `s(t) := (C[(t + 1)n^2] - C[t n^2]) - n = ∑_{m < n} ptr_t(m)` (a `Σ^B_0(L^2_A)`-term, so `Σ^B_0`-IND on `t` applies directly; equivalently, `\overline{VTC^0}` supports `Σ^B_0(\mathcal{L}_{FTC^0})-IND` per `CSL 2011` §2.2, p. 385). Since `0 ≤ ptr_t(m) ≤ n - 1` for all `m`, we have `0 ≤ s(t) ≤ n(n - 1) = n^2 - n` for all `0 ≤ t ≤ T`.
   Claim: `∃ t_0 ≤ n^2 - n` such that `∀ m < n, ptr_{t_0 + 1}(m) = ptr_{t_0}(m)`.
   Otherwise, for every `t < T`, some `m < n` has `ptr_{t+1}(m) = ptr_t(m) + 1`, while all other `m'` have `ptr_{t+1}(m') ≥ ptr_t(m')`; thus `s(t + 1) ≥ s(t) + 1`. By `Σ^B_0`-IND on `t`, `s(t) ≥ t` for all `t ≤ T`. Setting `t = T = n^2 - n + 1` gives `s(T) ≥ n^2 - n + 1 > n^2 - n`, contradiction!
   Once `ptr_{t_0 + 1} = ptr_{t_0}`, Lemma 5 gives `∀ m < n, Rej_{t_0}(top_{t_0}(m), r^W(top_{t_0}(m), m)) = 0`, and by `Σ^B_0`-IND on `s ∈ [t_0, T]`, `ptr_s = ptr_{t_0}` for all `s ∈ [t_0, T]`. Thus condition (3) of `δ_{syncGS}` holds (at `t_0` and at `T`), and `H` satisfies `δ_{syncGS}(n, P, Q, H)`.
3. **Perfect matching (`VTC^0 ⊢`):** At `t = T`, `ptr_T = ptr_{T-1}`, so by Lemma 5, `best_T(top_T(m)) = m` for every `m < n`. Thus `top_T : [n] → [n]` is injective (`top_T(m_1) = top_T(m_2) ⇒ m_1 = best_T(top_T(m_1)) = best_T(top_T(m_2)) = m_2`). By `PHP(n - 1)` in `VTC^0` (or directly counting in `NUMONES`), `top_T` is surjective, hence a bijection `[n] → [n]`, with inverse `best_T`. So `M_0 := {(m, top_T(m)) : m < n}` is a perfect matching.
4. **Stability (`VTC^0 ⊢`; in fact `V^0 ⊢` given `P_T = P_{T-1}` and `top_T` bijective with inverse `best_T`):** Suppose `(m, w)` were an unstable pair for `M_0`, i.e., `w ≻_m top_T(m)` and `m ≻_w best_T(w)`. Since `w ≻_m top_T(m)`, we have `r^M(m, w) < ptr_T(m)`, so `P_T(m, r^M(m, w) + 1) = 1`. By (2) (with `P_T = P_{T-1}`), `Rej_{T-1}(w, r^W(w, m)) = 1`, hence `Rej_T(w, r^W(w, m)) = 1`, i.e., `best_T(w) ≻_w m` by (3), contradicting `m ≻_w best_T(w)`.
5. **Man-optimality (`V^0 ⊢`):** Let `M` be any stable matching (represented as a bijection `M : [n] → [n]`). Prove by `Σ^B_0`-IND on `t ∈ {0, ..., T}` that `∀ m < n, top_t(m) ⪰_m M(m)` (equivalently `ptr_t(m) ≤ r^M(m, M(m))`):
   - *Base `t = 0`:* `ptr_0(m) = 0 ≤ r^M(m, M(m))`.
   - *Step `t → t + 1`:* Suppose `ptr_{t+1}(m) > r^M(m, M(m))`. Set `i* := r^M(m, M(m))`; then `i* + 1 < n` and `P_{t+1}(m, i* + 1) = 1`. By (2), `P_t(m, i*) = 1` and `Rej_t(M(m), r^W(M(m), m)) = 1`. Together with the IH (`ptr_t(m) ≤ i*`), this gives `ptr_t(m) = i*` (so `top_t(m) = M(m)`). By (3), there exists `m' < n` with `m' ≻_{M(m)} m` and `top_t(m') = M(m)`. By IH applied to `m'`, `M(m) = top_t(m') ⪰_{m'} M(m')`. Since `M` is injective and `m' ≠ m`, we have `M(m') ≠ M(m)`, hence `M(m) ≻_{m'} M(m')`. Then `(m', M(m))` is a blocking pair for `M`, contradicting stability of `M`!
   Setting `t = T` gives `M_0(m) = top_T(m) ⪰_m M(m)` for every `m < n`.
6. **Universal correctness (`VTC^0 ⊢`):** For *any* trace `H` satisfying `δ_{syncGS}(n, P, Q, H)`, define `P_t(m, i) := (i ≤ ptr_t(m))`. Note `ptr_t(m) ≤ ptr_{t+1}(m)` directly from item (2) of `δ_{syncGS}` (so Lemma 2(1)–(2) and Lemma 3 hold for `P_t` directly: `P_t` is monotone non-increasing in `i`, and in Lemma 3's `⇒` proof, if `ptr_t(m_0) > i_0` then `m_0` was rejected at `w` at some step `s < t` where `ptr_s(m_0) = i_0`, giving `j' < j_0` with `ptr_s(π^W_w(j')) ≥ r^M(π^W_w(j'), w)`, hence `ptr_t(π^W_w(j')) ≥ r^M(π^W_w(j'), w)` by `ptr_s ≤ ptr_t`). By `Σ^B_0`-IND on `t`, `P_t` satisfies (1)–(2) using item (2) of `δ_{syncGS}` and Lemma 3 at round `t`, so steps (2)–(5) apply verbatim to `H`! `□`

*(Note: For `n = 1`, `T = 1`, `P_0 = P_1 = [[1]]`, `ptr_0(0) = ptr_1(0) = 0`, `t_0 = 0`, `M_0 = {(0, 0)}` — every step above holds without exception. Note that step (5) also holds for `Algorithm 1` using `T = n^2 - n + 1` where `s(T) ≤ n^2 - n`, so `t_0 = 0` triggers at `t = 0` for `n = 1` and `ptr_1 = ptr_0`.)*

---

## 4. Corollary 1: Textbook Arbitrary-Order Single-Proposal Gale–Shapley

In the textbook sequential version of Gale–Shapley, starting from `next_0(m) = 0`, `engM_0(m) = ⊥`, `engW_0(w) = ⊥`, at each step `s` (`0 ≤ s < L`), **any** currently free man `m_s` (with `engM_s(m_s) = ⊥`) proposes to `w_s := π^M_{m_s}(next_s(m_s))`, sets `next_{s+1}(m_s) := next_s(m_s) + 1`, and `w_s` keeps whichever of `m_s` and `engW_s(w_s)` she prefers (freeing the other, if any), stopping at `s = L` when no man is free. Let `δ_{seqGS}(n, P, Q, L, Z)` be the corresponding `Σ^B_0`-formula asserting `Z` is a valid complete execution trace of length `L ≤ n^2`.

**Theorem 2 (`VCC* ⊢` Totality and Correctness of Textbook Sequential Gale–Shapley).**
1. **`VTC^0 ⊢` (Universal termination and correctness):** Every valid partial trace has length `L ≤ n^2 - n + 1` (each man makes at most `n` proposals; if a man `m` were free with `next_s(m) = n`, every woman `w < n` would have received a proposal from `m` and hence be engaged to some man in `[n] \ {m}`, contradicting `PHP(n - 1)`; if some woman `w_0 < n` never receives a proposal during the partial trace, the remaining `n - 1` women each receive at most `n` proposals so `L ≤ (n - 1)n < n^2 - n + 1`; otherwise, once all `n` women have received a proposal at the least step `s*`, all `n` women are engaged so all `n` men are engaged by `PHP(n - 1)`, stopping at `L = s* + 1` with `w_{s*}` receiving `1` proposal and every other woman at most `n`, giving `L ≤ 1 + (n - 1)n = n^2 - n + 1`). Every complete trace `Z` satisfying `δ_{seqGS}(n, P, Q, L, Z)` outputs a stable perfect matching: at termination `engM_L` is a bijection (no man is free, `engM_L` and `engW_L` are mutual partial inverses by `Σ^B_0`-IND on `s`, so `engM_L : [n] → [n]` is total and injective, hence surjective by `PHP(n - 1)` in `VTC^0`); for any woman `w`, `engW_s(w)` only improves in `w`'s preference order (by `Σ^B_0`-IND on `s`), so if `w ≻_m engM_L(m)` then `m` proposed to `w` at some step `s < L` and was rejected (either immediately or later) in favor of someone `≻_w m`, giving `engW_L(w) ≻_w m`. For man-optimality, let `M` be any stable matching: by `Σ^B_0`-IND on `s ≤ L`, no man `m` is ever rejected by `M(m)` (if step `s` is the first rejection of a man `m` by `M(m)`, then `w := M(m)` prefers some `m'` who holds or proposes to `w` at step `s` over `m`; since `m'` has not yet been rejected by `M(m')` by IH and `M(m') ≠ w`, we have `w ≻_{m'} M(m')`, contradicting stability of `M`). Hence at `s = L`, `engM_L(m) ⪰_m M(m)` for all `m < n`, so `engM_L = M_0`.
2. **`VCC* ⊢` (Existence of a valid complete trace):** For every `ValidSM(n, P, Q)`, there exist `L ≤ n^2 - n + 1` and `Z` satisfying `δ_{seqGS}(n, P, Q, L, Z)`.

*Proof of (2).* From the synchronous Gale–Shapley matrix `P_t(m, i)` of Theorem 1, set
$$E_1 := \{ (m, i) \in [n]^2 : P_T(m, i) = 1 \}.$$
For each `(m, i) ∈ E_1`, define its birth round `b(m, i) := min { t ≤ T : P_t(m, i) = 1 }` (`Σ^B_0`-definable) and integer key `key(m, i) := b(m, i) n^2 + m n + i`. Notice:
- `key` is strictly injective on `E_1`.
- For `(m, i) ∈ E_1` with `i ≥ 1`, we have `b(m, i) ≥ 1`, and by (2) at `t = b(m, i) - 1`, `P_t(m, i - 1) = 1` and `Rej_t(w', r^W(w', m)) = 1` where `w' = π^M_m(i - 1)`. Hence:
  1. `(m, i - 1) ∈ E_1` with `b(m, i - 1) ≤ t < b(m, i)` (so `key(m, i - 1) < key(m, i)`), and
  2. there exists `m' ≻_{w'} m` with `(m', r^M(m', w')) ∈ E_1` and `b(m', r^M(m', w')) ≤ t < b(m, i)` (so `key(m', r^M(m', w')) < key(m, i)`).

Using `NUMONES` in `VTC^0`, set `L := |E_1|`, and for each `e ∈ E_1` set `pos(e) := |{ e' ∈ E_1 : key(e') < key(e) }|`. Since `key` is injective, `pos` is a bijection `E_1 → [L]` sorting `E_1` in strictly increasing order of `key`: write `e_s = (m_s, i_s)` for the unique pair with `pos(e_s) = s` (`s < L`).

Define the trace `Z` directly (by `Σ^B_0`-COMP):
- `next_s(m) := |{ i < n : (m, i) ∈ {e_0, ..., e_{s-1}} }|` (computed via `NUMONES`),
- `engW_s(w) :=` the `w`-most preferred `m` such that `(m, r^M(m, w)) ∈ {e_0, ..., e_{s-1}}` (or `⊥` if none; `Σ^B_0`-MIN on `w`'s list),
- `engM_s(m) := w` if `engW_s(w) = m`, else `⊥` (unique by construction if `engW_s` is injective, verified below).

By `Σ^B_0`-IND on `s ∈ {0, ..., L}`:
- **Prefix property:** Since `(m, i) ∈ E_1` (`i ≥ 1`) implies `pos(m, i - 1) < pos(m, i)`, for every `s ≤ L` and `m < n`, `{ i : (m, i) ∈ {e_0, ..., e_{s-1}} } = {0, 1, ..., next_s(m) - 1}`. In particular, `i_s = next_s(m_s)`.
- **Free-man property:** For `e_s = (m_s, i_s)` (`s < L`), `m_s` is free at step `s` (`engW_s(w) ≠ m_s` for all `w < n`):
  - For any `w` with `r^M(m_s, w) ≥ i_s`, `(m_s, r^M(m_s, w)) ∉ {e_0, ..., e_{s-1}}` (by the prefix property), so `engW_s(w) ≠ m_s`.
  - For any `w` with `j := r^M(m_s, w) < i_s`, since `j + 1 ≤ i_s`, property (2) above applied to `(m_s, j + 1) ∈ E_1` gives `m' ≻_w m_s` with `b(m', r^M(m', w)) < b(m_s, j + 1) ≤ b(m_s, i_s)`, hence `pos(m', r^M(m', w)) < s`. By definition of `engW_s(w)`, `engW_s(w) ⪰_w m' ≻_w m_s`, so `engW_s(w) ≠ m_s`.
- **Single-step transition:** At step `s`, adding `e_s = (m_s, i_s)` with `w_s = π^M_{m_s}(i_s)` increments `next(m_s)` by `1` (leaving all other `next(m)` unchanged), and leaves `engW(w)` unchanged for all `w ≠ w_s`; for `w_s`, `engW_{s+1}(w_s)` is the `w_s`-better of `engW_s(w_s)` and `m_s`, freeing the rejected one (if any). Since `m_s` was free, `engM` remains the exact partial inverse of `engW` (injectivity preserved!).
- **Terminal state:** At `s = L`, `{e_0, ..., e_{L-1}} = E_1`. For each `w < n`, `min { j < n : P_T(π^W_w(j), r^M(π^W_w(j), w)) = 1 } = r^W(w, best_T(w))` (by Lemma 3's proof, since `M_0 = {(best_T(w), w)}` is a perfect matching so `best_T(w)` exists and `top_T(best_T(w)) = w`). Thus `engW_L(w) = best_T(w)` and `engM_L(m) = top_T(m) ≠ ⊥` for all `m, w < n`.
- **Length bound (`VTC^0 ⊢`):** Let `s*` be the least step `< L` at which every woman `w < n` has received at least one proposal in `{e_0, ..., e_{s*}}` (exists by `Σ^B_0`-MIN since `s = L - 1` satisfies this). At step `s* + 1`, every woman is engaged, so `engW_{s*+1}` maps `[n]` injectively into `[n]`, hence surjectively by `PHP(n - 1)` in `VTC^0`; thus no man is free at `s* + 1`, so `s* + 1 = L`. Since `s*` is minimal, woman `w_{s*}` received no proposal before step `s*`, hence exactly `1` proposal in total (`(m_{s*}, w_{s*})`). Each of the remaining `n - 1` women receives at most `n` proposals (one per man), so `L ≤ 1 + (n - 1)n = n^2 - n + 1`. `□`

*(Note: In fact, since `M_0 = {(m, top_T(m))}` is already determined in `VCC*`, we also get the identical theorem by replacing `b(m, i)` with Subramanian's birth time `t_M(m, w) := min { t ≤ c(n) : M_t(m, w) = 1 }` from `CSL 2011` §6.2.2, since `W_t(w, π^W_w(k)) = 1` implies `∃ j < k, M_{t - (k - j)}(π^W_w(j), w) = 1`. Using `b(m, i)` from our synchronous Gale–Shapley circuit is even simpler and avoids three-valued logic entirely.)*

---

## 5. Corollary 2: Reverse-Mathematics Equivalence (`VCC* ≡ VTC^0 + GS_Sync ≡ VTC^0 + GS_Seq`)

Let `GS_Sync` be the sentence `∀n ≥ 1 ∀P, Q (ValidSM(n, P, Q) → ∃H δ_{syncGS}(n, P, Q, H))`, and let `GS_Seq` be `∀n ≥ 1 ∀P, Q (ValidSM(n, P, Q) → ∃L ≤ n^2 ∃Z δ_{seqGS}(n, P, Q, L, Z))`.

**Theorem 3.** *The three theories `VCC*`, `VTC^0 + GS_Sync`, and `VTC^0 + GS_Seq` prove the exact same sentences.*

*Proof.* Theorems 1 and 2 show `VCC* ⊢ GS_Sync` and `VCC* ⊢ GS_Seq` (and `VTC^0 ⊆ VCC*`). Conversely, it suffices to show `VTC^0 + (∀n ≥ 1 ∀P, Q (ValidSM(n, P, Q) → ∃M StableMatching(n, P, Q, M))) ⊢ CCV`.

Let `(m, N, X, Y)` be any `CCV` instance with `m` wires and `N` gates (`X` is an arbitrary string; when `(X)_{g-1}` encodes a valid pair `⟨x, y⟩` with `x, y < m` we call layer `g` *well-formed*). We build a degree-`≤ 3` bipartite graph `G = (B, T_nodes, E)` with `K := (N + 1)m` bottom nodes indexed by a layer-wise bijection `b(g, z) ∈ [gm, (g + 1)m)` and `K` top nodes indexed by a layer-wise bijection `v(g, z) ∈ [gm, (g + 1)m)` (`0 ≤ g ≤ N`, `0 ≤ z < m`):
- For `g = 0`, or for `g ≥ 1` where either `¬∃x < m ∃y < m ((X)_{g-1} = ⟨x, y⟩)` or `(X)_{g-1} = ⟨x, y⟩` with `x = y`, set `b(g, z) := gm + z` and `v(g, z) := gm + z` for all `z < m`.
- For `g ≥ 1` with `(X)_{g-1} = ⟨x, y⟩` (`x, y < m`) and `x ≠ y`, assign indices so that `b(g, x) < b(g, y)` (the `min`-output bottom node is matched first!) and `v(g, y) < v(g, x)` (the `max`-output top node comes first!):
  $$b(g, x) := gm + \min(x, y), \qquad b(g, y) := gm + \max(x, y), \qquad b(g, z) := gm + z \quad (z \notin \{x, y\}),$$
  $$v(g, y) := gm + \min(x, y), \qquad v(g, x) := gm + \max(x, y), \qquad v(g, z) := gm + z \quad (z \notin \{x, y\}).$$
  Thus `b(g, x) < b(g, y)`, `v(g, y) < v(g, x)`, and every layer-`(g - 1)` bottom (resp. top) node is strictly less than every layer-`g` bottom (resp. top) node.

The edge set `E` is defined layer by layer:
- **Layer `g = 0`:** Add edge `(b(0, z), v(0, z))` iff `Y(z) = 1`.
- **Layer `g ∈ {1, ..., N}`:**
  - If `¬∃x < m ∃y < m ((X)_{g-1} = ⟨x, y⟩)` or `(X)_{g-1} = ⟨x, y⟩` with `x = y` (non-well-formed or dummy gate, so the implication `(X)_{g-1} = ⟨x, y⟩ → [...]` in `CSL 2011` eq. (3.1) holds vacuously for arbitrary strings `X`): for every `z < m`, add `(b(g, z), v(g - 1, z))` and `(b(g, z), v(g, z))`.
  - If `(X)_{g-1} = ⟨x, y⟩` with `x, y < m` and `x ≠ y` (`min` placed on `x`, `max` placed on `y`):
    - For every `z ∉ {x, y}`: add `(b(g, z), v(g - 1, z))` and `(b(g, z), v(g, z))`.
    - Add `(b(g, x), v(g - 1, x))`, `(b(g, x), v(g, y))`, `(b(g, y), v(g - 1, y))`, `(b(g, y), v(g, y))`, and `(b(g, y), v(g, x))`.
    *(Note: `b(g, x) < b(g, y)` with `b(g, x)` adjacent to `{v(g - 1, x), v(g, y)}` and `b(g, y)` adjacent to `{v(g - 1, y), v(g, y), v(g, x)}`, where `v(g - 1, x), v(g - 1, y) < v(g, y) < v(g, x)`. Checking all 4 truth assignments to the layer-`(g - 1)` matched status `(a, b)` of `(v(g - 1, x), v(g - 1, y))` with `b(g, x)` matched before `b(g, y)`: `(0, 0) ↦ (v(g - 1, x), v(g - 1, y)) ⇒ (0, 0)`; `(1, 0) ↦ (v(g, y), v(g - 1, y)) ⇒ (0, 1)`; `(0, 1) ↦ (v(g - 1, x), v(g, y)) ⇒ (0, 1)`; `(1, 1) ↦ (v(g, y), v(g, x)) ⇒ (1, 1)` — in all 4 cases, `v(g, x)` is matched by layer `g` iff `a ∧ b`, and `v(g, y)` is matched by layer `g` iff `a ∨ b`!)*

*Verification of degree and `Σ^B_0`-definability:* Note `E` is `Σ^B_0`-definable from `(m, N, X, Y)`. Every bottom node has degree `≤ 3`. Every top node `v(g, z)` has at most `2` neighbors in layer `g` (`2` for `v(g, y)`, `1` for `v(g, x)` and propagated nodes, `≤ 1` at `g = 0`) and at most `1` neighbor in layer `g + 1` (since each wire `z` belongs to one bottom node in layer `g + 1`), so total degree `≤ 3`.

*Reduction to `Sm` (`CSL 2011` §6.1, `1106.4142v2` Lemma 23–24):* Double both sides to `2K` men and `2K` women:
- For `i < K`, man `i`'s preference list consists of his `≤ 3` neighbors in `G` in ascending order, then dummy women `K, K + 1, ..., 2K - 1` in ascending order, then his non-neighbors in `[K]` in ascending order.
- For `i ≥ K`, dummy man `i`'s preference list is `0, 1, ..., 2K - 1`.
- Symmetrically for women `j < K` and dummy women `j ≥ K`.

This `(P, Q)` is `Σ^B_0`-definable from `E` (in `VTC^0`, via `NUMONES`, or even in `V^0` since each node has degree `≤ 3`), and satisfies `ValidSM(2K, P, Q)`. (Note `2K ≥ 2` for `m ≥ 1`; if `m = 0`, `CCV` holds vacuously.)

Applying the assumed existence of a stable matching yields `M` (`2K × 2K` matching matrix). Define `L(i, j) := (i < K ∧ j < K ∧ M(i, j) = 1)`.
- **No non-edge in `M ∩ [K]^2` (`VTC^0 ⊢`, `1106.4142v2` Lemma 23):** Suppose `M(i, j) = 1` with `i, j < K` and `¬E(i, j)`. If there were no `p, q ≥ K` with `M(p, q) = 1`, then the matching `M` would map the `K` dummy men `{K, ..., 2K - 1}` injectively into the `K - 1` original women `[K] \ {j}`, contradicting `PHP(K - 1)` in `VTC^0`. Hence there exist `p, q ≥ K` with `M(p, q) = 1`. Since `¬E(i, j)`, man `i` prefers dummy woman `q` over non-neighbor `j`, and dummy woman `q` prefers `i < p` over `p` (her preference list is `0, 1, ..., 2K - 1`). Thus `(i, q)` is a blocking pair for `M`, contradicting stability.
- **`L` satisfies `δ_LFMM(K, K, E, L)` (`V^0 ⊢`):** For every `i, j < K`, we verify directly (no induction needed, using only stability of `M` and the no-non-edge property above):
  $$L(i, j) \leftrightarrow \Bigl[ E(i, j) \wedge \bigl(\forall k < j\, \neg L(i, k)\bigr) \wedge \bigl(\forall \ell < i\, \neg L(\ell, j)\bigr) \wedge \forall k < j \bigl(\neg E(i, k) \vee \exists i' < i\, L(i', k)\bigr) \Bigr].$$
  *(This corrects a quantifier-scoping typo in `CSL 2011` eq. (4.1) / `arXiv:1106.4142v2` eq. (4.1), which wrote `∀k < j ∀ℓ < i (¬L(i, k) ∧ ¬L(ℓ, j))`; when `j = 0` and `i > 0`, that nested quantifier collapses vacuously to true, failing e.g. at `(i, j) = (1, 0)` on `m = 1, N = 1, X = [(0, 0)], Y = [1]`.)*
  - `(⇒)`: Suppose `L(i, j) = 1`. Then `E(i, j)` holds (Lemma 23), and matching exclusivity gives `∀k < j, ¬L(i, k)` and `∀ℓ < i, ¬L(ℓ, j)`. Suppose for contradiction some `k < j` has `E(i, k) = 1` and `∀ i' < i, ¬L(i', k)`. Since `M` is a perfect matching, woman `k` is matched to some man `h ≥ i`. Since `L(i, j) = 1` and `k ≠ j`, we have `h > i` (so either `h ≥ K`, or `h ∈ (i, K)` and by Lemma 23 `E(h, k)`). In both cases, woman `k` prefers neighbor `i` to `h` (since `i < h` if `h < K`, and neighbors precede dummy men if `h ≥ K`), and man `i` prefers neighbor `k` to neighbor `j` (since `k < j`). Thus `(i, k)` is a blocking pair for `M`, contradiction!
  - `(⇐)`: Suppose the RHS holds for `(i, j)` (valid including `i = 0` or `j = 0`). If `M(i, j) = 0`, then man `i` is matched to some woman `w ≠ j`; since `∀ k < j, ¬L(i, k)`, either `w ∈ (j, K)` with `E(i, w)` (by Lemma 23) or `w ≥ K`, so in both cases man `i` prefers neighbor `j` to `w`. Likewise woman `j` is matched to some man `h ≠ i`; since `∀ ℓ < i, ¬L(ℓ, j)`, either `h ∈ (i, K)` with `E(h, j)` or `h ≥ K`, so in both cases woman `j` prefers neighbor `i` to `h`. Thus `(i, j)` is a blocking pair for `M`, contradiction!
- **Extraction of `Z` (`V^0 ⊢`):** Define `Z(g, z) := 1 ⟺ ∃ z' < m, L(gm + z', v(g, z))` (`Σ^B_0`-COMP — checking only bottom nodes of layer `g`, since a free `v(g, z)` may subsequently be matched by layer `g + 1`). From the corrected `δ_LFMM`, `δ_CCV(m, N, X, Y, Z)` holds directly without induction: at `g = 0`, `v(0, z)` has only the possible neighbor `b(0, z)` (present iff `Y(z) = 1`), so `Z(0, z) = Y(z)`; for each `g ∈ {1, ..., N}`, `v(g - 1, z)` has no edges to layers `< g - 1` and its unique neighbor in layer `g` is `b(g, z)`, so `(\exists i' < b(g, z),\, L(i', v(g - 1, z))) \leftrightarrow Z(g - 1, z) = 1` (and `v(g, z)` has no edges to layers `< g`), whence checking the 4 truth assignments of `(Z(g - 1, x), Z(g - 1, y))` for well-formed `x ≠ y` and the 2 truth assignments of `Z(g - 1, z)` for propagation/dummy/non-well-formed layers yields `δ_CCV(m, N, X, Y, Z)` immediately. `□`

*(Note: In the `⇐` proof above, note also the tiny improvement over `CSL 2011` §6.1: proving `δ_LFMM(K, K, E, L)` directly without even referencing a pre-existing `L_true` avoids any circularity, and checking `∀ k < j, ¬L(i, k)` handles `w ≥ K` cleanly!)*

---

## 6. Remarks

1. **Why Cook–Filmus–Lê (`arXiv:1208.2721v3`, p. 3) believed Gale–Shapley was not a comparator circuit:**
   A naive single-round implementation of Gale–Shapley tracks only each man's *current* proposal `p(m, w)` (requiring `kept = p ∧ ¬W` alongside `rej = p ∧ W` and `W' = p ∨ W`, which appears to need negation and fan-out). The key observation is that storing the **cumulative** proposal indicator `P_t(m, i) = 1[i ≤ ptr_t(m)]` makes `P_{t+1}(m, i + 1) = P_t(m, i) ∧ Rej_t(π^M_m(i), r^W(π^M_m(i), m))` and `Rej_t(w, k + 1) = Rej_t(w, k) ∨ P_t(π^W_w(k), r^M(π^W_w(k), w))` form an **exact** pure 2-valued comparator gate pair `(p, W) ↦ (p ∧ W, p ∨ W)` in every single round, simultaneously eliminating negation, three-valued logic, and the per-rank delay of Subramanian's algorithm.
2. **Exactness of `P_t`:** Every gate of our circuit `C_{P,Q}` maps literally to one comparison between a man's cumulative proposal wire and a woman's running prefix-OR wire, and the `n^2` wires after round `t` match `Algorithm 1` bit-for-bit at every round `t = 0, 1, ..., n^2 - n + 1`.
3. **Mechanical verification:** See [verify.py](verify.py) (pure stdlib, zero floats, AST-audited) which exhaustively checks all `1` (`n=1`), `16` (`n=2`), and `46,656` (`n=3`) stable marriage instances, `500` random instances for `n ∈ {4, ..., 10}`, a structured cyclic family for `n ∈ {2, ..., 6}`, explicit `δ_CCV` simulation of `C_{P,Q}`, single-use (fan-out 1) and downward-gate checks, `δ_{seqGS}` replay (both `b(m, i)` and Subramanian `t_M(m, w)` schedules), and end-to-end verification of the `CCV → 3VLFMM → SM → GS → CCV` reverse-mathematics reduction (including upward, downward, and dummy gates).
