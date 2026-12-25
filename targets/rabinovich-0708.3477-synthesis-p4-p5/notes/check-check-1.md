# Gate 1 Independent Verification — `rabinovich-0708.3477-synthesis-p4-p5`

- **Verifier:** `check-1`
- **Date:** `2026-12-24`
- **Verdict:** **PASS** (zero proof defects; 1 harmless notation-reuse nit — `P_0` reused in §3.2)

## 1. Files, Dedup, and Primary Source

- Directory contains `TARGET.md`, `PROOF.md`, `verify.py`; no `CONTESTED.md`.
- Local dedup: `targets/rabinovich-0708.3477-t2-selection/` is a distinct parked question (§8, p. 22, selection property on `⟨T_2, <, Q⟩`); `demri-1009.5206`, `hirshfeld-cs0611119`, `rabinovich-0811.2198` are all distinct.
- Primary source checked verbatim against cached `tools/.arxiv_cache/eprint/0708.3477.src` (`LMCS-2007-189.tex`, *LMCS* **3**(4:9):1–24, 2007, `doi:10.2168/LMCS-3(4:9)2007`, pure OA *LMCS*):
  - Open question (§8, L2101–2103): matches `TARGET.md` verbatim.
  - Problem 4 & Problem 5 definitions (§1, L296–309): match `TARGET.md` verbatim (`\retrospective` renders as `C-` / causal; Moore automaton definition §4.4 L1112–1128 matches `h_A(a_0, ..., a_i) = out(δ_init(a_0...a_{i-1}), a_i)` verbatim).
  - Parity acceptance convention (§4.4, L1075–1081): `min { col(q) : q ∈ INF }` is even on `δ_init(a_0) δ_init(a_0 a_1) ...` (matches `PROOF.md` §3 verbatim).

## 2. Independent Clean-Room Check (written and run before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_rabinovich07.py` (zero floats, zero divisions).
- Command: `.venv/bin/python -B -W error -u .../scratch/check_rabinovich07.py` (exit `0`):
  - `PARSING_AND_EQS_OK units=28 lit_len=1678 headers=32` (Eqs. (1)–(4) over rounds `0..6`; literal expansion of `P_0 U_{0,0} U_{0,1}` verifying every maximal run of `1`s and `b - a == 3` iff `C_{e,k}`)
  - `SEMIGROUP_AND_PERIODICITY_OK automata=4` (associativity, Stabilization Lemma on `r = 1, 2, 3`, direct RLE vs §3.2 formula `A_pref · ∏ b(e) · b_last(k)` for `r = 1, 2`, pure period `D` of `b` and `b_last`)
  - `P4_AND_P5_OK` (full step-by-step `A_7` simulation on `C_{0,4}`/`B_{0,4}` from 4 starting states incl. `("cnt", 3)` and wrong header `1^{e+3}`, `A_25` on reduced `e=1, s_1=0`, exhaustive P4 pigeonhole index check `S=1..6`, P5 `t_0, a, b mod q` and `p | 2L` checks)
  - `ALL_CLEANROOM_OK`

## 3. Audit of `PROOF.md`

