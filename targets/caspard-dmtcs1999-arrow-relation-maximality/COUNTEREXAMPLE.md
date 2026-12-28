# Counterexample and Exact Maximal Class for Caspard's Interval-Doubling-Scheme Characterization

- **Source problem:** Nathalie Caspard, *A characterization for all interval doubling schemes of the lattice of permutations*, *Discrete Mathematics and Theoretical Computer Science* **3** (1999), pp. 177–188 (`doi:10.46298/dmtcs.264`; `Zbl 0929.06005`; `hal-00958936v1`; §4 Conclusion, printed p. 185 / PDF p. 9).
- **Verdict:** **DISPROVED (`NO`, not maximal)** — witnessed by an explicit `13`-element finite bounded (hence semidistributive) lattice $L_{13}$ (3 Day interval doublings from the 3-cube $B_3$), its dual $L_{13}^{\mathrm{op}}$, the infinite family $L_{13} \times B_k$ ($k \ge 0$), and the self-dual `169`-element lattice $L_{13} \times L_{13}^{\mathrm{op}}$ violating **both** conditions of Proposition 3 — together with a complete characterization of the exact maximal class of finite semidistributive (and finite bounded) lattices satisfying Theorem 3.

*(Non-peer-reviewed candidate counterexample and proof; finite-lattice checks are in pure-integer `verify.py`, not Lean 4.)*

---

## 1. Exact Definitions and Statement

Let $L = (L, \le_L)$ be a finite lattice with non-zero join-irreducibles $J$ (each $j \in J$ having unique lower cover $j^-$) and non-unit meet-irreducibles $M$ (each $m \in M$ having unique upper cover $m^+$). Following Caspard (1999, Definitions 1–6, pp. 179–180, 182):
- $j \uparrow m \iff (j \not\le_L m \land j \le_L m^+)$, and strict arrow $j \uparrow. m \iff (j \uparrow m \land j \not\downarrow m)$;
- $j \downarrow m \iff (j \not\le_L m \land j^- \le_L m)$, and strict arrow $j \downarrow. m \iff (j \downarrow m \land j \not\uparrow m)$;
- $j \updownarrow m \iff (j \uparrow m \land j \downarrow m)$.

By Proposition 1 (p. 180), a finite lattice $L$ is **semidistributive** ($SD_\wedge$: $x \wedge y = x \wedge z \implies x \wedge y = x \wedge (y \vee z)$; $SD_\vee$: $x \vee y = x \vee z \implies x \vee y = x \vee (y \wedge z)$) if and only if $\updownarrow$ induces a bijection $j \mapsto m_j$ (inverse $m \mapsto j_m$) between $J$ and $M$. For any linear order $\mathcal{L}_J$ on $J$, let $\mathcal{L}_M^*$ denote the unique linear order on $M$ placing all $|J|$ double arrows $\updownarrow$ on the principal diagonal of the tableau $T = (A_L, \mathcal{L}_J, \mathcal{L}_M^*)$. By Definition 5 (p. 180), $T$ is an **interval doubling scheme (IDS)** of $L$ if and only if all $\uparrow.$ lie strictly below the principal diagonal and all $\downarrow.$ lie strictly above it. By Geyer's Theorem (Theorem 1, p. 180), $L$ is **bounded** if and only if $A_L$ admits at least one IDS (equivalently, $L$ is constructed from the one-element — or, for $|L| \ge 2$, two-element — lattice by iterated convex-set/interval doublings).

Consider the two strict-arrow conditions of **Proposition 3** (p. 183, PDF p. 7):
1. **(P1):** $\forall j, j' \in J,\; (j' \uparrow. m_j \iff j <_L j')$;
2. **(P2):** $\forall m, m' \in M,\; (j_m \downarrow. m' \iff m' <_L m)$.

In **Theorem 3** (p. 184, PDF p. 8), Caspard proves that every finite semidistributive lattice satisfying **(P1)** and **(P2)** satisfies the equivalence:
$$\text{(T3)} \qquad \forall \mathcal{L}_J \in \mathrm{Lin}(J):\quad T = (A_L, \mathcal{L}_J, \mathcal{L}_M^*) \text{ is an IDS of } L \iff \big(\mathcal{L}_J \text{ extends } (J, \le_L) \;\land\; \mathcal{L}_M^* \text{ extends } (M, \ge_L)\big).$$

**Open question (§4 Conclusion, p. 185, PDF p. 9, verbatim):**
> *"At last, we have proved Proposition 3 in a particular class of lattices (semidistributive lattices satisfying both conditions of Proposition 3) and we are interested to determine if this class is maximal for this property on the arrow relations."*

