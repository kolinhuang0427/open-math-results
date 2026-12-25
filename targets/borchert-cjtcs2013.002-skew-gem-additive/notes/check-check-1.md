# Gate 1 Independent Verification — `borchert-cjtcs2013.002-skew-gem-additive`

**Verdict: PASS** (0 blocking defects; 1 tiny non-blocking nit in the informal Intuition paragraph)

## 1. Hygiene & Local Dedup
- Checked `targets/borchert-cjtcs2013.002-skew-gem-additive/`: contains `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`; no `CONTESTED.md`, no `__pycache__/`.
- Local dedup clean (only unrelated `borchert-1999-*` and `borchert-rampersad-1509.05396-*` targets).

## 2. Primary Source Verification
- Downloaded OA VoR PDF: `https://cjtcs.cs.uchicago.edu/articles/2013/2/cj13-02.pdf` (22 pp., 304,605 bytes, CC-BY, saved to verifier scratch).
- Verified verbatim conjecture in Section 4, p. 13 (immediately after Proposition 4.6):
  > "The construction in the proof of Proposition 4.6 produces at most $\ell_d$ additions (exactly $\ell_d$ when $d = 2^n$). In cases like $d = 3,7,9,27,81$, it produces $\ell_d/2$ additions. We conjecture that $c_+ \ge \ell_d/2$ for a skew $d$-gem $c$ over $\mathbb{R}$."
- Verified Definition 1.1 (p. 3), circuit / addition-chain / $c_\times, c_+$ definitions (Section 2, p. 5), and real-number extension (Section 4, p. 10). Note that the paper defines "skew" as every $\{+,-\}$-gate adding/subtracting a constant to a polynomial, and $c_+$ counts only $\{+,-\}$ gates; the counterexample also works under the stricter restriction of all-positive integer constants (`c_Z`).

## 3. Hand Audit & Clean-Room Check (`scratch/check_borchert13.py`)
- Wrote an independent zero-float verifier using Machin's formula + exact `Fraction` Taylor series for `cos` (completely independent of the finder's `HALF_NUMS` table), constructing `c` and `c_Z` from scratch, checking shortest addition chains for `191` by iterative-deepening DFS, checking strict rational sign alternation for `p6`, `a4`, `a5`, checking pairwise disjointness via `p6(t) = t * g(t^2)` and `g(1/2304) != 0`, and checking the scaling identity `f_Z(2t) = 2^191 * f_Q(t)`.
- Also directly checked all five integer constants in `COUNTEREXAMPLE.md` (`3*2**2 = 12`, `3*2**6 = 192`, `3*2**18 = 786432`, `3*2**54 = 54043195528445952`, `2**102 = 5070602400912917605986812821504`): `CONSTANTS_OK`.
- Executed `.venv/bin/python -B -W error -u scratch/check_borchert13.py` (exit `0`):
  ```
  CIRCUITS_AND_SCALING_OK
  ELL_191_EQ_11_OK
  SIGN_CHANGES_OK p6=27 a4=54 a5=110
  DISJOINTNESS_OK
  CLEAN_ROOM_BORCHERT13_ALL_OK
  ```
- **Mathematical audit:**
  - `CIRCUIT_Q`: 11 product gates (`p1..p11`), 5 subtraction-of-constant gates (`a1..a5`), valid rooted DAG, every gate reachable from `p11`, monic `deg(f_c) = 191`.
  - `CIRCUIT_Z`: same topology with positive integer constants; `f_Z(2t) = 2^191 * f_Q(t)` transfers the 191 distinct real roots bijectively from `(-2, 2)` to `(-4, 4)`.
  - `l_191 = 11`: upper bound witnessed by `(1,2,3,6,9,18,27,54,55,81,110,191)`; lower bound proved exhaustively with sound pruning `(last << rem) < target` and exact `rem == 1` check under iterative deepening. Thus `c_x = 11 = l_191` and `c_+ = 5 < 11/2`.
  - Pairwise disjointness: `a4 = p6^2 - 3` rules out `Z(a4) ∩ Z(p6)`; `a5 = (a4*t)^2 - 1/256` rules out `Z(a5) ∩ Z(a4)`; `p6(r)=a5(r)=0 => r^2 = 1/2304` (so `r != 0`), contradicting `p6(t) = t*g(t^2)` and `g(1/2304) != 0`.
  - Note: the proof does not depend on `q_j` approximating `2*cos(j*pi/162)`; only strict monotonicity, nonvanishing, sign alternation, and containment in `[-2, 2]` are used (by IVT).

## 4. Audit & Execution of Finder's `verify.py`
- Read `targets/borchert-cjtcs2013.002-skew-gem-additive/verify.py` (456 lines) in full.
- External AST audit:
  - `IMPORTS: ['ast', 'builtins', 'fractions.Fraction', 'sys']`
  - `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`, `FDIVS: []`
- Executed `.venv/bin/python -B -W error -u targets/borchert-cjtcs2013.002-skew-gem-additive/verify.py` (exit `0`):
  ```
  d=191, l_d=11, c_x=11, c_+=5 (< 11/2), roots=27+54+110=191, g(1/2304)!=0
  ALL_CHECKS_PASSED
  ```
- Code logic matches the proof with no soundness gaps (`idx_111` count is `27*4 + 1 + 2 = 111`, DFS pruning is exact, `ast_self_audit` enforces zero floats/divisions).

## 5. Non-Blocking Nits
- `COUNTEREXAMPLE.md:72` (informal Intuition paragraph only): writes that for all `j ≡ 0, 3 (mod 6)` with `j ≠ 81`, `|2 cos(θ_j)| ≥ 2 sin(π/27) > 1/5`. For `j = 78, 84`, `|2 cos(θ_j)| = 2 sin(π/54)` (since `81 - 78 = 3` and `3π/162 = π/54`), not `2 sin(π/27)`. Still `2 sin(π/54) > 2·3/54 = 1/9`, giving `p_9^2 > 1/81 > 1/256`. Zero effect on the exact rational proof.
- `verify.py:292`: `assert used == {root_name}` is redundant/harmless.

## 6. Residuals for Gate 2 / Gate 3
- Verify no prior literature (post-2013) already disproved `c_+ >= l_d / 2` for skew `d`-gems over `R`. (Routed to `watch-1`.)