- **§1 (Construction of `P`):** All bounds (`L_{e,k} >= 6`, `L_{e,k} <= u_{e,k} <= 2L_{e,k}`, `3L_{e,k} - u_{e,k} >= 6`, including `s_e = 0`), congruences (1)–(4) (`start(U_{0,0}) = 5 ≡ -1 (mod 6)`, `|C_{e,k}| = 2L_{e,k}+e+5`, `t_0 ≡ 0 (mod L_{e,k})`, `w_{e,k} ∈ [L_{e',k'}, 2L_{e',k'}-1]`, `w_{e,k} ≡ -(e'+2) (mod D)`), and computability of `α` are exact.
- **§2 (Unambiguous `FO[<, P]` parsing):** Every gap between consecutive `1`s checked (`>= 5` around headers, `2` inside `C_{e,k}`, `>= 5` inside `B_{e,k}`, `>= 6` trailing). `maxRun_{e+2}`, `first1`, `second1`, `isC` (`b = a + 3` vs `>= 6`) uniquely identify every `C_{e,k}` and `B_{e,k}`.
- **§3 (Decidability of `MLO(⟨N, <, P⟩)`):** Semigroup associativity, homomorphism `Π(v_1 v_2) = Π(v_1) ⋆ Π(v_2)` (matching Rabinovich's non-empty-prefix parity run), Stabilization Lemma (`N = 2r`, `D = (2r)!`, `2D - 1 >= N` for all `r >= 1`), three-range split (`0 <= e < N` with `s_e < N` vs `s_e >= N`, `N <= e <= k-1` handling `s_e = 0` since `N+3 > N`, and `e = k`), `H^{q_1} = H^{q_2}` with `0 <= q_1 < q_2 <= |S^1|`, and `c_min = min_{t_1 <= t < t_2} Γ(q^{(t)})` are all exact.
  - *Tiny nit (non-blocking):* `P_0` denotes both the prefix `0^5` (§1, §3.3) and the period `p_0 D` (§3.2). Clear from context.
- **§4 (Problem 4 undecidable, `Σ^0_1`-hard):** `ψ^{(4)}_e` is computable `FO[<, P, Y]`. For `e ∈ K`, `A_q` (`q = (s_e+e+3)! + 1 >= 7`) properly handles the `0` before every header, resets on wrong headers and isolated `1`s, and outputs `0` on `C_{e,k}` (`u-1 ≡ q-1`) and `1` on `B_{e,k}` (`u-1 ≡ q-2`) at `a' = a - 1` (respecting Rabinovich's Moore convention `h(a_0..a_i) = out(δ_init(a_0..a_{i-1}), a_i)`). For `e ∉ K`, `start(U_{e,k}) >= 5 + k > m`, `L >= (S+3)! >= 6S > 2S+1`, `j^* = L+1-p ∈ [1, L]`, `j^* - i >= L+1-2S >= 0`, `q_{L+1} = q_{j^*}`, and identical `(0,0)^{L-1}` input up to `a - 1` forces `Y(a(C_{j^*})-1) = Y(a(B_{e,k})-1)`.
- **§5 (Problem 5 undecidable, `Σ^0_1`-hard):** `ψ^{(5)}_e` is computable `FO[<, P, Y]`. For `e ∈ K`, `A_q` outputs `1` iff `t ≡ 0 (mod q)`, giving `Y(b_{e,k}) = 1` and `Y(a_{e,k}) = 0` for `k >= max(e, s_e, q)`. For `e ∉ K`, `q_t` on `0^ω` is ultimately periodic with `d >= 0, 1 <= p <= S`; for `k = max(e, m, d, p)`, `b_{e,k} - a_{e,k} = 2(k+e+3)!` is divisible by `p`, forcing `Y(a_{e,k}) = Y(b_{e,k})`.

## 4. Audit of Finder's `verify.py`

- AST audit: `lines=476 imports=['__future__', 'ast', 'itertools', 'math', 'pathlib'] floats=[] float_calls=[] divs=[] fdivs=0`.
- Execution: `.venv/bin/python -B -W error -u targets/rabinovich-0708.3477-synthesis-p4-p5/verify.py` exited `0`:
  `CONGRUENCES_AND_PARSING_OK bits=31799 blocks=153`
  `SEMIGROUP_AND_STABILIZATION_OK automata=5`
  `WITNESS_AUTOMATA_OK`
  `PIGEONHOLE_P4_OK exhaustive_cases=90`
  `AST_CLEAN_OK`
  `ALL_CHECKS_PASSED`
- Tiny comment nit (`verify.py:266`): comment says `k = N..N+6`, loop runs `range(N, N + 6)` (`N..N+5`). Non-blocking.

## 5. Gate 2 Residuals

- `OpenAlex` daily `$0` budget until `2026-12-25T04:40Z`; `ZN` `HTTP 403` (check `watch-2` Gate 2 note).
