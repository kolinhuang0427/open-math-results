# Independent Check Report (`check1b`) — `targets/bauland-0812.4848-pure-g-l0/`

**Checker:** `check1b` (Flash)  
**Date:** 2026-12-12T05:52Z  
**Verdict:** **PASS** — zero blocking defects, zero mathematical errors (4 minor editorial/citation polish notes below).

---

## 1. Primary Source Verification (Verbatim against `tools/.arxiv_cache/eprint/0812.4848/`)

- **Semantics (`prelim.tex` L4–86):** `S = (s, V, ξ)` with `s = (s_i)_{i ∈ N}`, `G φ = ¬F ¬φ` (`S, s_i |= G φ ⇔ ∀ k >= i, S, s_k |= φ`), `S, s_i |= X φ ⇔ S, s_{i+1} |= φ`, `φ ∈ SAT(M, B) ⇔ ∃ S, ∃ s_i, S, s_i |= φ`, `L_0 = [{⊕}]`, `L = [{⊕, 1}]`. Matches `TARGET.md` and `PROOF.md` **verbatim**.
- **Upper bound for `{G}` (`pspace.tex` L20–27, `\label{lemma:PSPACE_ub_all}`):** Lemma 3.1(2) states verbatim: *"if `M ⊆ {F,G}`, then `SAT(M,B)` is in `NP`."* Matches **verbatim**.
- **Upper bound for `{G, X}` (`targets/bauland-0812.4848-ltl-sat-affine/PROOF.md` L15–34):** Report `#158` Theorem 1.1 proves `SAT({F, G, X}, B) ∈ NP` for every finite `B` with `[B] ⊆ L` (hence `[B] = L_0`). Confirmed.
- **`60/60` cell accounting:** `2^5 - 2 = 30` subsets (`M ∉ {∅, {X}}`, since `∅` is in `P` by Lewis 1979 and `{X}` is in `P` by `theorem:SAT(X;L) in P`) × `2` clones (`L, L_0`) = `60`. The 7-row partition in `TARGET.md` is pairwise disjoint and exhaustive:
  - `L`-row (`30`): `6` (pure-future non-`{X}`, `#158`) + `16` (`U ∈ M`, `#158`) + `8` (`S ∈ M, U ∉ M`, `#233`) = `30`.
  - `L_0`-row (`30`): `4` (`F ∈ M, U, S ∉ M`, `#158`) + `8` (`{G, U} ⊆ M`, `#234`) + `12` (`S ∈ M` not containing `{G, U}`, `pure-s-l0`) + `4` (`U ∈ M, G, S ∉ M`, `bauland-0812.4848-ltl-u-l0`) + `2` (`{G}, {G, X}`, this target) = `30`.
  - Total: `60/60`.

---

## 2. Independent Zero-Float Verification (`notes/check-1-verify.py`)

Written from scratch without reading `verify.py`. Executed with:
```bash
.venv/bin/python -B -W error -u targets/bauland-0812.4848-pure-g-l0/notes/check-1-verify.py
```
**AST audit:** `CHECK1 AST FLOATS: [] DIVS: []` (zero floats/complex, zero true divisions).

**Output (exit 0):**
- **Check 1 (Lemma 1, Monotone Absorption):** Universal Z3 proof over unbounded `Int` cutoffs (covering *all* infinite monotone sequences, including non-ultimately-periodic ones) returned `UNSAT` to violate; plus `270` finite lasso pairs (`p ∈ 0..3, l ∈ 1..5`) matched exact formula and preserved monotonicity.
- **Check 2 (Lemma 2, Linear `O(m)` Conjunction):** Z3 soundness check (`UNSAT` to cheat at *any* state `q ∈ 0..p+l-1` with any `C_j ≡ 0^ω` on the suffix from `q`) passed across `58` lasso configs (`m = 0..4`); unbounded non-periodic induction step verified in Z3 (`Q_m` monotone ⇒ `Q_m ⊕ G(Q_m) ≡ 0^ω`); completeness verified for `m = 0..10` with `z_0 = 1 0^ω`.
- **Check 3 (Pure `L({G}, {⊕})` 3-SAT Reduction):** `12/12` instances (`m=0`, all-true clause, all-negated clause, tautological clause `(x ∨ ¬x ∨ y)`, 1-var UNSAT, unused variable, 2-var full UNSAT, 2-var unique SAT, 3-var 7-clause SAT, 3-var 8-clause UNSAT, Horn-like SAT, 4-var chain UNSAT) match exact brute-force 3-SAT; pure AST ops `{'G', 'xor'}` (zero `F, X, U, S, 0, 1`); completeness holds for both `PROOF.md`'s witness (`0^ω` / `(01)^ω`) and the uniform `a_{j,r}(t) = t mod 2` witness; soundness tested across existential `q ∈ 0..p+l-1` and delayed stabilization (`u = 0^2 1^ω`, oscillating `x_1`); exact linear tree-size delta `Δ = 150` per clause (`m = 64` worst-case all-negated size `9624 <= 150*(64+1)+10 = 9760`).
- **Check 4 (Read-Once `XOR` Lemma):** All `58` bases `[B] = L_0` (1–2 generators of arity `<= 3`) satisfy exact `g(x, y, v) == x ⊕ y` with `x` and `y` occurring strictly once; 4 tricky arity `<= 4` bases (`xor4_no_const`, `xor3_plus_const0_bin`, `xor3_plus_const0_0ary`, `xor2_with_dummy`) passed end-to-end AST + SAT/UNSAT Z3 checks and exact linear tree-size scaling (`Δ = 294` for `{x1⊕x2⊕x3, c_0^2}`).
- **Check 5 (Upper-bound citations):** `G α ≡ 1 ⊕ F(1 ⊕ α)` verified in Z3 on all lassos `p <= 2, l <= 4`, and Report `#158` Thm. 1.1 `D = 1` cycle bound `2 = 2^D` confirmed on `G(x ⊕ X x)` (`l=1` UNSAT, `l=2` SAT).
- **Author's `verify.py`:** Also re-run under `.venv/bin/python -B -W error -u`: `ALL CHECKS PASSED (ZERO FLOATS)!` (exit 0).

