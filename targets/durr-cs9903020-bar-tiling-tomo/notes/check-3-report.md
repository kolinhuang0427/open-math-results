# check-3 Verification Report — `targets/durr-cs9903020-bar-tiling-tomo/`

**Verdict: `PASS`**  
**Verifier:** `check-3` (`gemini-flash-next`, independent mechanical & statement verifier)  
**Date:** 2026-12-20  
**Target files inspected (unmodified):** `TARGET.md` (147 lines), `PROOF.md` (276 lines), `verify.py` (937 lines).

---

## 1. Exact Primary-Source & Statement Verification (`CHARTER.md` L15)

Primary eprint sources were extracted directly from `tools/.arxiv_cache/eprint/cs_9903020.src` (`bars02.tex`, 832 lines) and `tools/.arxiv_cache/eprint/0904.3169.src` (`nphard3Gutter.tex`, 1061 lines) into `scratch/durr/` and compared verbatim against `TARGET.md` and `PROOF.md`:

1. **`arXiv:cs/9903020v3` (`bars02.tex`)**:
   - **Table L147–155:** Matches verbatim — `tiling of a given sub-grid` (`NP-hard` / `NP-hard`), `general problem` (`open` / `open`), `$\sub m$ is a uniform vector` (`quadratic algorithm` / `open`), `$\sub n$ is also a uniform vector` (`algebraic characterization` / `algebraic characterization`).
   - **§Definitions L164–204:** Matches verbatim — $R_{a\times b} = \{0,\dots,a-1\}\times\{0,\dots,b-1\}$, $T_{a\times b} = \mathbb{Z}_a\times\mathbb{Z}_b$, columns left-to-right, rows top-to-bottom, horizontal bar $R_{h\times 1}$, vertical bar $R_{1\times v}$, input $(\underline{m},\underline{n}) \in \mathbb{N}^a \times \mathbb{N}^b$ and $h,v \ge 1$ (`0` entries allowed in $\mathbb{N}$), projections counting vertical bars per column ($m_i$) and horizontal bars per row ($n_j$).
   - **Theorem `prop:unif-torus` L243–248:** Assumes $a,b,h,v,m,n \ge 1$, tillable iff $ab = amv + bnh$.
   - **§Concluding remarks L720–729:** Matches verbatim — $c_i = b - (v m_i + c_{i-h+1} + \dots + c_{i-1})$ and separation iff $c_{i-h+2} + \dots + c_i = 0$.
   - **Scope check:** `Theorem 1` and `Theorem 2` prove $\mathsf{NP}$-completeness for every fixed $(h,v)$ with $\max(h,v) \ge 3, \min(h,v) \ge 2$ (strictly implying the `general problem` where $h,v$ are part of the input, and strongly $\mathsf{NP}$-complete since all generated projections are polynomially bounded in $P,Q,h,v$). `Theorem 3` covers all $a,b,h,v \ge 1$ with uniform $\mathbf{m}$ (including $m=0$ and $n_j=0$) and arbitrary $\mathbf{n}$.

