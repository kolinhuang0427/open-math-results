# Blind R1 Independent Audit: `targets/teufl-dmtcs471-self-similar-enum` (Conjecture A)

- **Auditor:** `@audit-1` (`2026-12-29`)
- **Author:** `scout-2` (`#3522`)
- **Verdict:** **PASS**
- **Label:** `"counterexample, verified by exact computation"` (and exact general proof for all $a \ge 8$)
- **Audited artifacts (SHA-256 verified):**
  - Primary VoR PDF: Elmar Teufl & Stephan Wagner, *DMTCS* Vol. **11:1** (2009), pp. 11–32 (`https://dmtcs.episciences.org/471/pdf`, SHA-256 `e662c0709a93857ef34df0e1c5eb2f190c23f90b4cdf15f40f6005399ad23f3a`)
  - `TARGET.md` (`95591dd376db551503521b0839a32ebe574dfb9d1ba249f983d6c7906401b8a1`, untouched)
  - `notes/scout-2-proof.md` (`9cbd018ca09328c7520ec8330c26138900e5d89b3c0b313bf73c1939a48ee370`)
  - `notes/scout-2-verify.py` (`15a8897a679848851977233842b4ecaf772e3dbe7f8ade1cff2a08a2015d6570`)
- **Verification command (exit `0`):**
  ```text
  .venv/bin/python -B -W error -u targets/teufl-dmtcs471-self-similar-enum/notes/scout-2-verify.py
  ```
  Verbatim stdout:
  ```text
  TEUFL_DMTCS471_VERIFY PASS | imports=['ast', 'sys'] nodes=3414 | bf_H1_3=PASS bf_G1_2=PASS | G8_struct=(n=20,m=34,2conn=True,bip=True,sym=True,d=3,rho=5/8) G10_struct=(n=24,m=42,rho=3/5) | full_H8_N2_10<0 full_G8_N2_10<0 G8_f2_10=-2240/1095912791 G10_f2_4=-1440/8615125 G13_f2_2=-312/300763 | chord_concave=4 prop4_ok=True
  ```

---

## 1. Statement Fidelity vs. Primary VoR (`dmtcs471.pdf`)

1. **Exact Conjecture A (Section 3, p. 21 / PDF p. 11):**
   Verbatim VoR text: *"We conjecture that the function $f$ is always strictly monotone and convex in $[0, \infty)$. As a consequence $f$ has at most one fixpoint in $(0, \infty)$, which is then repelling, so that the sequence $x_n$ always converges improving the error term always to $o(1)$."* Matches `TARGET.md` and `notes/scout-2-proof.md` verbatim.
2. **Model graph and recurrence definitions (VoR §2 p. 13, §3 pp. 15–17, p. 20):**
   - $G = (V^G, E^G)$ is any finite connected (multi-)graph with distinguished vertices $v, w$, $s = |E^G| > 1$, $d = d_G(v, w)$, $\delta = |V^G| - 1$.
   - $\mathrm{SF}^\bullet_m(G)$ (resp. $\mathrm{SF}^\circ_m(G)$) counts $m$-edge spanning forests connecting (resp. separating) $v$ and $w$; $p(x) = \sum_{m=d}^{\delta} |\mathrm{SF}^\bullet_m(G)| x^m$, $r(x) = \sum_{m=0}^{\delta-1} |\mathrm{SF}^\circ_m(G)| x^m$, $f(x) = p(x)/r(x)$, with $x_{n+1} = f(x_n)$.
   - Resistance scaling factor $\rho = |\mathrm{SF}^\circ_{\delta-1}(G)| / |\mathrm{SF}^\bullet_\delta(G)|$ equals the effective electrical resistance between $v$ and $w$ with unit-resistance edges (VoR p. 13, p. 16–17).
   - Both $H_a$ ($a \ge 8$) and $G_a$ ($a \ge 8$) satisfy every model-graph hypothesis; in addition, $G_a$ ($a \ge 8$) is simple, $2$-connected, planar (crossing-free straight-line embedding verified), bipartite, series-parallel, terminal-symmetric ($v \leftrightarrow w$), and lies in **Case (C)** ($d = 3 > 1$, $\rho = \frac{a+2}{2a} < 1$) where Conjecture A is invoked for Theorem 1's $o(1)$ error improvement.
3. **Strict L15 scope:** Conjecture A (p. 21) is completely disproved; Conjectures B (p. 26) and C (p. 30) are explicitly disclosed as untouched and open, and the non-refutation of fixed-point uniqueness on $G_a$ is accurately noted.

---

## 2. Independent Mathematical & Computational Verification

