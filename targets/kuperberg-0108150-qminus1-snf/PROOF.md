# Disproof of Kuperberg's Conjecture 13 (`arXiv:math/0108150v2`, `\label{c:q-1}`)

**Result:** **FALSE.** The first assertion of Conjecture 13 (`coker.tex` L1338–1340),
$$\mathrm{Sm}(A_{G'}(a,b,c)) = \mathrm{Sm}(M_G(a,b,c)_{-1})^2 \qquad \bigl(G \in \{\langle 1\rangle, \langle\rho\rangle\},\; G' = \langle G, \kappa\rangle\bigr),$$
fails unconditionally under **every** standard interpretation of $\mathrm{Sm}(M)^2$ (entrywise square $\operatorname{diag}(d_i^2)$, direct-sum / duplication square $M \oplus M$, reduced matrix Kronecker square $\operatorname{diag}(d_i)^{\otimes 2}$, cokernel tensor square $(\operatorname{coker} M_{-1})^{\otimes 2}$, alternating Smith form $\mathrm{Sm}_a(A_{G'}) = \mathrm{Sm}(M_{-1})$ or $\mathrm{Sm}(M_{-1})^2$, and even the group exponent of $\operatorname{coker} A_{G'}$).

All claims are certified by the pure-stdlib, exact-integer script [verify.py](file:///Users/kolin/Documents/open-math/targets/kuperberg-0108150-qminus1-snf/verify.py) (zero floats, zero complex numbers, zero `/`, zero `**`, zero `pow()`, explicit unimodular certificates $UMV = D$ with $\det U, \det V \in \{\pm 1\}$, and exhaustive enumeration over all $2^{\beta_1}$ switching classes of alternating $\pm 1$ adjacency matrices for Counterexamples 1, 2, 3, and 5).

---

## 1. Canonicality of $M(a,b,c)_{-1}$ and Switching Audit for $A_\kappa(a,b,c)$

### 1.1 Coordinates and Gauge Invariance of $M(a,b,c)_{-1}$

Realize the $(a,b,c)$-semiregular hexagon on the triangular lattice $\mathbb{Z}^2$ (basis $e_1 = (1,0)$, $e_2 = (0,1)$, diagonal $(1,1)$) by the inequalities
$$0 \le u \le a + b, \qquad 0 \le v \le b + c, \qquad -c \le u - v \le a.$$
Each interior unit square $[u,u+1]\times[v,v+1]$ splits along its main diagonal into two unit triangles:
- $L(u,v) = \{(u,v),(u+1,v),(u+1,v+1)\}$ (white/row vertices, $|W| = ab+ac+bc$),
- $U(u,v) = \{(u,v),(u,v+1),(u+1,v+1)\}$ (black/column vertices, $|B| = ab+ac+bc$).

Each $L(u,v)$ has up to three neighbors in $Z(a,b,c)$: $U(u,v)$ (weight $1$), $U(u,v-1)$ (weight $1$), and $U(u+1,v)$ (weight $q^v$). All edge signs are $+1$, which is Kasteleyn-flat by Theorem 2 (Percus, `coker.tex` L310–318) because every finite face of $Z(a,b,c)$ is a $6$-cycle.

Around every interior lattice point $(u,v)$, the $6$-cycle
$$L(u,v) - U(u,v) - L(u-1,v) - U(u-1,v-1) - L(u-1,v-1) - U(u,v-1) - L(u,v)$$
has alternating weight-exponent sum $0 - v + 0 - 0 + (v-1) - 0 = -1$, so every hexagonal face has alternating weight ratio $q^{-1}$ (one cube added/removed per flip). Since $Z(a,b,c)$ is connected and simply connected planar:
1. Any two valid cube-$q$-enumeration weightings (up to replacing $q \mapsto q^{-1}$, which fixes $q = -1$) and any two Kasteleyn-flat signings differ by multiplying rows and columns by units $\pm q^{k_w}, \pm q^{\ell_b} \in \mathbb{Z}[q, q^{-1}]^\times$ (plus row/column permutations).
2. Evaluating at $q = -1$ sends every unit $\pm q^k$ to $\pm 1 \in \mathbb{Z}^\times$. Hence the integer Smith normal form $\mathrm{Sm}(M(a,b,c)_{-1})$ is **completely independent** of the choice of Kasteleyn-flat signing, weight gauge, and $q \leftrightarrow q^{-1}$.

Moreover, by Percus's theorem all nonzero terms in $\det M(a,b,c; q)$ carry the same sign, so every coefficient has absolute value bounded by $\mathrm{PP}(a,b,c)$. Thus evaluating $|\det M(a,b,c; q_0)| = q_0^k \mathrm{PP}(a,b,c; q_0)$ at a single integer base $q_0 > \mathrm{PP}(a,b,c)$ (Kronecker substitution) proves $\det M(a,b,c; q) = \pm q^k \mathrm{PP}(a,b,c; q)$ identically in $\mathbb{Z}[q]$, confirming our matrix realizes MacMahon's exact cube $q$-enumeration polynomial.

### 1.2 Exact Quotient $Z_\kappa(a,b,c)$ and Exhaustive Switching-Class Bound

Complementation ($180^\circ$ rotation) acts by $\kappa(u,v) = (a+b-u, b+c-v)$, which swaps $L(u,v) \leftrightarrow U(a+b-u-1, b+c-v-1)$. Thus identifying each $U(u',v')$ with $L(a+b-u'-1, b+c-v'-1)$ identifies the vertex set of $Z(a,b,c)/\kappa$ with $W$.
- When $a,b,c$ are all even, $\kappa$ fixes no edge (`self_loops = []`) and $Z_\kappa = Z/\kappa$ (`coker.tex` L1084–1086).
- When exactly two of $a,b,c$ are even, $\kappa$ fixes a unique central edge $e$ (appearing as a unique self-loop in $Z/\kappa$), which is deleted while keeping its endpoints (`coker.tex` L1094–1096); note that in any alternating matrix, a self-loop contributes $0$ anyway (`L183–185`).

In all four boxes below, $Z_\kappa(a,b,c)$ is a simple, connected graph.

For any alternating $\pm 1$ adjacency matrix $A$ of a graph $G$ on an even number of vertices $n$, every nonzero term in the Pfaffian $\operatorname{Pf}(A)$ corresponds to a perfect matching of $G$ with sign $\pm 1$, so $|\operatorname{Pf}(A)| \le \#\mathrm{PM}(G)$ and therefore
$$0 \le \det(A) = \operatorname{Pf}(A)^2 \le (\#\mathrm{PM}(G))^2,$$
with equality if and only if $A$ is Pfaffian (all matchings carry the same sign). Whenever $(\#\mathrm{PM}(G))^2 < p = 10^9 + 7$, computing $\det(A) \bmod p$ recovers the **exact** integer $\det(A)$ without wrap-around.

Because multiplying row and column $v$ by $-1$ (vertex switching) preserves both the Pfaffian property and $\mathrm{Sm}(A)$, every $\pm 1$ orientation of $G$ is switching-equivalent to one that is $+1$ on a fixed BFS spanning tree $T$. Hence enumerating all $2^{\beta_1}$ ($\beta_1 = |E| - |V| + 1$) sign assignments on $E \setminus E(T)$ exhausts **every** alternating $\pm 1$ adjacency matrix of $G$ — covering *both* planar Kasteleyn-flat orientations and any non-planar (e.g., $\mathbb{RP}^2$) Pfaffian orientation!

---

## 2. Explicit Counterexamples (Certified by `verify.py`)

We suppress leading unit entries $1$ and write only the nontrivial invariant factors (in nondecreasing order, matching `th:smith`). For every matrix $M$ or $A$ listed below, `verify.py` constructs explicit integer matrices $U, V$ and verifies directly that $UMV = D$ is diagonal, $D_{i,i} \mid D_{i+1,i+1}$, and $\det U, \det V \in \{\pm 1\}$ (exact Bareiss determinant).

| # | Group & Box $(a,b,c)$ | #even | $|V(Z_{G'})|$ | $|E(Z_{G'})|$ | $\beta_1$ | $\#\mathrm{PM}(Z_{G'})$ | $\det M_G(-1)$ | $\mathrm{Sm}(M_G(-1))$ | $\mathrm{Sm}(A_{G'})$ | $\mathrm{Sm}_a(A_{G'})$ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | $\langle 1\rangle,\; (1,2,2)$ | 2 | 8 | 9 | 2 | 2 | $-2$ | $(2)$ | **$(2, 2)$** (all $2/2$ Pf. classes) | $(2)$ |
| 2 | $\langle 1\rangle,\; (2,2,2)$ | 3 | 12 | 15 | 4 | 4 | $4$ | $(2, 2)$ | **$(4, 4)$** (all $2/2$ Pf. classes) | $(4)$ |
| 3 | $\langle 1\rangle,\; (2,3,4)$ | 2 | 26 | 34 | 9 | 18 | $18$ | $(3, 6)$ | **$(18, 18)$** (all $2/2$ Pf. classes) | $(18)$ |
| 4 | $\langle 1\rangle,\; (3,4,4)$ | 2 | 40 | 54 | 15 | 120 | $120$ | $(2, 2, 30)$ | **$(2, 2, 60, 60)$** (planar Kast.) | $(2, 60)$ |
| 5 | $\langle\rho\rangle,\; (4,4,4)$ | 3 | 16 | 21 | 6 | 4 | $4$ | $(2, 2)$ | **$(4, 4)$** (all $8/8$ Pf. classes) | $(4)$ |

*(For Counterexample 5, $M_\rho(4,4,4; q)$ is built directly as the $\rho$-orbit quotient with edge weight $q^{\mathrm{wt}(e)+\mathrm{wt}(\rho e)+\mathrm{wt}(\rho^2 e)}$; `verify.py` confirms $|\det M_\rho(4,4,4; 1)| = 132 = \mathrm{CSPP}(4)$, $\det M_\rho(4,4,4; -1) = 4$, and **exactly one** central self-loop at orbit $(3,3)$ — the single $C_6$-orbit of the central hexagon's $6$ edges, corresponding to the two $\kappa$-swapped edges of the central $2$-cycle in $Z_\rho(4,4,4)$ — which contributes $0$ to $A_{\langle\rho,\kappa\rangle}$. Furthermore, `verify.py` explicitly verifies that the central $2$-cycle of $Z_\rho(4,4,4; q)$ has edge weights $q^3$ and $q^4$ (difference $1$), and certifies by Kronecker substitution at $q_0 = 200 > 132 = \mathrm{CSPP}(4)$ [as well as $q = 2$] that $|\det M_\rho(4,4,4; q_0)| = q_0^{24}\,\mathrm{CSPP}(4; q_0)$ against Andrews's cube-weighted product formula $\prod_{O \in [4]^3/C_3} (1 - q^{|O|\mathrm{ht}(O)})/(1 - q^{|O|(\mathrm{ht}(O)-1)})$, plus verifies the explicit planar Kasteleyn-flat embedding `ROT_RHO4` with $V=16, E=21, F=7$, face lengths $[5, 6^5, 7]$.)*

### Why Every Reading of $\mathrm{Sm}(M_G(a,b,c)_{-1})^2$ Is Refuted

Counterexample 3 alone — **$(a,b,c) = (2,3,4)$**, $G = \langle 1\rangle$, $G' = \langle\kappa\rangle$, with $\mathrm{Sm}(M_{-1}) = (3, 6)$ and $\mathrm{Sm}(A_\kappa) = (18, 18)$ (for **every** Pfaffian $\pm 1$ orientation in all $2^9 = 512$ switching classes) — simultaneously refutes every standard interpretation:

1. **Entrywise / matrix square** $\operatorname{diag}(d_i^2)$: $(3^2, 6^2) = (9, 36) \ne (18, 18)$ (also refuted by Counterexample 1: $(2^2) = (4) \ne (2, 2)$).
2. **Direct-sum / duplication square** $\mathrm{Sm}(M_{-1}) \oplus \mathrm{Sm}(M_{-1})$ (or $(\operatorname{coker} M_{-1})^{\oplus 2}$): $(3, 3, 6, 6) \ne (18, 18)$ (also refuted by Counterexample 2: $(2,2,2,2) \ne (4,4)$, and Counterexample 5 for $G = \langle\rho\rangle$: $(2,2,2,2) \ne (4,4)$).
3. **Cokernel tensor square $(\operatorname{coker} M_{-1})^{\otimes 2}$** and **reduced matrix Kronecker square $\operatorname{diag}(d_i)^{\otimes 2}$**:
   - Cokernel tensor square: $(\mathbb{Z}/3 \oplus \mathbb{Z}/6) \otimes_{\mathbb{Z}} (\mathbb{Z}/3 \oplus \mathbb{Z}/6) \cong (\mathbb{Z}/3)^3 \oplus \mathbb{Z}/6 \not\cong (\mathbb{Z}/18)^2$ (and on Counterexample 2, $(\mathbb{Z}/2)^4 \not\cong (\mathbb{Z}/4)^2$).
   - Reduced matrix Kronecker square: $\operatorname{diag}(3, 6)^{\otimes 2} = \operatorname{diag}(9, 18, 18, 36) \ne \operatorname{diag}(18, 18)$ (and on Counterexample 2, $\operatorname{diag}(2, 2)^{\otimes 2} = \operatorname{diag}(4, 4, 4, 4) \ne \operatorname{diag}(4, 4)$; unreduced $M \otimes M$ is not even stabilization-invariant).
4. **Alternating Smith form $\mathrm{Sm}_a(A_\kappa) = \mathrm{Sm}(M_{-1})$ or $\mathrm{Sm}(M_{-1})^2$**: $\mathrm{Sm}_a(A_\kappa(2,3,4)) = (18)$, which equals neither $(3, 6)$ nor $(9, 36)$ (also refuted by Counterexamples 1 and 2).
5. **Group exponent**: $\exp(\operatorname{coker} A_\kappa(2,3,4)) = 18$, whereas $\exp(\operatorname{coker} M_{-1}) = 6$ and $\exp(\operatorname{coker} M_{-1})^2 = 36$.

Counterexample 4 — **$(a,b,c) = (3,4,4)$** — further shows that $\mathrm{Sm}_a(A_\kappa)$ is not always the single entry $|\det M_{-1}|$: here $\mathrm{Sm}(M_{-1}) = (2, 2, 30)$ and $\mathrm{Sm}(A_\kappa) = (2, 2, 60, 60)$ (explicit planar embedding verified with $V = 40$, $E = 54$, $F = 16$, face lengths $[5, 6^{14}, 19]$, odd clockwise count on all $15$ finite faces, and $|\operatorname{Pf} A_\kappa| = 120 = \mathrm{PP}(3,4,4; -1)$).

*(Empirical remark, **not** claimed as proved: across all 19 boxes tested during exploration, writing the nontrivial invariant factors of $M(a,b,c)_{-1}$ in nonincreasing order $m_1 \ge m_2 \ge \dots$ (padded with $1$), the alternating Smith normal form of $A_\kappa(a,b,c)$ matched $(m_1 m_2, m_3 m_4, \dots)$ in every case — e.g. $(6,3)\mapsto (18)$, $(30,2,2)\mapsto (60,2)$, $(10,10,2,2)\mapsto (100,4)$.)*

---

## 3. Conclusion

Conjecture 13 (`\label{c:q-1}`) of `arXiv:math/0108150v2` (*Electron. J. Combin.* **9** (2002), #R29) is **FALSE**. $\square$

---

## 4. Honest Non-Claims

- We do **not** refute Parts 2 or 3 of Conjecture 13 ($G \in \{\langle\tau\rangle, \langle\rho,\tau\rangle\}$), nor do we test the orbit-weighted matrix $\widetilde{M}_\rho(a,a,a)_{-1}$ (Conjecture 13 specifies $M_G$, without tilde).
- We do **not** prove the general pairing formula $\mathrm{Sm}_a(A_\kappa(a,b,c)) = (m_1 m_2, m_3 m_4, \dots)$ noted in the empirical remark above.
- Counterexample 4 (`(3,4,4)`) checks one verified planar Kasteleyn-flat orientation rather than all $2^{15}$ switching classes; Counterexamples 1, 2, 3, and 5 are exhaustive over all $2^{\beta_1}$ switching classes.