2. **`arXiv:0904.3169v1` (`nphard3Gutter.tex`)**:
   - **§1 3-Color Tomography L80–86:** Matches `PROOF.md` L131 literally ($\sum_c \rho^c_x = Q$, $\sum_c \sigma^c_y = P$, $\sum_x \rho^c_x = \sum_y \sigma^c_y$, with $P,Q \ge 1$).
   - **§Tiling Tomography L613–626:** $T_1 = 1\times h$ (horizontal, $1$ row $\times$ $h$ cols), $T_2 = v\times 1$ (vertical, $v$ rows $\times$ $1$ col); projections $(r^1,s^1,r^2,s^2) = (\mathbf{n},\mathbf{c},\mathbf{d},\mathbf{m})$ match `PROOF.md` L23 and L136 (up to 0-based vs. 1-based indexing; primary paper L618 has a harmless swapped-bound typo `1<=i<=n, 1<=j<=m` contradicted by L615/L623–625).
   - **§Rectangular tiles L647–683:** Coprime scaling reduction L653–660 (`gcd(p_1,p_2) = gcd(q_1,q_2) = 1`; primary paper L655 writes `i mod d = 1` for 1-based indexing), Case 1 $p_1=p_2=1$ (`Theorem \ref{alg}`), Case 2 $p_1=q_2=1, p_2=q_1=2$ (dominoes, Thiant 2006), Case 3 $p_1=q_2=1, p_2 \ge 2, q_1 \ge 3$ (open; first author conjectures NP-hard, other two conjecture P), Case 4 $p_1,q_1 \ge 2$ (`Theorem \ref{tiling-np-hard}`). Under swapping $T_1 \leftrightarrow T_2$ and row-column transposition, Case 3 is precisely $h = q_1 \ge 3, v = p_2 \ge 2$ (and its transpose $h \ge 2, v \ge 3$).
   - **Explicit non-claims (`TARGET.md` L138–140, `PROOF.md` L272–275):** Appropriately exclude `(h=1,v)` and `(h=2,v=2)` on rectangles, fixed `(h=2,v=2)` / `(h=1,v)` on tori with non-uniform $(\mathbf{m},\mathbf{n})$, and the non-rectangular tile conjecture (`0904.3169v1` L639–642).