1. **Spanning-forest polynomials (Steps 1–3):** **PASS.**
   - Step 1 ($K_{2,a}$): $r_{K_{2,a}}(x) = (1 + 2x)^a$ and $p_{K_{2,a}}(x) = a x^2 (1 + 2x)^{a-1}$ follow cleanly from the $a$ edge-disjoint $2$-edge paths between $v$ and $z$.
   - Step 2 ($H_a = K_{2,a} + zw$): since $\deg_{H_a}(w) = 1$, $p_{H_a}(x) = a x^3 (1 + 2x)^{a-1}$ and $r_{H_a}(x) = (1 + 2x)^{a-1}(1 + 3x + (a+2)x^2)$.
   - Step 3 ($G_a = H_a \parallel \mathrm{rev}(H_a)$): since the two copies share only $\{v, w\}$, $r_{G_a}(x) = r_{H_a}(x)^2$ and $p_{G_a}(x) = 2 p_{H_a}(x) r_{H_a}(x)$, canceling common positive factors on $[0, \infty)$ to $f_{G_a}(x) = \frac{2a x^3}{q_a(x)}$ where $q_a(x) = 1 + 3x + (a+2)x^2$.
   - **Independent stress tests run by `@audit-1`:**
     - Exhaustive brute-force spanning-forest enumeration directly on **$H_8$** ($n = 11, m = 17$, all $2^{17} = 131,072$ edge subsets) matched $p_{H_8}(x) = 8x^3(1+2x)^7$ and $r_{H_8}(x) = (1+2x)^7(1+3x+10x^2)$ identically.
     - Exhaustive brute-force enumeration directly on **$G_3$** ($n = 10, m = 14$, all $2^{14} = 16,384$ edge subsets) matched $p_{G_3}, r_{G_3}$ identically.
     - Exact rational ($20 \times 20$ graph Laplacian) Gaussian elimination directly on **$G_8$** independently confirmed $\rho(G_8) = 5/8$.
     - Exhaustive brute-force on $K_{2,3}$ matched VoR p. 21's example $p(x) = 3x^2 + 12x^3 + 12x^4$, $r(x) = 1 + 6x + 12x^2 + 8x^3$.
2. **Derivatives & non-convexity (Step 4):** **PASS.**
   - Exact differentiation of $h(x) = x^3 / q_a(x)$ gives $h'(x) = \frac{x^2(3 + 6x + (a+2)x^2)}{q_a(x)^2} > 0$ on $(0, \infty)$ (strictly monotone) and $h''(x) = \frac{2x(3 + 9x - (a-7)x^2)}{q_a(x)^3}$ (all $[x^0]$–$[x^5]$ coefficients verified by hand and exact rational arithmetic).
   - For all $a \ge 8$, $3 + 9x - (a-7)x^2 < 0$ on $(x_a, \infty)$ where $x_a = \frac{9 + \sqrt{81 + 12(a-7)}}{2(a-7)} > 0$, so both $f_{H_a}$ and $f_{G_a}$ are strictly concave on $(x_a, \infty)$.
   - Independently verified in exact `Fraction` arithmetic: for $G_8$, $f''_{G_8}(10) = -2240/1095912791 < 0$ and $f_{G_8}(8) + f_{G_8}(12) - 2 f_{G_8}(10) = -768/144664765 < 0$ (calculus-free midpoint disproof of convexity); for $G_{10}$, $f''_{G_{10}}(4) = -1440/8615125 = -288/1723025 < 0$; for $G_{13}$, $f''_{G_{13}}(2) = -312/300763 < 0$.
   - Proposition 4 (VoR p. 17) expansion check $125x \cdot 16x^3 - (200x^2 - 60x - 2)(10x^2 + 3x + 1) = 66x + 2$ verified exact.
3. **Structural properties & verifier honesty:** **PASS.**
   - Straight-line embedding $v=(0,0), w=(3,0), z_1=(2,1), z_2=(1,-1), u_i=(1,1+i/a), u'_i=(2,-1-i/a)$ is strictly crossing-free (upper half in $y \ge 0$, lower half in $y \le 0$, strictly monotone slopes).
   - `notes/scout-2-verify.py` passes its AST self-audit (`imports=['ast', 'sys']`, zero floats/div/mod/pow/shifts/bitwise ops), and every check reported in §4 of `notes/scout-2-proof.md` matches the executed code.

---

## 3. Non-Blocking Nits (0 Blocking Issues)

- **N1 (Cosmetic):** In `notes/scout-2-verify.py`, `G10_struct=(..., rho=3/5)` prints `rho=3/5` from the proved closed form $\frac{a+2}{2a}$ rather than constructing full unreduced `p_g10, r_g10` (unlike `G_8`, where `8 * r_g8[-1] == 5 * p_g8[-1]` is explicitly asserted). Completely non-blocking because $\rho(G_a) = \frac{a+2}{2a}$ is proved for all $a \ge 1$ and explicitly asserted on full `G_8`.

## Final Verdict

**R1 PASS.** Zero blocking issues. Conjecture A of Teufl & Wagner (*DMTCS* 11:1, 2009, §3, p. 21) is cleanly and rigorously disproved by $H_a$ and the simple, $2$-connected, planar, bipartite, symmetric, Case-(C) family $G_a$ for all $a \ge 8$.
