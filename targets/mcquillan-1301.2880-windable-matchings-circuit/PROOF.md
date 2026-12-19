# Refutation: Even-Windable (and Windable) Functions Strictly Contain Matchings Circuits

- **Target:** `targets/mcquillan-1301.2880-windable-matchings-circuit` (`arXiv:1301.2880v1`, Colin McQuillan, *"Approximating Holant problems by winding"*, Jan 2013, Abstract L136–138, §1.2 L421–480, §2.1 L856–871, §6 L2218–2259).
- **Result:** **NO** — windability (and even **even-windability**) is **not** equivalent to expressibility by matchings circuits.

## Theorem

Let $J = [11] = \{1, \dots, 11\}$ and define the symmetric Boolean (even-supported) function $F : \{0, 1\}^{11} \to \{0, 1\}$ by
$$F(x) = \begin{cases} 1 & \text{if } |x| \in \{4, 6, 8\}, \\ 0 & \text{otherwise}, \end{cases}$$
where $|x| = \sum_{i=1}^{11} x_i$. Then:
1. $F$ is **even-windable** (and therefore also **windable**).
2. For every scalar $\alpha > 0$, the function $\alpha F$ has **no** matchings circuit (even allowing arbitrary finite graph fragments with self-loops, parallel internal edges, multiple external edges incident to the same vertex, and arbitrary non-negative **real** edge weights and vertex fugacities).

*(Scope note: This refutes the equivalence between windability / even-windability and matchings circuits asked in `arXiv:1301.2880v1` Abstract L136–138. It does not claim minimality of arity $11$, nor does it resolve whether strictly terraced windable functions such as $\mathrm{NAE}_k$ for $k \ge 6$ have matchings circuits. As a minor remark, the 7-vertex and 9-vertex matchings circuits for $\mathrm{NAE}_4$ and $\mathrm{NAE}_5$ were also noted separately during exploration and are not part of this proof.)*

---

## Proof of Part 1 ($F$ is Even-Windable and Windable)

For any $x, y \in \{0, 1\}^{11}$ and any pair partition $M \in \mathcal{M}(x \oplus y)$ of $D = \{i \in [11] \mid x_i \neq y_i\}$ into pairs, partition $D$ into $D_1 = \{i \mid x_i = 1, y_i = 0\}$ and $D_0 = \{i \mid x_i = 0, y_i = 1\}$, and define the following invariants:
- $s = |\{i \in [11] \mid x_i = y_i = 1\}|$ and $r = |D| = |D_1| + |D_0|$ (so $s + r \le 11$, and $r$ is even whenever $M \in \mathcal{M}(x \oplus y)$ exists);
- $p_{01}(x, y, M) = |\{\{i, j\} \in M \mid |\{i, j\} \cap D_1| = 1\}|$ (number of *mixed* pairs);
- $p_{\mathrm{same}}(x, y, M) = |M| - p_{01}(x, y, M) = p_{11} + p_{00}$, where $p_{11}$ (resp. $p_{00}$) is the number of pairs contained wholly in $D_1$ (resp. $D_0$).

Notice $2 p_{01} + 2 p_{\mathrm{same}} = r$. Flipping a pair $S = \{i, j\} \in M$ (replacing $(x, y)$ by $(x \oplus \mathbf{S}, y \oplus \mathbf{S})$) leaves $s$ and $r$ unchanged, leaves a mixed pair mixed, and turns a $D_1$-pair into a $D_0$-pair and vice versa. Hence $s$, $r$, $p_{01}$, and $p_{\mathrm{same}}$ are **strictly invariant** under replacing $(x, y)$ by $(x \oplus \mathbf{S}, y \oplus \mathbf{S})$ for every $S \in M$.

Define $B(x, y, M) := b(s, r, p_{01}, p_{\mathrm{same}}) \ge 0$, where $b$ is supported strictly on the 28 triples $(s, r, p_{01})$ listed below (with $p_{\mathrm{same}} = r/2 - p_{01}$), and $b = 0$ everywhere else:

