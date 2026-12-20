# `check-3` Independent Verification Report — `deloera-kim-onn-santos-0709.2189-axial-diameter`

**Verdict:** **`PASS`** (zero defects, zero blocking or non-blocking errors)  
**Target:** `targets/deloera-kim-onn-santos-0709.2189-axial-diameter` (`arXiv:0709.2189v1`/`v2`, Sep 2007 / Apr 2009; *JCTA* **116**(8):1306–1325, 2009, `doi:10.1016/j.jcta.2009.03.010`; **19.3 yrs v1 / 17.7 yrs v2**, §2 `Conjecture 2.9` L798–803)  
**Claim:** **`FALSE`** — explicit non-degenerate $3 \times 3 \times 3$ axial transportation polytope $T_{a,b,c}$ with $d = 20$, $f = 27$, $V = 3{,}241$ (all simple deg $20$), and exact $\mathrm{diam}(G(P)) = 6 < 7 = f - d$.

---

## 1. Exact Statement & `CHARTER.md` L15 Verification

Verified verbatim against extracted `tools/.arxiv_cache/eprint/0709.2189v2.src` (`graphs3waytransport.28march2009.tex`):
- **Axial 3-way transportation polytope (L122–131):** Rational non-negative $1$-marginals $x, y, z$, equations $0 \le a_{ijk}$ and $\sum_{j,k} a_{ijk} = x_i$, $\sum_{i,k} a_{ijk} = y_j$, $\sum_{i,j} a_{ijk} = z_k$. Our $a=(4699,2976,4459)$, $b=(1467,1628,9039)$, $c=(3103,1232,7799)$ are strictly positive integers summing to $12{,}134$.
- **Non-degenerate (L174–177):** Simple (every vertex adjacent to dimension many other vertices) and maximal possible dimension $lmn - l - m - n + 2 = 20$.
- **Conjecture (L798–803):** *"If $P$ is a non-degenerate $l \times m \times n$ axial transportation polytope ($l, m, n \geq 3$), then the diameter of its graph $G(P)$ is equal to $f - d$, where $d = lmn - l - m - n + 2$ is the dimension and $f$ is the number of facets of $P$."*
- **Non-claims (`CHARTER.md` L15):** Properly excludes the $m \times n$ Hamiltonian-cycle conjecture (L793–796), Hirsch upper bound $\mathrm{diam} \le f - d$, and quadratic upper bound results.

---

## 2. Proof Audit

- **Reduced equality system & boundedness (L27–30):** $\sum a = \sum b = \sum c = 12{,}134$, so the $j=2$ and $k=2$ equations follow identically from the remaining $7$ equations; $0 \le x_{ijk} \le \min\{a_i, b_j, c_k\}$ gives boundedness. **Exact.**
- **Completeness, non-degeneracy, dimension (L32–42):** Starting from $B_0 = (3,7,8,11,15,17,26)$, exact linear solves certify $|\mathcal{C}| = 3{,}241$ strictly positive non-degenerate bases ($\det A_B \ne 0$, zero ratio ties across all $64{,}820$ pivots, $20$ distinct adjacent bases per vertex). Tangent cone at each simple vertex has exactly $20 = d$ extreme rays, all staying inside $\mathcal{C}$, and Bland's anti-cycling simplex method minimizing $\sum_{e \notin B_0} x_e$ connects every vertex of $P$ to $v_{B_0}$, ruling out hidden vertices; moving from $v_{B_0}$ along the $20$ non-basic coordinates gives $21$ affinely independent points, so $\dim(P) = 20 = d$. **Exact.**
- **Exact facet count $f = 27$ (L44–45):** Every coordinate $e \in \{0..26\}$ is absent from $\ge 452$ bases (and present in $\ge 385$). Picking $B \in \mathcal{C}$ with $e \notin B$, $v_B$ plus the $19$ neighbors obtained by entering $f \notin B \cup \{e\}$ (each with strictly positive step $\lambda_f > 0$ and $x_e = 0$) are $20$ affinely independent points in $P \cap \{x_e = 0\}$, proving $\dim(P \cap \{x_e = 0\}) = 19 = d - 1$. **Exact.**
- **Exact diameter (L47–52):** All-pairs BFS across all $3{,}241$ vertices gives $\mathrm{diam}(G(P)) = 6 < 7 = f - d$ (`559,606` unordered pairs at distance $6$). **Exact.**
- **Structural remark (L56–59):** $b_2 + c_2 - 12{,}134 = 4{,}704 > 4{,}699 = \max a$ forces $|B \cap \{8,17,26\}| \ge 2$ for every vertex, and $a_j + a_k \ge 7{,}435 \ge 4{,}704$. **Exact.**

---

## 3. Raw Verification Outputs

### Author `verify.py`
Command: `.venv/bin/python -B -W error -u targets/deloera-kim-onn-santos-0709.2189-axial-diameter/verify.py` (exit `0`):
```text
PASS: AST self-audit (zero float, zero complex, zero Div/Pow/pow)
PASS: Exact Bareiss enumeration V=3241, simple deg=20, f=27 (min_absent=452, min_present=385)
PASS: Exact all-pairs bitmask BFS diam=6 < 7 = f-d (pairs_at_6=559606)
ALL SUITES PASSED
```
AST audit note: `EXT_AST_BAD= [('Name', 14, 'float'), ('Name', 14, 'complex')]` (benign `isinstance(node.value, (float, complex))` inside `ast_self_audit`; zero float/complex arithmetic, literals, `Div`, `Pow`, or `pow`).

### Independent clean-room `check3_deloera_verify.py`
Script: `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_deloera_verify.py` (independent exact `fractions.Fraction` $7 \times 7$ matrix inversion checking all $9$ original marginal equations, plus independent list-based BFS without bitmasks).  
Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_deloera_verify.py` (exit `0`):
```text
[OK] Exact Fraction 7x7 inversion: V=3241, simple deg=20, f=27 (min_abs=452, min_pres=385).
[OK] Exact list-BFS diameter=6 < 7 = f-d, pairs_at_6=559606.
[OK] Self-AST clean (Div=0, Pow=0, float=0).
```