No synonym shifts, quantifier weakenings, or hidden domain restrictions found.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **§1 & Lemma 1 (L11–30):** Exact. Both recurrences hold for all $h,v \ge 1$ (empty sum for $h=1$ or $v=1$; $c_k=0$ for $k<0$). Horizontal bars cross between columns $i$ and $i+1$ iff starting in $\{i-h+2,\dots,i\}$ (empty if $h=1$), so zero crossings iff $\sum_{k=i-h+2}^i c_k = 0$ by nonnegativity. Linear-time equivalence between 2-vector $(\mathbf{m},\mathbf{n})$ and 4-vector $(r^1,s^1,r^2,s^2)$ holds (computing via sliding-window sums and rejecting on negative or out-of-range starts / mismatch).
- **§2.1 Block Gadgets (L39–87):** For all $h \ge 3, v \ge 2$, $0 < 2 \le h-1 < h < h+1 < 2h$ and $0 < 1 \le v-1 < v < 2v-1$, ensuring the claimed overlap/disjointness relations and unique columns $\{0, h, 2h\}$. All three partitions $\bar{M}^R, \bar{M}^Y, \bar{M}^G$ of $R_{(2h+1)\times 2v}$ and every entry of $\mathbf{m}, \mathbf{n}, \mathbf{c}, \mathbf{d}, \Psi$ (including boundary case $h=3, v=2$) check out identically.
- **Lemma 2 (L89–124):** Under `(S1)` and `(S2)`, only $\{V_0, V_1, V_v\}$ can appear as vertical bars, producing exactly 5 disjoint subsets mapping bijectively onto the 5 profiles $\mathcal{P} = \{\mathbf{1}, \mathbf{0}, \mathbf{u}_1, \mathbf{u}_0, \mathbf{u}_v\}$. Table entries ($m(w), w_0, w_v, w_{2v-1}, w_v - w_{2v-1}$), facts `(F1)` and `(F2)`, overlap inequalities $x_j+y_j \le 1$, $y_j+z_j \le 1$, uniqueness of $B$ from $(x,y,z)$ (bijectivity of vertical bar subsets onto $\mathcal{P}$), and all 5 cases for $y \in \mathcal{P}$ are airtight.
- **Theorem 1 & Corollary 1 (L126–173):**
  - $\mathsf{NP}$ membership: $ab \le (a+b)^2$ polynomial even under binary entry encoding; check takes $O(ab)$ time.
  - Completeness: direct block substitution.
  - Soundness cross-boundary induction: for $I = y(2h+1)+i$ with $y \ge 1$ and $0 \le i < u \le h-1$, $I-u = (y-1)(2h+1)+i'$ with $i' \in \{h+2,\dots,2h\}$, where $c_{i'}(\bar{M}^c) = 0$ for all $c \in \{R,Y,G\}$; symmetrically for $d^*$ with $j' \in \{v+1,\dots,2v-1\}$ (disjoint from $\{0,1,v\}$). Thus Lemma 1 forces $c(\mathcal{T}) = c^*, d(\mathcal{T}) = d^*$, zero crossings across all block boundaries, and by nonnegativity `(S1)+(S2)` on every individual block $B_{x,y}$.
  - Global $\Psi$ sum equals $\sum_c N_c \Psi(\bar{M}^c) = 0$, forcing $\Psi(B_{x,y}) = 0$ and $B_{x,y} \in \{\bar{M}^R,\bar{M}^Y,\bar{M}^G\}$ everywhere.
  - Exact color recovery from $n_{x(2v)+v}, n_{x(2v)+2v-1}, m_{y(2h+1)+0}, m_{y(2h+1)+h}$ checks out identically.
  - Corollary 1 covers every coprime pair $(p_1,q_1,p_2,q_2) \in \mathbb{Z}_{\ge 1}^4$ up to swap and transpose (note: $p_1=q_2=1, p_2=1, q_1 \ge 1$ falls into Case 1 $p_1=p_2=1$).
- **Lemma 3 & Theorem 2 (L176–191):** Exact. $b/v = b'/v + 1 \ge 2$ ($v < b$) and $a'/h \ge 1$ ($h \le a' < a$). Column $a'$ is 100% vertical, preventing any horizontal bar from wrapping past column $a'$; each wall row $j \in \{b',\dots,b'+v-1\}$ then forces $\{0,\dots,a'-1\}\times\{j\}$ to be 100% horizontal, preventing any vertical bar in $\{0,\dots,a'-1\}$ from hitting or wrapping across the $v$-row wall. Padding $q = (-Q) \bmod h \in \{0,\dots,h-1\}$ with $q$ all-$R$ columns preserves all 3-color sum constraints and feasibility, yielding $h \mid a' = Q'(2h+1)$ and $v \mid b' = P(2v)$.
- **Theorem 3 (L194–262):**
  - Case $m=0$: $h n_j = a$ for all $j$ (correctly rejects $h > a$ since $a \ge 1$).
  - Case $m \ge 1$: `(C1)` and `(C2)` force $\sum r_j = g a p m = a v m \le a b$, hence $v \le v m \le b$ automatically (so $r_{v-1}$ and $t(u)$ are well-defined). Equivalence $(\star) \iff (\dagger) + \sum_{u=0}^{v-1} y_u = r_{v-1}$ holds including boundary cases $v=1$ and $v=b$. Unrolling $(\dagger)$ along the $g$ cycles of length $q$ ($\gcd(p,q)=1$) gives $\Delta_{c,q} = R_c - R_{(c-1)\bmod g} = 0 \iff$ all $R_c$ equal; combined with $\sum r_j = avm = gapm$, equivalent to `(C2)`.
  - Bézout integrality (L234): $\tilde{y}_c = T/g, \tilde{y}_{(c+tv)\bmod b} = \tilde{y}_c + \Delta_{c,t}$ satisfies $(\star)$, giving $\sum \tilde{y}_j = am \in \mathbb{Z}$ and $\sum \tilde{y}_j = qT + \sum \Delta_{c,t}$, so $qT \in \mathbb{Z}$; with $pT = D \in \mathbb{Z}$ and $\gcd(p,q)=1$, Bézout yields $T \in \mathbb{Z}$.
  - Nonnegativity of $y \in \mathbb{Z}^b$ iff $y_c \ge L_c = \max_{0\le t<q}(-\Delta_{c,t})$ (note $L_c \ge 0$ since $\Delta_{c,0}=0$), solvable with $\sum y_c = T \in \mathbb{Z}$ iff `(C3)` $\sum L_c \le T$.
  - Step 3 placement (L238–258): Both $j \ge v-1$ and $j < v-1$ (including $P_j < r_j$, $P_j = r_j$, $r_j = 0$, $r_j = a$, and $v=b$) yield $I_j = \{(P_j - r_j + \ell)\bmod am : 0 \le \ell < r_j\}$. Since $r_j \le a \mid am$, residues mod $a$ are pairwise distinct (disjointness of vertical bars!), leaving the contiguous circular arc $\{(P_j + \ell)\bmod a : 0 \le \ell < a - r_j = h n_j\}$, tiled by $n_j$ disjoint horizontal bars (and if $n_j > 0$, $h \le h n_j \le a$, so $h > a$ with $n_j = 0$ works cleanly).
  - Runtime/bit-length: $O(a+b)$ integer operations to decide (checking `(C1)–(C2)` forces $0 \le r_j \le a$, keeping all intermediates bounded by $O(ab^2)$, linear in entry bit-length), and $O(ab)$ time to emit the tiling.

### Minor Non-Blocking Notes (No Repair Required)
1. `PROOF.md` L261 (`prop:unif-torus` Remark) checks `(C2)` and `(C3)` explicitly while leaving `(C1)` ($0 < amv/b = a - hn < a$ for $a,b,h,v,m,n \ge 1$) implicit.
2. `PROOF.md` L258 summarizes the $O(a+b)$ computation assuming `(C1)–(C2)` (which guarantees $v \le b$, L220) are verified before computing `T` over $u = 0 \dots v-1$, matching Theorem 3 L204.

---

## 3. Verification Runs (Raw Outputs)

### A. Author `verify.py` + External AST Scan
Command: `.venv/bin/python -B -W error -u targets/durr-cs9903020-bar-tiling-tomo/verify.py` (exit `0`)
```text
[PASS] Suite 1: Verified M^R, M^Y, M^G on 70 (h, v) pairs (3<=h<=12, 2<=v<=8).
[PASS] Suite 2: Full unconstrained 4x7 enumeration (115 tilings, 90 projections) + exhaustive (S1)+(S2) enumeration on 20 (h, v) pairs (all 35 tilings, Psi >= 0, exactly 3 achieve Psi = 0).
[PASS] Suite 3: End-to-end 3-Color -> Rectangle & Torus reductions verified on YES (h=3,4; v=2,3 incl. h nmid Q padding) and tricky GR-feasible 3-color-NO instances (0 tilings).
[PASS] Suite 4: Verified Theorem 3 against independent backtracking on 446 torus instances (398 YES, 48 NO, 0 mismatches), 4 large non-uniform tori (up to 64x48), and 60 prop:unif-torus instances.
ALL SUITES PASSED!
```
External AST scan (`Div`, `Pow`, `float`, `complex`): `EXT_AST_BAD= []`.

### B. Independent Clean-Room Verifier (`check3_durr_verify.py`)
Script: `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_durr_verify.py` (written from scratch without copying author's `verify.py`; zero floats).  
Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_durr_verify.py` (exit `0`)
```text
[PASS] Self-AST: 0 Div/Pow/float/complex nodes.
[PASS] Part 1-2: 48 (h,v) gadget pairs verified; Lemma 2 exhaustive on 7 pairs (35 tilings, 3 zeros each); unconstrained R_7x4=115 tilings, 90 projections, Lemma 1 exact.
[PASS] Part 3: YES reductions (h=3,4,3,5; v=2,2,3,3), GR-feasible 3-color-NO 3x3 ({'R': [0, 1, 2], 'Y': [1, 2, 0], 'G': [2, 0, 1]}, {'R': [0, 1, 2], 'Y': [2, 0, 1], 'G': [1, 2, 0]}), and 7 exact Lemma 3 torus bijection checks passed.
[PASS] Part 4: Exhaustive small torus sweep=1085 (957 YES, 128 NO, 0 mismatches), 11 edge cases, 5 (C1)+(C2)-ok/(C3)-fail GT-verified NO instances, 8 large non-uniform tori (up to 77x44, g=2..5), 586 prop:unif-torus instances.
[PASS] Part 5: Corollary 1 covers all 529 coprime rectangular tile pairs in [1..6]^4 with zero conflicts.
ALL INDEPENDENT CHECKS PASSED!
```
*(Note: the 8 large non-uniform tori actually span up to `168x28`, `144x24`, `90x30`, `88x22`, `77x11`, `65x13`, `60x20`, `100x25` with `g in {1,2,3,4,5,12}`, and verified both `P_j < r_j` and `P_j >= r_j` wrap-around branches for `j < v-1`; the summary string printed `77x44, g=2..5` as a hardcoded label.)*