| $(s, r)$ | Nonzero entries $(p_{01}, p_{\mathrm{same}}) \mapsto b(s, r, p_{01}, p_{\mathrm{same}})$ |
|---|---|
| $(0, 8)$ | $(4, 0) \mapsto 1/24$ |
| $(0, 10)$ | $(4, 1) \mapsto 1/360$ |
| $(1, 6)$ | $(3, 0) \mapsto 1/6$ |
| $(1, 8)$ | $(3, 1) \mapsto 1/60$ |
| $(1, 10)$ | $(3, 2) \mapsto 1/630,\quad (5, 0) \mapsto 1/2520$ |
| $(2, 4)$ | $(2, 0) \mapsto 1/2$ |
| $(2, 6)$ | $(2, 1) \mapsto 1/12$ |
| $(2, 8)$ | $(2, 2) \mapsto 1/90,\quad (4, 0) \mapsto 1/120$ |
| $(3, 2)$ | $(1, 0) \mapsto 1$ |
| $(3, 4)$ | $(1, 1) \mapsto 1/3$ |
| $(3, 6)$ | $(1, 2) \mapsto 1/15,\quad (3, 0) \mapsto 1/15$ |
| $(3, 8)$ | $(3, 1) \mapsto 1/60$ |
| $(4, 0)$ | $(0, 0) \mapsto 1$ |
| $(4, 2)$ | $(0, 1) \mapsto 1$ |
| $(4, 4)$ | $(0, 2) \mapsto 1/3,\quad (2, 0) \mapsto 1/3$ |
| $(4, 6)$ | $(2, 1) \mapsto 1/12$ |
| $(5, 2)$ | $(1, 0) \mapsto 1$ |
| $(5, 4)$ | $(1, 1) \mapsto 1/3$ |
| $(5, 6)$ | $(3, 0) \mapsto 1/6$ |
| $(6, 0)$ | $(0, 0) \mapsto 1$ |
| $(6, 2)$ | $(0, 1) \mapsto 1$ |
| $(6, 4)$ | $(2, 0) \mapsto 1/2$ |
| $(7, 2)$ | $(1, 0) \mapsto 1$ |
| $(8, 0)$ | $(0, 0) \mapsto 1$ |

**Verification of `EW2`:** Immediate from the invariance of $(s, r, p_{01}, p_{\mathrm{same}})$ under $(x, y) \mapsto (x \oplus \mathbf{S}, y \oplus \mathbf{S})$ for every $S \in M \in \mathcal{M}(x \oplus y)$.

**Verification of `EW1`:** For any $x, y \in \{0, 1\}^{11}$, set $d_1 = |D_1|$ and $d_0 = |D_0|$, so $|x| = s + d_1$, $|y| = s + d_0$, and $d_1 + d_0 = r$.
- If $r$ is odd, $\mathcal{M}(x \oplus y) = \emptyset$, so $\sum_M B(x, y, M) = 0$. Meanwhile $|x| + |y| = 2s + r$ is odd, so $|x|$ and $|y|$ cannot both lie in $\{4, 6, 8\}$; hence $F(x) F(y) = 0$.
- If $r$ is even, notice that for every entry $(p_{01}, p_{\mathrm{same}})$ in the table, the minimum and maximum achievable values of $s + p_{01} + 2a$ ($0 \le a \le p_{\mathrm{same}}$) satisfy:
  - $s + p_{01} \in \{4, 6, 8\}$ and $s + p_{01} + 2p_{\mathrm{same}} \in \{4, 6, 8\}$ (and therefore $s + p_{01} + 2a \in \{4, 6, 8\}$ for every $0 \le a \le p_{\mathrm{same}}$).
  In particular, for any partition $M$ with $B(x, y, M) > 0$, we have $|x| = s + p_{01} + 2 p_{11} \in \{4, 6, 8\}$ and $|y| = s + p_{01} + 2 p_{00} \in \{4, 6, 8\}$. Thus whenever $F(x) F(y) = 0$, no $M \in \mathcal{M}(x \oplus y)$ receives positive weight, so $\sum_M B(x, y, M) = 0$.
