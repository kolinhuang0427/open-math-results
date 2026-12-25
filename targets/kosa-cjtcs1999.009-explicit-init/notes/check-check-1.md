# Gate 1 Check — `kosa-cjtcs1999.009-explicit-init` (`check-1`)

**Verdict: PASS** *(re-verified after `#1146` patch to Scope Remark 1 and all 3 nits)*

## 1. Files & Primary Source Verified
- `TARGET.md` (31 lines), `COUNTEREXAMPLE.md` (182 lines), and `verify.py` (805 lines) exist; no `CONTESTED.md`.
- Local dedup clean (`INDEX.md`/`RESULTS.md` 0 hits; `targets/*kosa*` contains only this target and the distinct sibling `kosa-cjtcs1999.009-self-oblivious`).
- Primary source verified in `scratch/kosa99/cj99-09.tex`:
  - `§2` lines 539–595 (sequential specification, no determinism requirement, explicit initialization `O_ρ`).
  - `§3.1` lines 870–903 (`immediately does not commute` and self-commutativity footnote).
  - `Theorem \ref{slow-op}` and Footnote 3 (lines 922–948): verbatim match with `TARGET.md:16-22`.
  - `Theorem \ref{sc-pair}` (lines 1025–1045): explicitly assumes *"at least two objects of type $T$"*.
- Gate 2 note `notes/novelty-gate2-watch-2.md` exists (`#1143`, PASS).

## 2. Main Theorem & Patched Remarks Audit — SOUND
- **Main theorem:** 4-state ADT `T` (`s_0, s_ρ, s_1, s_2`, `set()`, `go()`) is deterministic, total, and prefix-closed; `ρ = set()()`, `op = go()(ok)` witnesses that `GO` immediately does not commute with itself. Protocol `Π` uses 4 local bits, no timers, no clock reads, instant responses (`|SET| = |GO| = 0`), and sends at most one `EMPTY` and one `UNLOCK` per ordered pair `(p, q)` (`p ≠ q`). Phase 0/1/2 decomposition, same-time `set()`/`recv(EMPTY)` tie-break, finite receipt index under order type `≤ ω`, and all four serialization constructions (`Case 1a`, `Case 1b`, `Case 2`, `Case 3`) preserve every process's order, emit every op at a unique finite index, and stay legal from `s_0`. (`2a_from_p0_tok1` cannot occur on a `set()` call since `tok=1 ∧ mode=S_0` flips immediately to `S_2` on receiving `EMPTY`.)
- **Scope Remark 1 (patched `#1146`):** `TARGET.md:30` and `COUNTEREXAMPLE.md:167-170` now accurately state `|SET| + 3|GO| ≥ d` (hence `|SET| = |GO| = 0` impossible) for `≥ 2` objects of `T`, proved by starting `α_1` (`p_1: set[A] ≺ go[B](empty) ≺ go[A](ok) ≺ go[A](empty)`) and `α_2` (`p_2: set[B] ≺ go[A](empty) ≺ go[B](ok) ≺ go[B](empty)`) simultaneously at `t = 0` under constant message delay `d` (all ops complete strictly before `d` if `|SET| + 3|GO| < d`; all `C(8,4)=70` interleavings are illegal). Leaving unbounded `|SET|` separate is accurate.
- **Scope Remark 2 (patched `#1146`):** `COUNTEREXAMPLE.md:172` restricts to *countable* `P` with dovetailing/round-robin interleaving, and `COUNTEREXAMPLE.md:182` accurately states `31² = 961` pairs of local traces of length `≤ 4`.

## 3. Clean-Room & `verify.py` Verification
- **Clean-room verifier** (`scratch/check_kosa99.py`, zero floats, written before reading `verify.py`), run with `.venv/bin/python -B -W error -u`:
  - Exit `0`, `CLEANROOM_KOSA99_ALL_OK` (`ADT_T_OK`, `EXHAUSTIVE_N2_L4_OK execs=3366 cases={'c1': 58, 'c2': 234, 'c3_recv': 420, 'c3_set0': 2654, 'c3_set1': 0}`, `RANDOM_N1_N3_AND_2OBJ_OK`).
- **Patched `verify.py`** (`lines=805`):
  - AST audit: `imports=["__future__:['annotations']", 'itertools']` (unused `deque` removed), `floats=[]`, `float_calls=[]`, `divs=[]`, `fdivs=[]`.
  - Run `.venv/bin/python -B -W error -u targets/kosa-cjtcs1999.009-explicit-init/verify.py`: exit `0`, `ALL_CHECKS_PASSED` (`n=1, L<=6`: `127/127`; `n=2, L<=6`: `7819` states / `2993` terminal; `n=3` stress traces: `11`; 2-object interleavings: `70/70` illegal; `T'` traces: `961`).

## 4. Residuals (Gate 2/3)
- Carry over Gate 2 residuals from `notes/novelty-gate2-watch-2.md` (pre-2015 citers after OpenAlex/S2 reset, Kosa'93/'94 UNC thesis, 3 paywalled citers, legacy MIT Press CJTCS copyright notice).
