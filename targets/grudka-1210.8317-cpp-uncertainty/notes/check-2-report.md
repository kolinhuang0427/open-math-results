# `check-2` Verification Report — `targets/grudka-1210.8317-cpp-uncertainty`

- **Verdict:** **`PASS`** (0 blocking defects; 1 numerical typo in `PROOF.md` L68 `Remark 2` parenthetical + 1 tiny `verify.py` comment note below)
- **Date:** `2026-12-20`
- **Primary source verified verbatim:** `tools/.arxiv_cache/eprint/1210.8317.src` → `main.tex` (`arXiv:1210.8317v2`, *Phys. Rev. A* **88**, 032106, 2013, `doi:10.1103/PhysRevA.88.032106`):
  - `L108` footnote: all logarithms base `2` (changing base scales both sides equally).
  - `L174, L187–201` (`\label{cpp}`): matches `TARGET.md` L15–31 verbatim.
  - `L213` (Table I): matches `TARGET.md` L35 verbatim.
  - Note: for MUBs (`|<a|a'>| = |<b|b'>| = 1/sqrt(d)`), `c'' = d^4` and `log c'' - 2 log d = 2 log d`, confirming the sign and factor in `main.tex`.
- **`CHARTER.md` L15 compliance:** **YES.** Disproves Eq. (10) (`\label{cpp}`, `p = 1/2`) unconditionally at the minimal dimension $d = 2$ with a **pure maximally entangled** two-qubit state, all **four bases pairwise distinct**, and all 16 terms of $c''$ strictly positive/finite (non-singular). Remark 1 also exhibits a separable CQ counterexample at $d = 2$, and Remark 2 shows the gap grows as $\frac{1}{2}\log d - O(1) \to +\infty$ for $d \ge 4$.

## Independent Exact Verification (Zero Float)

Written independently from `main.tex` + `PROOF.md` before reading `verify.py`:
`/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_grudka1210.py`
Command: `.venv/bin/python -B -W error -u .../check2_grudka1210.py` — **exit `0`**, AST spotless (`lines=403, bad=[]`, zero floats, zero `ast.Div`, zero `ast.Pow`, zero `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`; fixed-point integer bracketing at `SCALE = 10^40`).

- **Theorem 1 ($d = 2$, distinct, non-singular, maximally entangled):**
  - All 5 Pythagorean identities, orthonormality of $A^{(1)}, A^{(2)}, B^{(1)}, B^{(2)}$, all 6 pairwise overlaps strictly in $(0, 1)$, $M^T M = MM^T = NI_2$, exact $A^{(1)T}MB^{(1)}$ and $A^{(2)T}MB^{(2)}$, exact $P^{(1)} = P^{(2)}$ with $q = 59049/3125050$ and uniform marginals $(1/2, 1/2)$: **PASS**.
  - Pure-integer series certification (`SCALE = 10^40`): `LHS` $\in [1.198877, 1.198878]$ nats (`1.729615` bits), `RHS` $= 1.153956\dots$ nats (`1.664807` bits), **`gap = +0.044921 nats (+0.064808 bits) > 0`**: **PASS**.
- **Remark 1 ($d = 2$, separable CQ state, $q = 1/50$):** exact half-angle identity and `gap = +0.121911 nats (+0.175880 bits) > 0`: **PASS**.
- **Remark 2 ($d = 4$, exact rational unitary $B^{(2)} = I_4 + \frac{e^{it}-1}{4}J_4$ with $e^{it/2} = \frac{60+11i}{61}$, $t \approx 0.362$):** verified unitarity of $B^{(2)}$ and $W$, exact $P^{(1)} = P^{(2)}$ with uniform marginals, and certified pure-integer violation **`gap = +0.286589 nats (+0.413461 bits) > 0`**: **PASS**.

## Author `verify.py` & External AST Audit

- `.venv/bin/python -B -W error -u targets/grudka-1210.8317-cpp-uncertainty/verify.py` — **exit `0`**.
- External AST audit: `verify.py lines= 341 bad= [('import', 16, 'math'), ('name', 25, 'math'), ('name', 64, 'math')]` — confirmed strictly integer `math.gcd` (L25) and `math.isqrt` (L64); zero floats, zero complex, zero `ast.Div`, zero `ast.Pow`, zero `pow`/`float`/`complex` calls.
- Verified `verify.py`'s `ln_gt1_bounds` geometric tail (L107–109), floor rounding signs (L180–181, L184–185), and `rat_sqrt_bounds` (L58–67) are all rigorously directed.

## Minor Notes (Non-Blocking; fix #1 before reporting)

1. **`PROOF.md` L68 (`Remark 2` parenthetical numbers for $t = 0.35$):** The asymptotic scaling $\mathrm{LHS} - \mathrm{RHS} = \frac{1}{2}\log d - O_t(1) \to +\infty$ is 100% sound (and our exact rational $d=4, t\approx 0.362$ check gives `+0.4135` bits), **but** the four parenthetical floats at $t = 0.35$ appear to have used $t$ instead of $t/2$ in the state $W$ (too small by ~0.22–0.31 bits!). Exact values for `t = 0.35` with `W = I_d + ((e^{-it/2}-1)/d)J_d`:
   - `d = 4`: `lhs = 3.8800, rhs = 3.4820, gap = +0.3980` bits (printed `+0.0898`);
   - `d = 5`: `lhs = 4.5352, rhs = 4.0145, gap = +0.5207` bits (printed `+0.2329`);
   - `d = 6`: `lhs = 5.0711, rhs = 4.4436, gap = +0.6276` bits (printed `+0.3632`);
   - `d = 8`: `lhs = 5.9167, rhs = 5.1108, gap = +0.8058` bits (printed `+0.5884`).
   (Also note $H(P^{(1)}|A) = O_t((\log d)/d) = o(1)$, even tighter than $O_t(1)$.)
2. **`verify.py` L299:** comment mentions `R(b/2)^T R(b) = R(b/2)` while the line checks `cos2_half + sin2_half == 1` (purely cosmetic; half-angle identity is exact).