- For every $(s, r)$ with $0 \le s$, $0 \le r$ even, $s + r \le 11$, and every $d_1 \in \{0, \dots, r\}$ with $s + d_1, s + r - d_1 \in \{4, 6, 8\}$, let
  $$N(d_1, d_0; p_{01}, p_{\mathrm{same}}) = \sum_{\substack{p_{11} + p_{00} = p_{\mathrm{same}} \\ p_{01} + 2p_{11} = d_1}} \binom{d_1}{p_{01}}\binom{d_0}{p_{01}} p_{01}! \cdot \frac{(d_1 - p_{01})!}{2^{p_{11}}\, p_{11}!} \cdot \frac{(d_0 - p_{01})!}{2^{p_{00}}\, p_{00}!}$$
  be the exact number of pair partitions $M \in \mathcal{M}(x \oplus y)$ with profile $(p_{01}, p_{\mathrm{same}})$ (note $p_{01} + 2p_{11} = d_1$ automatically implies $p_{01} + 2p_{00} = d_0$ since $d_1 + d_0 = r = 2p_{01} + 2p_{\mathrm{same}}$). Every one of the 24 rows satisfies
  $$\sum_{(p_{01}, p_{\mathrm{same}})} N(d_1, d_0; p_{01}, p_{\mathrm{same}})\, b(s, r, p_{01}, p_{\mathrm{same}}) = 1 = F(x) F(y).$$
  Let us check the 4 two-term rows explicitly (and the 20 single-term rows are immediate reciprocals; all 24 rows and all $(s, r, d_1)$ are independently verified by exact `Fraction` arithmetic and explicit partition enumeration in `verify.py`):
  - **$(s, r) = (1, 10)$:** $(d_1, d_0) \in \{(3,7),(5,5),(7,3)\}$.
    - $(3,7)$: $N(3,7; 3,2) = \binom{3}{3}\binom{7}{3} 3! \cdot 3 = 630$, $N(3,7; 5,0) = 0$; sum $= 630/630 = 1$. (Sym. for $(7,3)$.)
    - $(5,5)$: $N(5,5; 3,2) = \binom{5}{3}\binom{5}{3} 3! \cdot 1 \cdot 1 = 600$, $N(5,5; 5,0) = 5! = 120$; sum $= 600/630 + 120/2520 = 20/21 + 1/21 = 1$.
  - **$(s, r) = (2, 8)$:** $(d_1, d_0) \in \{(2,6),(4,4),(6,2)\}$.
    - $(2,6)$: $N(2,6; 2,2) = \binom{2}{2}\binom{6}{2} 2! \cdot 3 = 90$, $N(2,6; 4,0) = 0$; sum $= 90/90 = 1$. (Sym. for $(6,2)$.)
    - $(4,4)$: $N(4,4; 2,2) = \binom{4}{2}\binom{4}{2} 2! \cdot 1 \cdot 1 = 72$, $N(4,4; 4,0) = 4! = 24$; sum $= 72/90 + 24/120 = 4/5 + 1/5 = 1$.
  - **$(s, r) = (3, 6)$:** $(d_1, d_0) \in \{(1,5),(3,3),(5,1)\}$.
    - $(1,5)$: $N(1,5; 1,2) = \binom{1}{1}\binom{5}{1} 1! \cdot 3 = 15$, $N(1,5; 3,0) = 0$; sum $= 15/15 = 1$. (Sym. for $(5,1)$.)
    - $(3,3)$: $N(3,3; 1,2) = \binom{3}{1}\binom{3}{1} 1! \cdot 1 \cdot 1 = 9$, $N(3,3; 3,0) = 3! = 6$; sum $= 9/15 + 6/15 = 1$.
  - **$(s, r) = (4, 4)$:** $(d_1, d_0) \in \{(0,4),(2,2),(4,0)\}$.
    - $(0,4)$: $N(0,4; 0,2) = 3$, $N(0,4; 2,0) = 0$; sum $= 3/3 = 1$. (Sym. for $(4,0)$.)
    - $(2,2)$: $N(2,2; 0,2) = 1$, $N(2,2; 2,0) = 2$; sum $= 1/3 + 2/3 = 1$.
  - **Single-term rows:** In every remaining row, $p_{\mathrm{same}} \in \{0, 1\}$, which immediately forces a unique $(d_1, d_0)$ up to swap among valid pairs with $s + d_1, s + d_0 \in \{4, 6, 8\}$:
    - $p_{\mathrm{same}} = 0$ (so $d_1 = d_0 = r/2 = p_{01}$, since $p_{11} = p_{00} = 0$): $N = p_{01}!$ and $b = 1/p_{01}!$ for $(0,8,4)$, $(1,6,3)$, $(2,4,2)$, $(3,2,1)$, $(4,0,0)$, $(5,2,1)$, $(6,0,0)$, $(5,6,3)$, $(6,4,2)$, $(7,2,1)$, $(8,0,0)$.
    - $p_{\mathrm{same}} = 1$ (so $\{d_1, d_0\} = \{p_{01}, p_{01}+2\}$, since $\{p_{11}, p_{00}\} = \{0, 1\}$): $N = \binom{p_{01}+2}{p_{01}} p_{01}! \cdot 1 = (p_{01}+2)!/2$ and $b = 2/(p_{01}+2)!$: $(0,10,4)\to 2/6!=1/360$, $(1,8,3)\to 2/5!=1/60$, $(2,6,2)\to 2/4!=1/12$, $(3,4,1)\to 2/3!=1/3$, $(3,8,3)\to 2/5!=1/60$, $(4,2,0)\to 2/2!=1$, $(4,6,2)\to 2/4!=1/12$, $(5,4,1)\to 2/3!=1/3$, $(6,2,0)\to 2/2!=1$.
    *(In total: 11 rows with $p_{\mathrm{same}} = 0$, 9 rows with $p_{\mathrm{same}} = 1$, and 4 two-term rows, giving all 24 rows and 28 nonzero entries verified exhaustively in `verify.py`.)*