---

## 3. Mathematical Review — Line-by-Line

- **No loopholes found in soundness on non-ultimately-periodic traces:** Even if `z_0` is arbitrary (non-periodic), if any `C_j ≡ 0^ω` then `Q_j = G(Q_{j-1})` is unconditionally monotone non-decreasing; Lemma 1 then forces `Q_r` monotone for all `r > j`, so `Top = Q_m ⊕ G(Q_m) ≡ 0^ω`. Shift invariance removes `q > 0` because `Φ_ψ` is past-free. In 3-SAT soundness, falsifying all 3 literals on `[T_0, ∞)` makes `G(L(ℓ_{j,r}) ⊕ a_{j,r})(t) = G(a_{j,r})(t)` for all `t >= T_0`, cancelling all summands on `[T_0, ∞)` and forcing `C_j(t) = 0` for *every* `t ∈ N`.
- **Completeness verified:** `r^*` with `α(ℓ_{j,r^*}) = 1` and `a_{j,r^*} ≡ 1^ω` gives summand `1^ω`; each `r ≠ r^*` gives `0^ω` (whether `a_{j,r} ≡ 0^ω` for `α = 0` and `(01)^ω` for `α = 1`, or uniformly `(01)^ω` for all `r ≠ r^*`).
- **Base independence:** Because `g(x, y)` is strictly read-once in both `x` and `y` (using at most one fresh variable `v` that cancels modulo 2 or feeds constant `0` at every `t ∈ N`), replacing `⊕` by `g` incurs only an *additive* `O_B(1)` overhead per operator node, preserving linear tree size `O_B(m)`.

---

## 4. Minor Non-Blocking Editorial / Citation Polish Notes

1. **Off-by-1 constant in Lemma 2(3) statement (`PROOF.md` L35 vs L40):** L35 states `size(Top) <= (4c + 6)(m + 1) + 9`, while L40 correctly proves `(4c + 6)(m + 1) + 10`. Exact tight node count is `+ 10` (e.g., `c = 36, m = 1` gives `310 > 309`).
2. **Section/page citation in `TARGET.md` L2:** Writes `§5 Table 3 (p. 22)`, whereas in `arXiv:0812.4848v3` (`ltl_sat.tex`), `concl.tex` (Table 3, `tab:results_concl`) is **Section 4**, and `\lmcsheading` lists pages `1--21` (Table 1 `tab:results_sat` is in §1, Table 2 `baselist` is in §2).
3. **Draft phrasing & loose constant (`PROOF.md` L49, L60–61, L64):** L60–61/L64 retain informal drafting text (`"CAREFUL! ... No: wait —"`, `"(WAIT — what a subtle, delicious catch...)"`). L49 states `"constant size <= 40"` immediately before showing `<= 36` (and plugging `c = 36` to get `150(m + 1) + 10`).
4. **Read-Once `XOR` Lemma justification (`PROOF.md` L66):** Omits the 2-line explanation that if no `h ∈ B` has `|S_h| >= 2` even, then `B` must contain both some `h` with `|S_h| >= 3` odd (else `[B] ⊆ I_0`) and some constant-`0` function `c` (else `[B] ⊆ L_0 ∩ R_1`), and should write `c(v, ..., v)` (covering arbitrary arity `k >= 0`, matching `prelim.tex` L116 where `0` denotes unary `c_0^1`). Also harmlessly note handling an empty clause if non-3-literal clauses are allowed (`g(u, u)`).