*(Note: Caspard writes `"proved Proposition 3"` where she clearly means **Theorem 3** `[sic]`, whose hypothesis is semidistributive lattices satisfying conditions 1 and 2 of Proposition 3 and whose conclusion is `(T3)`. We resolve maximality negatively among both finite semidistributive lattices and finite bounded lattices — non-vacuously! — and classify the exact maximal class.)*

---

## 2. Explicit `13`-Element Bounded Counterexample $L_{13}$

Start from the 3-cube Boolean lattice $B_3 = (\{0, 1\}^3, \le)$ labeled in binary (`0 = 000, 1 = 001, 2 = 010, 3 = 011, 4 = 100, 5 = 101, 6 = 110, 7 = 111`), and apply three successive Day interval doublings:
1. Double the interval $[4, 5] = \{4, 5\}$ (adds $8 = (4, 1)$ and $9 = (5, 1)$), yielding a `10`-element lattice;
2. Double the interval $[1, 5] = \{1, 5\}$ (adds $10 = (1, 1)$ and $11 = (5, 1)$), yielding a `12`-element lattice;
3. Double the singleton interval $\{10\}$ (adds $12 = (10, 1)$), yielding the `13`-element lattice $L_{13}$.

*(Each step doubles a genuine interval/convex set satisfying $\downarrow C \cap \uparrow C = C$, verified in `verify.py`.)*

The resulting lattice $L_{13}$ has least element $0$, greatest element $7$, and exactly `19` cover edges:
$$0 \prec 1, 2, 4;\quad 1 \prec 5, 10;\quad 2 \prec 3, 6;\quad 4 \prec 5, 8;\quad 5 \prec 11;\quad 8 \prec 6, 9;\quad 10 \prec 12;\quad 11 \prec 9;\quad 12 \prec 3, 11;\quad 3, 6, 9 \prec 7.$$

It is a finite bounded lattice (and directly verified to have unique joins and meets for all $13^2 = 169$ pairs and to satisfy both $SD_\wedge$ and $SD_\vee$ for all $13^3 = 2197$ triples). Its irreducibles are
$$J = \{1, 2, 4, 8, 10, 12\}, \qquad M = \{6, 9, 3, 11, 5, 10\},$$
with double-arrow bijection $j \mapsto m_j$ given by $1 \mapsto 6$, $2 \mapsto 9$, $4 \mapsto 3$, $8 \mapsto 11$, $10 \mapsto 5$, $12 \mapsto 10$. Its complete $6 \times 6$ $A$-table (with rows $J$ and columns $M^* = (m_j)$) is:

| $J \setminus M^*$ | `6` | `9` | `3` | `11` | `5` | `10` |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1`** | $\updownarrow$ | $\times$ | $\times$ | $\times$ | $\times$ | $\times$ |
| **`2`** | $\times$ | $\updownarrow$ | $\times$ | $\downarrow.$ | $\downarrow.$ | $\downarrow.$ |
| **`4`** | $\times$ | $\times$ | $\updownarrow$ | $\times$ | $\times$ | $\downarrow.$ |
| **`8`** | $\times$ | $\times$ | $\uparrow.$ | $\updownarrow$ | $\downarrow.$ | $\circ$ |
| **`10`** | $\uparrow.$ | $\times$ | $\times$ | $\times$ | $\updownarrow$ | $\times$ |
| **`12`** | $\uparrow.$ | $\times$ | $\times$ | $\times$ | $\uparrow.$ | $\updownarrow$ |

**Verification of all three claims on $L_{13}$:**
1. **(P1) holds; (P2) fails:** The strict inequalities in $J$ are $(1, 10), (1, 12), (4, 8), (10, 12)$, matching exactly the four $\uparrow.$ entries $(10, 6), (12, 6), (8, 3), (12, 5)$. In $M$, we have $m_{12} = 10 \prec 12 \prec 11 = m_8$ (so $m_{12} <_{L_{13}} m_8$), yet cell $(j_8, m_{12}) = (8, 10)$ is $\circ$ (since $8 \not\le 10$, $8^- = 4 \not\le 10$, and $8 \not\le 10^+ = 12$). Thus **(P2) fails**.
2. **(T3) holds non-vacuously on all $6! = 720$ linear orders:** Under Definition 5, a linear order $\mathcal{L}_J$ yields an IDS iff it satisfies $1 \prec 10 \prec 12$, $2 \prec 8 \prec 10$, and $4 \prec 8$ (note that $8 \downarrow. 5 = m_{10}$ gives $8 <_{\mathcal{L}_J} 10$ and $12 \uparrow. 5 = m_{10}$ gives $10 <_{\mathcal{L}_J} 12$, forcing $8 <_{\mathcal{L}_J} 12$ transitively even though cell $(8, 10) = \circ$!). These are identically the linear extensions of $(J, \le_{L_{13}}) \cup (M, \ge_{L_{13}})$: the extra constraint $8 <_{\mathcal{L}_J} 12$ (from $m_{12} = 10 <_{L_{13}} 11 = m_8$ in $(M, \ge_{L_{13}})$) is already implied in $P_{L_{13}}^*$ by the mixed chain $8 <_{\mathcal{L}_J} 10$ (from $m_{10} = 5 <_{L_{13}} 11 = m_8$ in $(M, \ge_{L_{13}})$) followed by $10 <_{\mathcal{L}_J} 12$ (from $10 <_{L_{13}} 12$ in $(J, \le_{L_{13}})$). Thus both sides of **(T3)** agree on all `720/720` permutations, with exactly **`8` valid interval doubling schemes** (`10, 12` last; `2, 4` in either order before `8`; `1` in any of `4` slots among $\{2, 4, 8\}$).
3. **Non-minimality disclaimer:** We do **not** claim that $13$ is the minimum cardinality of a counterexample.

---

## 3. Product Lemma, Dual, Self-Dual Both-Fail Example, and Infinite Family

**Lemma 1 (Direct Products).** Let $L_1, L_2$ be finite semidistributive lattices. Then $L_1 \times L_2$ is finite semidistributive, with
$$J(L_1 \times L_2) = (J(L_1) \times \{0_2\}) \sqcup (\{0_1\} \times J(L_2)), \qquad M(L_1 \times L_2) = (M(L_1) \times \{1_2\}) \sqcup (\{1_1\} \times M(L_2)),$$
and its arrow table and $(J, \le), (M, \ge)$ posets decompose as disjoint unions over the two factors (all cross cells are $\times$, and no cross order relations exist on $J$ or $M$). Consequently:
- $L_1 \times L_2$ is bounded (resp. satisfies **(P1)**, resp. satisfies **(P2)**) if and only if **both** $L_1$ and $L_2$ are bounded (resp. satisfy **(P1)**, resp. satisfy **(P2)**);
- $L_1 \times L_2$ satisfies **(T3)** if and only if **either** at least one factor is non-bounded, **or** both factors are bounded and satisfy **(T3)**. (In particular, for finite *bounded* lattices $L_1, L_2$, $L_1 \times L_2$ satisfies **(T3)** iff both $L_1$ and $L_2$ satisfy **(T3)**.)

**Proof.** For $(j_1, 0_2) \in J(L_1 \times L_2)$ and $(m_1, 1_2) \in M(L_1 \times L_2)$, we have $(j_1, 0_2)^- = (j_1^-, 0_2)$ and $(m_1, 1_2)^+ = (m_1^+, 1_2)$, so coordinatewise comparison gives identical $\le, \uparrow., \downarrow., \updownarrow$ relations as in $L_1$ (and symmetrically for $L_2$). Every cross pair satisfies $(j_1, 0_2) \le (1_1, m_2)$ and $(0_1, j_2) \le (m_1, 1_2)$ (entry $\times$), and no cross comparabilities exist in $J$ or $M$ (since $j_1 > 0_1$ and $j_2 > 0_2$; $m_1 < 1_1$ and $m_2 < 1_2$). Hence $R_{L_1 \times L_2} = R_{L_1} \sqcup R_{L_2}$ and $P_{L_1 \times L_2} = P_{L_1} \sqcup P_{L_2}$ (notation of §4). Thus $R_{L_1 \times L_2}$ is acyclic iff both $R_{L_1}, R_{L_2}$ are acyclic; when at least one factor is non-bounded, $R_{L_1 \times L_2}$ is cyclic and (T3) holds vacuously by Theorem 1 below; when both are bounded, $R_{L_1 \times L_2}^* = P_{L_1 \times L_2}^*$ iff $R_{L_1}^* = P_{L_1}^*$ and $R_{L_2}^* = P_{L_2}^*$. $\square$

**Corollaries:**
1. **Dual $L_{13}^{\mathrm{op}}$ (`13` elements):** Finite bounded lattice with **(P1) = False**, **(P2) = True**, **(T3) = True** (`8/720` valid IDS, verified exhaustively).
2. **Infinite family $L_{13} \times B_k$ ($k \ge 0$, $13 \cdot 2^k$ elements, $|J| = k + 6$):** Every $L_{13} \times B_k$ is a finite bounded lattice violating **(P2)** that satisfies **(T3)**, with exactly $8 \cdot \frac{(k+6)!}{6!}$ valid IDS (the $k$ incomparable irreducibles of $B_k$ interleave freely into the `8` IDS of $L_{13}$; verified exhaustively for $k = 1$: `56/5040`).
3. **Self-dual both-fail lattice $L_{13} \times L_{13}^{\mathrm{op}}$ (`169` elements, $|J| = |M| = 12$):** Finite bounded self-dual lattice violating **both** **(P1)** and **(P2)** that satisfies **(T3)**. (Similarly $(L_{13} \times L_{13}^{\mathrm{op}}) \times B_k$ gives infinitely many both-fail bounded counterexamples.)

---

## 4. Complete Characterization of the Exact Maximal Class

For any finite semidistributive lattice $L$ with double-arrow bijection $j \mapsto m_j$, define two directed (irreflexive) relations on $J$:
$$R_L := \{(j, j') \in J^2 : j' \uparrow. m_j \;\lor\; j \downarrow. m_{j'}\}, \qquad P_L := \{(j, j') \in J^2 : j <_L j' \;\lor\; m_{j'} <_L m_j\}.$$
For a directed relation $Q$ on a finite set $J$, write $Q^*$ for its transitive closure and $\mathrm{Lin}(Q)$ for the set of strict linear orders $\mathcal{L}$ on $J$ containing $Q$ (i.e., $(a, b) \in Q \implies a \;\mathcal{L}\; b$).

**Lemma 2.** In every finite semidistributive lattice $L$, $R_L \subseteq P_L$.

**Proof.** Fix $(j, j') \in R_L$ (note $j \neq j'$ since arrows $\uparrow., \downarrow.$ are strict).
- If $j' \uparrow. m_j$, then $j' \not\le_L m_j$ and $j' \le_L m_j^+$. Since $j \updownarrow m_j$, we have $j \not\le_L m_j$ and $j \le_L m_j^+$, so $m_j \vee j = m_j \vee j' = m_j^+$. By join-semidistributivity ($SD_\vee$), $m_j \vee (j \wedge j') = m_j^+ > m_j$, so $j \wedge j' \not\le_L m_j$. Because $j \downarrow m_j$ implies $j^- \le_L m_j$, we cannot have $j \wedge j' \le_L j^-$. Since $j^-$ is the unique lower cover of $j$ and $j \wedge j' \le_L j$, this forces $j \wedge j' = j$, i.e., $j <_L j'$.
- Dually, if $j \downarrow. m_{j'}$, then $j \not\le_L m_{j'}$ and $j^- \le_L m_{j'}$. Since $j \updownarrow m_j$, we also have $j \not\le_L m_j$ and $j^- \le_L m_j$, so $j \wedge m_j = j \wedge m_{j'} = j^-$. By meet-semidistributivity ($SD_\wedge$), $j \wedge (m_j \vee m_{j'}) = j^- < j$, so $j \not\le_L m_j \vee m_{j'}$. Because $j \uparrow m_j$ implies $j \le_L m_j^+$, we cannot have $m_j^+ \le_L m_j \vee m_{j'}$. Since $m_j^+$ is the unique upper cover of $m_j$ and $m_j \le_L m_j \vee m_{j'}$, this forces $m_j \vee m_{j'} = m_j$, i.e., $m_{j'} <_L m_j$.

In both cases $(j, j') \in P_L$. $\square$

*(Remark: $R_L^*$ equals the transitive closure of the opposite of Day's dependency relation $D_L$, defined with **non-strict** arrows by $p D_L q \iff (p \neq q \land \exists u \in M : p \uparrow u \land q \downarrow u)$ — allowing $\updownarrow$ at one endpoint. Indeed, in every finite semidistributive lattice, $R_L \subseteq D_L^{\mathrm{op}} \subseteq R_L^*$: if $j' \uparrow. m_j$ or $j \downarrow. m_{j'}$, take $u = m_j$ or $u = m_{j'}$ respectively; conversely, if $j' \uparrow m_{j_u}$ and $j \downarrow m_{j_u}$ with $j \neq j'$, then $(j, j') \in R_L$ when $j_u \in \{j, j'\}$, and $(j, j_u), (j_u, j') \in R_L$ otherwise. Hence $R_L^* = (D_L^{\mathrm{op}})^*$, although $R_L$ itself can be strictly smaller than $D_L^{\mathrm{op}}$ — e.g., in $L_{13}$, $12 \uparrow. 5 \downarrow. 8$ yields $(8, 12) \in D_{L_{13}}^{\mathrm{op}} \setminus R_{L_{13}}$.)*

**Theorem 1 (Exact Maximal Class for `(T3)`).** Let $L$ be any finite semidistributive lattice (including the trivial lattice $|L| = 1$, where $J = M = \emptyset$ and (T3) holds vacuously). Then **(T3)** holds for $L$ if and only if **either**:
1. $L$ is **non-bounded** ($R_L$ is cyclic — in which case $P_L \supseteq R_L$ is also cyclic, so both sides of (T3) are $\emptyset$ and (T3) holds vacuously); **or**
2. $L$ is **bounded** ($R_L$ is acyclic), $P_L$ is acyclic, and $R_L^* = P_L^*$ — equivalently, $P_L$ is acyclic and **every cover (Hasse edge) of the strict poset $P_L^*$ belongs to $R_L$**.

**Proof.** Fix any $\mathcal{L}_J \in \mathrm{Lin}(J)$ and its induced $\mathcal{L}_M^*$. For distinct $j, j' \in J$, cell $(j', m_j)$ lies strictly below the diagonal iff $j \;\mathcal{L}_J\; j'$, and cell $(j, m_{j'})$ lies strictly above the diagonal iff $j \;\mathcal{L}_J\; j'$. By Definition 5, $T = (A_L, \mathcal{L}_J, \mathcal{L}_M^*)$ is an IDS iff every $(j, j') \in R_L$ satisfies $j \;\mathcal{L}_J\; j'$, i.e., $\mathcal{L}_J \in \mathrm{Lin}(R_L)$. Likewise, $\mathcal{L}_J$ extends $(J, \le_L)$ and $\mathcal{L}_M^*$ extends $(M, \ge_L)$ iff every $(j, j') \in P_L$ satisfies $j \;\mathcal{L}_J\; j'$, i.e., $\mathcal{L}_J \in \mathrm{Lin}(P_L)$. Thus **(T3)** holds iff $\mathrm{Lin}(R_L) = \mathrm{Lin}(P_L)$.

For any directed relation $Q$ on a finite set $J$, $\mathrm{Lin}(Q) = \mathrm{Lin}(Q^*)$, and $\mathrm{Lin}(Q) = \emptyset \iff Q$ is cyclic. Since $R_L \subseteq P_L$ (Lemma 2), if $R_L$ is cyclic then $P_L$ is also cyclic, so $\mathrm{Lin}(R_L) = \emptyset = \mathrm{Lin}(P_L)$. If $R_L$ is acyclic and $P_L$ is cyclic, then $\mathrm{Lin}(R_L) \neq \emptyset = \mathrm{Lin}(P_L)$, so **(T3)** fails. Finally, if both $R_L$ and $P_L$ are acyclic, then $R_L^*$ and $P_L^*$ are strict partial orders with $R_L^* \subseteq P_L^*$: for any two strict partial orders $\prec_1, \prec_2$ on a finite set, $\mathrm{Lin}(\prec_1) = \mathrm{Lin}(\prec_2) \iff \prec_1 = \prec_2$ (if $a \prec_2 b$ and $a \not\prec_1 b$, then extending $\prec_1$ with $b \prec a$ remains acyclic and yields a linear extension of $\prec_1$ placing $b$ before $a$). Thus **(T3)** holds iff $R_L^* = P_L^*$. Finally, for acyclic $P_L$ and $R_L \subseteq P_L$, we have $R_L^* = P_L^* \iff \mathrm{Cov}(P_L^*) \subseteq R_L$: if $R_L^* = P_L^*$ and $(a, b) \in \mathrm{Cov}(P_L^*)$, then any path from $a$ to $b$ in $R_L \subseteq P_L^*$ of length $\ge 2$ would produce an intermediate element $a \prec_{P_L^*} c \prec_{P_L^*} b$, impossible, so $(a, b) \in R_L$; conversely, if $\mathrm{Cov}(P_L^*) \subseteq R_L$, then $P_L^* = \mathrm{Cov}(P_L^*)^* \subseteq R_L^* \subseteq P_L^*$. $\square$

*(Thus Theorem 1 characterizes the exact maximal class of finite semidistributive lattices — and clause (2) the exact maximal class of finite bounded lattices — satisfying **(T3)**, strictly containing Caspard's Proposition 3 class.)*