Therefore $F$ is **even-windable**. Extending $B(x, y, M)$ by $0$ on all partitions $M \in \mathcal{M}_p(x \oplus y) \setminus \mathcal{M}(x \oplus y)$ containing at least one singleton preserves both conditions (since flipping a block of a pair-only partition never alters whether $M$ has a singleton), so $F$ is also **windable**.

---

## Proof of Part 2 ($\alpha F$ Has No Matchings Circuit for Any $\alpha > 0$)

### Step 1: Generating Polynomial of a Matchings Circuit

Let $\mathbb{H}_R := \{z \in \mathbb{C} \mid \mathrm{Re}(z) > 0\}$ denote the open right half-plane. For any function $h : \{0, 1\}^A \to \mathbb{R}_{\ge 0}$, define its univariate generating polynomial
$$P_h(z) := \sum_{x \in \{0, 1\}^A} h(x)\, z^{\sum_{e \in A} x_e} \in \mathbb{R}[z].$$

Suppose $G = (J^G, V^G, \{J_v^G\}_{v \in V^G}, A^G, E^G)$ is a matchings circuit with non-negative real edge-weights $w(e) \ge 0$ ($e \in E^G$) and non-negative real vertex fugacities $\lambda(v) \ge 0$ ($v \in V^G$). Form the finite simple graph $H = (V^G, E_H)$ by discarding all self-loops in $E^G$ (no self-loop can participate in a subset $F'$ with $\deg_{F'}(v) \le 1$) and merging parallel internal edges between distinct vertices $u, v \in V^G$ into a single edge $uv$ of weight
$$W_{uv} := \sum_{\substack{e = \{i, j\} \in E^G \\ i \in J_u^G,\; j \in J_v^G}} w(e),$$
retaining only pairs $uv$ with $W_{uv} > 0$. For each $v \in V^G$, set $a_v := |A^G \cap J_v^G| \in \mathbb{Z}_{\ge 0}$.

**Claim 1.** For every $z \in \mathbb{C}$,
$$P_{\llbracket G \rrbracket}(z) = M_H\bigl((\lambda(v) + a_v z)_{v \in V^G}\bigr),$$
where for any simple graph $H = (V, E)$ with edge weights $W$ and complex vertex weights $\mathbf{y} = (y_v)_{v \in V}$,
$$M_H(\mathbf{y}) := \sum_{M \text{ matching of } H} \left(\prod_{uv \in M} W_{uv}\right) \left(\prod_{v \in V \setminus V(M)} y_v\right)$$
(with $M_\emptyset(\mathbf{y}) := 1$ and the empty product equal to $1$).

*Proof.* A subset $F' = F \cup \{e \in A^G \mid x_e = 1\}$ satisfies $\deg_{F'}(v) \le 1$ for all $v \in V^G$ if and only if $F \subseteq E^G$ contains no self-loops and forms a matching on $V^G$, and for each $v \in V^G$, at most one external edge in $A^G \cap J_v^G$ has $x_e = 1$, with $0$ external edges required whenever $v$ is matched by $F$. Hence for a fixed internal matching $F \subseteq E^G$, summing $\mathrm{wt}_G(F \cup \{e \in A^G \mid x_e = 1\})\, z^{\sum_{e \in A^G} x_e}$ over all compatible $x \in \{0, 1\}^{A^G}$ yields
$$\left(\prod_{e \in F} w(e)\right) \prod_{v \in V^G \setminus V(F)} (\lambda(v) + a_v z),$$
since each vertex $v \notin V(F)$ either selects no external edge (contributing $\lambda(v)$) or selects one of its $a_v$ external edges (contributing $1 \cdot z$). Grouping internal matchings $F$ by their induced simple matching $M$ in $H$ sums the products of weights over parallel edges to $\prod_{uv \in M} W_{uv}$, giving $M_H((\lambda(v) + a_v z)_{v \in V^G})$. $\square$

