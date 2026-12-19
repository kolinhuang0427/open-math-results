# check-2 Report: `mm-0511008-ncv-mod3`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T01:00Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/quant-ph_0511008/costs3.tex` (`arXiv:quant-ph/0511008v3`, §2 ll. 115–161, §4 ll. 358–363)

## 1. Primary-Source Verbatim & Cost-Model Check
- **Quote match:** `TARGET.md` l. 21 matches `costs3.tex` ll. 358–363 word-for-word.
- **Definitions & cost models:** `costs3.tex` ll. 120–161 define `V = (i+1)/2 [[1, -i], [-i, 1]]`, `V^+ = V^{-1}`, `NCV-111` `(1,1,1,1)`, `NCV-012` `(0,1,2,2)`, and `NCV-155` `(1,5,5,5)` for `(NOT, CNOT, cV, cV^+)`. Matches `PROOF.md` identically!
- **Scope note:** `PROOF.md` refutes the conjecture unconditionally for **optimal `NCV-012`** (and trivially for arbitrary non-optimal circuits via `CNOT = cV^2`) on the 5-wire ancilla-free reversible function `g_4`, even allowing arbitrary input-dependent phases `e^{iθ(x)}` and free `NOT` gates. Optimality of `C*` under `NCV-111`/`NCV-155` (where `n_cV=6, n_C=2` ties cost `8`/`40`) and circuits with extra ancillas are explicitly disclaimed in `PROOF.md` §Scope Caveats.

## 2. Independent Exact Verifiers (Python + Double Exhaustive C++ `Z[i]` MITM)
1. **Independent Python verifier (`notes/check-2-verify.py`, zero floats):**
   - Command: `.venv/bin/python -B -W error -u targets/mm-0511008-ncv-mod3/notes/check-2-verify.py`
   - Result: exit `0`, `PASS`. Verified `V/V^+/X` matrix algebra, exact `32×32` unitary equality `C* == g_4` (phase `+1`, `n_cV=5`, `n_C=3`, `NCV-012=13`), `s-(s mod 2) ≡ 2 C(s,2) (mod 4)`, NOT-pushing identities, Lemmas 1–3, **all 62 affine hyperplanes of `F_2^5`** (`e_2` non-affine on every one) + `(J_4 - I_4)^2 ≡ I_4 (mod 2)`, `g_4` input-`a` dependencies, exact `2520` target-sequence count, primality of `P_1 = 998244353`, `i^2 ≡ -1 (mod P_1)`, and norm bound `4^4 = 256 < P_1`.
2. **Author's `verify.py` (zero floats):**
   - Command: `.venv/bin/python -B -W error -u targets/mm-0511008-ncv-mod3/verify.py`
   - Result: exit `0`, `ALL VERIFICATIONS PASSED.`.
3. **Author's `notes/prove_ncv012.cpp` re-compiled & re-run (`g++ -O3 -std=c++17 -Wall -Wextra`, 0 warnings; `P_1 = 998244353`, `L=3, R=4`, `xm` on left):**
   - Positive control (`C*`, `xm=26`): `PASS`.
   - `w0=1, 2, 3` (`task-285`): `1890/1890` seqs, `hits=0, partial_fp=0` (stopped at 600s default timeout during `w0=4`).
   - `w0=4` (`task-366`, scratch copy with `w0=4..4`): `630/630` seqs, `hits=0, partial_fp=0`.
   - Total: **`2520/2520` seqs, `hits=0, partial_fp=0`**.
   - *(Code note: `prove_ncv012.cpp` l. 277 omits polarity flips on `gmid, r2, r1, r0` inside the `if (ok)` `fullok` check — harmless because `ok` never triggers, `partial_fp=0`.)*
4. **Independent from-scratch `notes/check-2-mitm.cpp` (`g++ -O3 -std=c++17 -Wall -Wextra`, 0 warnings; different prime `MOD_P = 1004535809`, different split `L=4, R=3`, `xm` pushed onto right side `|g_4(x) ⊕ xm>`):**
   - Positive control (`C*`, `xm=0` and pushed-mask `xm=18`): `PASS`.
   - `w0=1, 2` (`task-299`): `1260/1260` seqs, `hits=0, partial_fp=0`.
   - `w0=3` (`task-369`): `630/630` seqs, `hits=0, partial_fp=0`.
   - `w0=4` (`task-395`): `630/630` seqs, `hits=0, partial_fp=0`.
   - Total: **`2520/2520` seqs, `hits=0, partial_fp=0`**.
