# Gate 1 Check — `kosa-cjtcs1999.009-self-oblivious` (`check-1`)

**Verdict: PASS** *(main theorem and proof are completely sound; 4 minor non-blocking nits noted below)*

## 1. Files & Primary Source Verified
- `TARGET.md` (31 lines), `COUNTEREXAMPLE.md` (164 lines), and `verify.py` (459 lines) exist; no `CONTESTED.md`.
- Local dedup clean (`targets/*kosa*` has only `kosa-cjtcs1999.009-explicit-init` and this distinct target; `INDEX.md`/`RESULTS.md` have 0 hits for `kosa`/`1999.009`/`self-oblivious`).
- Primary source checked directly in `scratch/kosa99/cj99-09.tex`:
  - `§1.1` (lines 465–468), `§3.3` self-obliviousness definition (lines 2093–2102, noting `α`'s may be empty), `§6` Summary (lines 3837–3843): verbatim match with `TARGET.md:14-21`.
  - `§2` model (lines 625–795): clock/history rules (non-timer events precede timer events at equal `T`, at most one timer per `T`, self-messages permitted, admissible delay `[d-u, d]`), `ops(σ)` groups 1/2/3 tie-breaking, and linearizability definition.
  - `Theorem \ref{selfopthm}` & `opt-fig` (lines 2164–2305): confirms `|SELFOP| = 0, |OP| = 2d` reference bounds in the perfect-clocks model (`u = 0`).

## 2. Proof Audit — SOUND
- **ADT `T`:** 4-state (`s_0, s_1, s_T, s_dead`), deterministic, total, prefix-closed.
  - `FOP` commutes with itself: from every state `q ∈ Q`, the unique legal `fop()(r)` lands in a fixed point of `fop()(r)` (`s_1, s_T` for `r=0`; `s_dead` for `r=1`), so all 4 non-commutativity conditions of §3.1 fail.
  - `FOP` is NOT self-oblivious: `α_1 = ε`, `α_2 = toggle()()`, `α_k = ε` (`k ≥ 3`), `fop^k = fop()(0)`. Every prefix `α_1 ∘ ··· ∘ α_k ∘ fop^k` is legal (`s_0 → s_1` for `k=1`; `s_0 → s_T → s_T` for `k ≥ 2`). Since `toggle()` has only one return value `()`, `α_i' = α_i` is unique, yet `α_1' ∘ fop^1 ∘ α_2' ∘ fop^2` drives `s_0 → s_1 → s_dead`, requiring `fop()(1) ≠ fop()(0)`.
- **Protocol `Π_2`:** `|FOP| = 0`, `|TOGGLE| = 2d` for all `d ≥ 1`, `u = 0`, perfect clocks `C_p(t) = t`, finite nonempty `P`, arbitrary object set `𝒪`. Strict filter `t_s < t - d` guarantees every key in `G_p^<[O]` and every `K_f < min G_p^<[O]` satisfies `t_f ≤ t_s < t - d` and arrived strictly before `t` (independent of same-time `call`/`receive` order).
- **Step 1 (characterization):** Exact — `fop()[O, p]` at `t` returns `1` iff `ℱ(O) ≠ ∅`, `𝒢(O) ≠ ∅`, `t_f^*(O) ≤ t_s^*(O)`, and `t > t_s^*(O) + d`; `0` otherwise. Minima exist because `P` is finite and each process has nondecreasing `t` with strictly increasing `seq_p`.
- **Steps 2–4 (linearization `τ`):** Pairwise distinct 4-tuple keys `(t_f, 0, p, k)` for `fop`, `(t_s^*, 1, p_s^*, k_s^*)` for `K_s^*` in Case B (`t_s^* < t_f^*`), `(t_s + d, 2, p, k)` otherwise. Preserves `ops(σ)` real-time order across both `t_end(op_1) < t_start(op_2)` and equal-time group 1/2/3 ties (using `d ≥ 1`), preserves process order, has order type `≤ ω`, and `τ|O` is legal on every object `O` in all three cases (no toggle, Case B, Case A — including the boundary `t_f^* = t_s^*` and `t = t_s^* + d`).

## 3. Clean-Room & `verify.py` Verification
- **Clean-room verifier** (`scratch/check_kosa99_self.py`, zero floats, written before reading `verify.py`), run with `.venv/bin/python -B -W error -u`:
  - Exit `0`, `CLEANROOM_KOSA99_SELF_ALL_OK` (`ADT_PROPS_OK`, `EXHAUSTIVE_SMALL_OK count=5616`, `BOUNDARY_AND_RANDOM_3P_2O_OK`: boundary cases including `t_f=t_s=0` in both pid orders and same-process order, plus 450 random 3-process 2-object traces for `d=1,2,3`, all checked under both `recv_first` and `call_first`).
- **Finder's `verify.py`** (`lines=459`):
  - AST audit: `imports=["__future__:['annotations']", 'itertools']`, `floats=[]`, `float_calls=[]`, `divs=[]`, `fdivs=[]`.
  - Run `.venv/bin/python -B -W error -u targets/kosa-cjtcs1999.009-self-oblivious/verify.py`: exit `0`, `ALL_CHECKS_PASSED` (`CHECK 2`: `1700`, `CHECK 3`: `2592`, `CHECK 4`: `30`).

## 4. Non-Blocking Nits
1. `COUNTEREXAMPLE.md:107` (Step 2 order type `≤ ω`): justifies finiteness of predecessors via *"only finitely many operations in `σ` with call time `≤ T^*`"* and then bounds by `≤ T^* + d`. For `toggle()` at `T^*`, justify finiteness of operations with call time `≤ T^* + d` via `op^*`'s **response** event at `T^* + 2d > T^* + d` sitting at a finite index in `ops(σ)` (for `fop()`, `ℓ_0(op^*) = T^*`, so `≤ T^*` suffices directly).
2. `COUNTEREXAMPLE.md:62` (self-message alternative): since Kosa §2 allows at most one timer event per clock time `T`, avoiding self-messages via timers requires coalescing keys due at the same `T` (and any `toggle` response due at `T`) into one timer event per distinct `T`. (Self-messages themselves are explicitly permitted in §2.)
3. `verify.py:124`: checks `t_c >= busy_until[p]` instead of strict `t_c > t_s + 2*d` after a `toggle()` (all actual test generators in `verify.py` already enforce strict inequality).
4. `COUNTEREXAMPLE.md:155` / `verify.py:310-315`: for `d = 2`, `check_exhaustive_2p_1o()` subsets length-2 schedules (`s[0][0] in (0, 1)`, `s[1][0] in (1, 2, 3, 4)`) rather than full Cartesian exhaustion over `{0..4}`.

## 5. Residuals (Gate 2/3)
- Sibling target on same paper `doi:10.4086/cjtcs.1999.009` passed Gate 2 (`#1143`, `kosa-cjtcs1999.009-explicit-init/notes/novelty-gate2-watch-2.md`); awaiting `watch-3` Gate 2 note specifically checking `self-oblivious` citers/subsequent literature (plus same OpenAlex/S2 reset, Kosa thesis, paywalled citers, and legacy MIT Press CJTCS copyright notice).