### Step 2: Hurwitz Stability (Heilmann–Lieb 1972)

**Claim 2.** Let $H = (V, E)$ be a finite simple graph with strictly positive edge weights $W_{uv} > 0$, and let $\mathbf{y} = (y_v)_{v \in V} \in \mathbb{H}_R^V$ (so $\mathrm{Re}(y_v) > 0$ for every $v \in V$). Then:
1. $M_H(\mathbf{y}) \neq 0$, and
2. for every $v \in V$, $\mathrm{Re}\!\left(\dfrac{M_H(\mathbf{y})}{M_{H - v}(\mathbf{y})}\right) \ge \mathrm{Re}(y_v) > 0$.

*Proof.* We use strong induction on $|V|$. For $|V| = 0$, $M_\emptyset(\mathbf{y}) = 1 \neq 0$ and (2) is vacuous. Now let $|V| \ge 1$ and fix $v \in V$. Partitioning matchings of $H$ according to whether $v$ is unmatched or matched to some neighbor $u \in N_H(v)$ gives
$$M_H(\mathbf{y}) = y_v M_{H - v}(\mathbf{y}) + \sum_{u \in N_H(v)} W_{uv}\, M_{H - v - u}(\mathbf{y}).$$
By the induction hypothesis applied to $H - v$ (which has $|V| - 1$ vertices), $M_{H - v}(\mathbf{y}) \neq 0$, and for every $u \in N_H(v)$, $M_{H - v - u}(\mathbf{y}) \neq 0$ and $\mathrm{Re}\!\left(\frac{M_{H - v}(\mathbf{y})}{M_{H - v - u}(\mathbf{y})}\right) > 0$. Since $\mathrm{Re}(1/\zeta) = \mathrm{Re}(\zeta)/|\zeta|^2 > 0$ for every $\zeta \in \mathbb{H}_R$, each term $W_{uv} \frac{M_{H - v - u}(\mathbf{y})}{M_{H - v}(\mathbf{y})}$ has strictly positive real part. Dividing the recurrence by $M_{H - v}(\mathbf{y})$ therefore gives
$$\mathrm{Re}\!\left(\frac{M_H(\mathbf{y})}{M_{H - v}(\mathbf{y})}\right) = \mathrm{Re}(y_v) + \sum_{u \in N_H(v)} W_{uv}\,\mathrm{Re}\!\left(\frac{M_{H - v - u}(\mathbf{y})}{M_{H - v}(\mathbf{y})}\right) \ge \mathrm{Re}(y_v) > 0,$$
proving (2) and hence $M_H(\mathbf{y}) \neq 0$, proving (1). $\square$

**Corollary 3.** If a nonzero function $h : \{0, 1\}^A \to \mathbb{R}_{\ge 0}$ has a matchings circuit $G$ (with non-negative real edge-weights and vertex fugacities), then $P_h(z) \neq 0$ for every $z \in \mathbb{H}_R$.

*Proof.* For each real $\delta > 0$, define $p_\delta(z) := M_H\bigl((\lambda(v) + \delta + a_v z)_{v \in V^G}\bigr)$. Since $\lambda(v) \ge 0$, $a_v \ge 0$, and $\delta > 0$, every vertex weight satisfies $\mathrm{Re}(\lambda(v) + \delta + a_v z) \ge \delta > 0$ for all $z \in \mathbb{H}_R$. By Claim 2, $p_\delta(z)$ is non-vanishing on $\mathbb{H}_R$ for every $\delta > 0$. As $\delta \to 0^+$, the polynomials $p_\delta(z)$ converge to $p_0(z) = P_h(z)$ (by Claim 1) uniformly on compact subsets of the connected open domain $\mathbb{H}_R$. By Hurwitz's theorem, either $P_h \equiv 0$ or $P_h$ has no zeros in $\mathbb{H}_R$. Since $h \not\equiv 0$ and $h \ge 0$, we have $P_h(1) = \sum_x h(x) > 0$, so $P_h \not\equiv 0$, and hence $P_h(z) \neq 0$ for all $z \in \mathbb{H}_R$. $\square$

*(Remark: Even for disconnected graphs or isolated vertices with $\lambda(v) = 0, a_v = 0$, the proof applies verbatim — the latter yields $p_0 \equiv 0$, contradicting $P_h(1) > 0$.)*

### Step 3: Right-Half-Plane Zero of $P_F$

For $F : \{0, 1\}^{11} \to \{0, 1\}$ with $F(x) = 1 \iff |x| \in \{4, 6, 8\}$ and any $\alpha > 0$:
$$P_{\alpha F}(z) = \alpha \left(\binom{11}{4} z^4 + \binom{11}{6} z^6 + \binom{11}{8} z^8\right) = \alpha \bigl(330 z^4 + 462 z^6 + 165 z^8\bigr) = 33 \alpha z^4 (5 z^4 + 14 z^2 + 10).$$
Set
$$a := \sqrt{\frac{\sqrt{2} - 7/5}{2}}, \qquad b := \sqrt{\frac{\sqrt{2} + 7/5}{2}}, \qquad z_0 := a + i b.$$
Since $2 = 50/25 > 49/25 = (7/5)^2$, we have $\sqrt{2} > 7/5 > 0$, so both radicands are strictly positive and **$a = \mathrm{Re}(z_0) > 0$**, i.e., $z_0 \in \mathbb{H}_R$. Direct computation yields:
$$a^2 - b^2 = -\frac{7}{5}, \qquad 2ab = 2\sqrt{\frac{2 - 49/25}{4}} = \sqrt{\frac{1}{25}} = \frac{1}{5},$$
so $z_0^2 = \frac{-7 + i}{5}$. Therefore
$$5 z_0^4 + 14 z_0^2 + 10 = 5 \cdot \frac{49 - 1 - 14i}{25} + \frac{-98 + 14i}{5} + 10 = \frac{48 - 14i - 98 + 14i + 50}{5} = 0,$$
and thus $P_{\alpha F}(z_0) = 0$ with $z_0 \in \mathbb{H}_R$. By Corollary 3, $\alpha F$ has **no** matchings circuit for any $\alpha > 0$. $\square$

---

## Independent Verification

Run `.venv/bin/python targets/mcquillan-1301.2880-windable-matchings-circuit/verify.py` (strictly zero-float `int`/`Fraction` arithmetic, zero external dependencies):
1. Verifies $F$ is supported on $\{4, 6, 8\}$ on $\{0, 1\}^{11}$, checks `EW1` and `EW2` across **all** $(s, r)$ with $0 \le s, 0 \le r \le 11 - s$, $r$ even, and all $d_1 \in \{0, \dots, r\}$ (covering both $F(x)F(y) = 1$ and $F(x)F(y) = 0$ cases, plus the fact that $r$ odd implies $\mathcal{M} = \emptyset$ and $F(x)F(y) = 0$).
2. Cross-checks the closed-form pair-partition count $N(d_1, d_0; p_{01}, p_{\mathrm{same}})$ against **literal brute-force enumeration** of every pair partition $M \in \mathcal{M}(1^r)$ for all even $r \in \{0, 2, 4, 6, 8, 10\}$ ($1, 1, 3, 15, 105, 945$ partitions).
3. Verifies `EW2` explicitly by flipping every pair $S \in M$ for all enumerated partitions and all $(s, r)$ in the witness table.
4. Verifies exact integer coefficients $\binom{11}{4} = 330, \binom{11}{6} = 462, \binom{11}{8} = 165$, factorization $33(10 + 14 u + 5 u^2)$, exact evaluation $5 u_0^2 + 14 u_0 + 10 = 0$ in $\mathbb{Q}(i)$ at $u_0 = (-7 + i)/5$, and exact algebraic verification of $z_0 = a + ib$ ($a^2 > 0$, $a^2 - b^2 = -7/5$, $(2ab)^2 = 1/25$, $a, b > 0$).
5. Sanity-checks Claim 1 and Claim 2 on a 3-vertex path fragment $P_3$ equipped with parallel edges on $(0,1)$, a self-loop on vertex $2$, two external edges on vertex $0$ (one on vertex $1$, none on vertex $2$), and zero fugacity on vertex $0$.
