# Disproof of Werner's Conjecture (`arXiv:math/0512131v1`): Property (L) Fails for Convex $6$- and $7$-Polytopes

## Theorem (Main Result)

For a convex $d$-polytope $P$ with $f$-vector $f(P) = (f_0(P), \dots, f_{d-1}(P))$, recall Werner's property $\mathrm{(L)}$ (`unimodality.tex` L69, standardly called log-concavity):
$$
f_k(P)^2 \ge f_{k-1}(P)\, f_{k+1}(P) \qquad \text{for all } k \in \{1, \dots, d - 2\}.
$$
Werner conjectured (`unimodality.tex` L346–348) that $\mathrm{(L)}$ holds for all convex $d$-polytopes of dimension $d \le 7$.

This conjecture is **false** in both dimension $d = 6$ and dimension $d = 7$:

1. **($d = 6$ counterexample.)** Let $C_6(n)$ denote the cyclic $6$-polytope on $n$ vertices (a simplicial convex $6$-polytope), and let $C_6(10)^\Delta$ denote the polar dual of $C_6(10)$ (a simple convex $6$-polytope). The connected sum $P_6 := C_6(33) \# C_6(10)^\Delta$ is a convex $6$-polytope with $f$-vector
   $$
   f(P_6) = (82,\; 678,\; 5641,\; 14013,\; 13443,\; 4475),
   $$
   and at $k = 1$,
   $$
   f_1(P_6)^2 - f_0(P_6)\, f_2(P_6) = 678^2 - 82 \cdot 5641 = 459{,}684 - 462{,}562 = -2{,}878 < 0.
   $$
2. **($d = 7$ counterexample.)** The connected sum $P_7 := C_7(34) \# C_7(11)^\Delta$ is a convex $7$-polytope with $f$-vector
   $$
   f(P_7) = (103,\; 806,\; 6355,\; 22940,\; 37635,\; 28475,\; 8130),
   $$
   and at $k = 1$,
   $$
   f_1(P_7)^2 - f_0(P_7)\, f_2(P_7) = 806^2 - 103 \cdot 6355 = 649{,}636 - 654{,}565 = -4{,}929 < 0.
   $$
3. **(Infinite families in $d = 6$ and $d = 7$.)** For every integer $m \ge 19$, the convex $6$-polytope $C_6(m^2) \# C_6(m)^\Delta$ violates $\mathrm{(L)}$ at $k = 1$ (with deficit $-\Theta(m^9) \to -\infty$). For every integer $m \ge 25$, the convex $7$-polytope $C_7(m^2) \# C_7(m)^\Delta$ violates $\mathrm{(L)}$ at $k = 1$ (with deficit $-\Theta(m^9) \to -\infty$). *(Numerically, the $n = m^2$ families already violate $\mathrm{(L)}$ starting at $m = 11$ for $d = 6$ and $m = 12$ for $d = 7$.)*

---

## Section 1. Realizability and $f$-Vector of Connected Sums $P \# Q$

For completeness, we give a self-contained geometric realization proof of the connected sum $P \# Q$ (cf. Ziegler, *Lectures on Polytopes*, GTM 152, p. 274; and Werner `math/0512131v1`, `Proposition prop:f-consum`, `unimodality.tex` L282–312).

**Lemma 1 (Connected sum of a simplicial and a simple $d$-polytope).** Let $d \ge 3$, let $P \subset \mathbb{R}^d$ be a simplicial convex $d$-polytope, and let $Q \subset \mathbb{R}^d$ be a simple convex $d$-polytope. Then there exists a convex $d$-polytope $P \# Q \subset \mathbb{R}^d$ whose $f$-vector is given by
$$
f_i(P \# Q) = \begin{cases}
f_i(P) + f_i(Q) - 1 & \text{if } i \in \{0, d - 1\}, \\
f_i(P) + f_i(Q) & \text{if } 1 \le i \le d - 2.
\end{cases}
$$

*Proof.* **Step 1 (Vertex truncation of $Q$).** Pick a vertex $v$ of $Q$. Because $Q$ is simple, $v$ lies on exactly $d$ facets $G_1, \dots, G_d$ of $Q$ and on exactly $d$ edges $e_1, \dots, e_d$ (with $e_j = Q \cap \bigcap_{i \ne j} G_i$), and the remaining facets $G_{d+1}, \dots, G_s$ of $Q$ do not contain $v$. Choose a hyperplane $H = \{x \in \mathbb{R}^d : c^T x = \gamma\}$ strictly separating $v$ ($c^T v > \gamma$) from all other vertices of $Q$ ($c^T u < \gamma$ for all $u \in \operatorname{vert}(Q) \setminus \{v\}$). Set $Q' := Q \cap \{x : c^T x \le \gamma\}$. Then $Q'$ is a convex $d$-polytope whose facets are:
- the new facet $F_Q := Q \cap H$, which is a $(d - 1)$-simplex with vertices $w_j := e_j \cap H$ ($j = 1, \dots, d$);
- the truncated facets $G_i' := G_i \cap \{x : c^T x \le \gamma\}$ ($i = 1, \dots, d$), each meeting $F_Q$ in the $(d - 2)$-simplex facet $\operatorname{conv}(\{w_j : j \ne i\})$ of $F_Q$;
- the untouched facets $G_{d+1}, \dots, G_s$, each disjoint from $F_Q$.

Every proper face of $Q$ not equal to $\{v\}$ survives bijectively as a proper face of $Q'$ (intersected with $\{c^T x \le \gamma\}$), while $\{v\}$ is removed and replaced by the nonempty faces of the $(d - 1)$-simplex $F_Q$ (comprising $\binom{d}{i+1}$ faces of dimension $i$ for $0 \le i \le d - 1$). Thus
$$
f_i(Q') = f_i(Q) + \binom{d}{i + 1} - \delta_{i, 0} \qquad (0 \le i \le d - 1).
$$

**Step 2 (Projective gluing of $P$ onto $F_Q$).** Pick a facet $F_P$ of $P$. Because $P$ is simplicial, $F_P$ is a $(d - 1)$-simplex. Let $K_1, \dots, K_r$ be the facets of $P$ other than $F_P$. Choose coordinates $x = (x', x_d) \in \mathbb{R}^{d-1} \times \mathbb{R}$ (by applying an invertible affine transformation to $\mathbb{R}^d$) so that $H = \{x_d = 0\}$, $Q' \subseteq \{x_d \le 0\}$ (so $q_d < 0$ for every $q \in \operatorname{vert}(Q') \setminus F_Q$), and the origin $0 = (0', 0)$ lies in $\operatorname{relint}(F_Q)$. Apply an invertible affine transformation to $P$ so that $F_P = F_Q$ and $P \subseteq \{x_d \ge 0\}$ (so $p_d > 0$ for every $p \in \operatorname{vert}(P) \setminus F_Q$).

Write the facet-defining inequality of each $K_j$ ($j = 1, \dots, r$) as $a_j^T x' + b_j x_d \le c_j$. Because $0 \in \operatorname{relint}(F_Q)$ lies on no facet $K_j \ne F_P$, we have $c_j > 0$ strictly for all $j = 1, \dots, r$. Choose $t > 0$ sufficiently small that for every $p = (p', p_d) \in \operatorname{vert}(P) \setminus F_Q$:
1. $\frac{t}{t + p_d} p' \in \operatorname{relint}(F_Q)$ (possible since $p_d > 0$ and $0 \in \operatorname{relint}(F_Q)$ is open in $\mathbb{R}^{d-1}$); and
2. $b_j + \frac{c_j}{t} > 0$ for every $j = 1, \dots, r$ (possible since $c_j > 0$).

Consider the projective transformation $\psi(x', x_d) := \bigl(\frac{x'}{1 + x_d/t},\; \frac{x_d}{1 + x_d/t}\bigr)$. Because $1 + x_d/t > 0$ on all of $\{x_d \ge 0\} \supseteq P$, $\psi$ is well-defined and maps $P$ to a projectively equivalent (hence combinatorially isomorphic) convex $d$-polytope $\widetilde{P} := \psi(P)$ satisfying:
- $\psi(x', 0) = (x', 0)$ for all $(x', 0) \in F_Q$, so $F_Q$ remains a facet of $\widetilde{P}$ and $\widetilde{P} \subseteq \{x_d \ge 0\}$;
- for every $\tilde{p} = \psi(p) \in \operatorname{vert}(\widetilde{P}) \setminus F_Q$, we have $\tilde{p}' = \frac{t}{t + p_d} p' \in \operatorname{relint}(F_Q)$ and $\tilde{p}_d = \frac{t p_d}{t + p_d} > 0$;
- each facet $\widetilde{K}_j := \psi(K_j)$ of $\widetilde{P}$ has defining inequality $a_j^T x' + \tilde{b}_j x_d \le c_j$ where $\tilde{b}_j := b_j + \frac{c_j}{t} > 0$.

*(Check: substituting $x = \psi(z)$ gives $a_j^T z' + b_j z_d \le c_j \iff a_j^T \frac{z'}{1+z_d/t} + b_j \frac{z_d}{1+z_d/t} \le \frac{c_j}{1+z_d/t} = c_j (1 - \frac{x_d}{t}) \iff a_j^T x' + (b_j + c_j/t) x_d \le c_j$.)*

Now for $\varepsilon > 0$, apply the invertible linear scaling $S_\varepsilon(x', x_d) := (x', \varepsilon x_d)$ and set $P_\varepsilon := S_\varepsilon(\widetilde{P})$. Then $P_\varepsilon$ is affinely isomorphic to $\widetilde{P}$ (hence combinatorially isomorphic to $P$), fixes $F_Q$ pointwise, lies in $\{x_d \ge 0\}$, and has facets $F_Q$ and $K_j^\varepsilon := S_\varepsilon(\widetilde{K}_j)$ with defining inequalities $a_j^T x' + (\tilde{b}_j / \varepsilon) x_d \le c_j$.

Write the defining inequality of each facet $G_i'$ ($i = 1, \dots, s$, setting $G_i' := G_i$ for $i > d$) of $Q'$ (other than $F_Q$) as $\alpha_i^T x' + \beta_i x_d \le \gamma_i$. Because $\operatorname{relint}(F_Q)$ is disjoint from every facet $G_i'$, we have $\alpha_i^T x' < \gamma_i$ for all $(x', 0) \in \operatorname{relint}(F_Q)$ and all $i = 1, \dots, s$. Choose $\varepsilon > 0$ small enough that:
1. for every $q = (q', q_d) \in \operatorname{vert}(Q') \setminus F_Q$ (where $q_d < 0$) and every $j = 1, \dots, r$ (where $\tilde{b}_j > 0$), $a_j^T q' + (\tilde{b}_j / \varepsilon) q_d < c_j$;
2. for every $\tilde{p} = (\tilde{p}', \tilde{p}_d) \in \operatorname{vert}(\widetilde{P}) \setminus F_Q$ (where $\tilde{p}' \in \operatorname{relint}(F_Q)$) and every $i = 1, \dots, s$, $\alpha_i^T \tilde{p}' + \beta_i (\varepsilon \tilde{p}_d) < \gamma_i$.

Set $R := \operatorname{conv}(Q' \cup P_\varepsilon)$. By (1) and (2), $R$ is cut out by the exact inequality system
$$
R = \bigcap_{i=1}^s \{x : \alpha_i^T x' + \beta_i x_d \le \gamma_i\} \;\cap\; \bigcap_{j=1}^r \{x : a_j^T x' + (\tilde{b}_j / \varepsilon) x_d \le c_j\}.
$$
Indeed, both inclusions hold:
- ($\subseteq$): Every vertex of $Q'$ satisfies all $\alpha_i, \beta_i, \gamma_i$ inequalities (as $Q'$ does), satisfies $a_j, \tilde{b}_j/\varepsilon, c_j$ strictly if outside $F_Q$ (by (1)), and satisfies $a_j, \tilde{b}_j/\varepsilon, c_j$ if in $F_Q \subseteq P_\varepsilon$. Symmetrically, every vertex of $P_\varepsilon$ satisfies all $a_j, \tilde{b}_j/\varepsilon, c_j$ inequalities, satisfies $\alpha_i, \beta_i, \gamma_i$ strictly if outside $F_Q$ (by (2)), and satisfies them if in $F_Q \subseteq Q'$.
- ($\supseteq$): Let $x = (x', x_d)$ satisfy all $s + r$ inequalities. If $x_d \le 0$, then $x$ satisfies all facet inequalities of $Q'$ (including $x_d \le 0$), so $x \in Q' \subseteq R$. If $x_d \ge 0$, then $x$ satisfies all facet inequalities of $P_\varepsilon$ (including $-x_d \le 0$), so $x \in P_\varepsilon \subseteq R$.

Hence $R = Q' \cup P_\varepsilon$ is a convex $d$-polytope! Moreover, for each $i \in \{1, \dots, s\}$, the hyperplane $\{\alpha_i^T x' + \beta_i x_d = \gamma_i\}$ meets $P_\varepsilon \setminus F_Q$ in $\emptyset$ (by (2)), so it meets $R$ in exactly $G_i'$ (a $(d-1)$-dimensional facet). Symmetrically, for each $j \in \{1, \dots, r\}$, the hyperplane $\{a_j^T x' + (\tilde{b}_j / \varepsilon) x_d = c_j\}$ meets $Q' \setminus F_Q$ in $\emptyset$ (by (1)), so it meets $R$ in exactly $K_j^\varepsilon$ (a $(d-1)$-dimensional facet). Since all other facets are redundant (we just showed $R$ equals the intersection of these $s + r$ halfspaces), the facets of $R$ are precisely $\{G_1', \dots, G_s', K_1^\varepsilon, \dots, K_r^\varepsilon\}$ (in particular, $F_Q$ is no longer a face of $R$, and no two of these facets coincide since $G_i' \subseteq \{x_d \le 0\}$ and $K_j^\varepsilon \subseteq \{x_d \ge 0\}$).

Finally, any nonempty proper face of $R$ is an intersection of a nonempty subset of its facets $\{G_1', \dots, G_s', K_1^\varepsilon, \dots, K_r^\varepsilon\}$:
- Any intersection involving only facets $G_i'$ equals the corresponding face of $Q'$ (since $P_\varepsilon \setminus F_Q$ avoids all $G_i'$, so the intersection lies in $Q'$ and equals its intersection with $Q'$); this yields all nonempty proper faces of $Q'$ not contained in $F_Q$ (and never yields $F_Q$ itself, since no $G_i'$ contains $F_Q$).
- Symmetrically, any intersection involving only facets $K_j^\varepsilon$ lies in $P_\varepsilon$ and equals the corresponding face of $P_\varepsilon$; this yields all nonempty proper faces of $P_\varepsilon$ not contained in $F_Q$ (and never yields $F_Q$ itself, since no $K_j^\varepsilon$ contains $F_Q$).
- Any intersection involving at least one $G_i'$ and at least one $K_j^\varepsilon$ lies in $Q' \cap P_\varepsilon = F_Q$ (since $G_i' \subseteq \{x_d \le 0\}$ and $K_j^\varepsilon \subseteq \{x_d \ge 0\}$, forcing $x_d = 0$, and $R \cap \{x_d = 0\} = F_Q$); hence it is a proper face of $F_Q$ (since no $G_i'$ contains $F_Q$). Conversely, for every nonempty proper face $E$ of the $(d - 1)$-simplex $F_Q$, set $I := \{i \in \{1, \dots, d\} : E \subseteq G_i'\}$ and $J := \{j \in \{1, \dots, r\} : E \subseteq K_j^\varepsilon\}$. Because $E$ is a proper face of $F_Q$, it is the intersection of the ridges ($d - 2$-faces) of $F_Q$ containing $E$; each ridge of $F_Q$ equals $G_i' \cap F_Q$ for a unique $i \in \{1, \dots, d\}$ and equals $K_j^\varepsilon \cap F_Q$ for a unique $j \in \{1, \dots, r\}$. Thus $I$ and $J$ are both nonempty, $\bigcap_{i \in I} (G_i' \cap F_Q) = E$, and $\bigcap_{j \in J} (K_j^\varepsilon \cap F_Q) = E$. Since $I \ne \emptyset$ and $J \ne \emptyset$, the facet intersection $\bigl(\bigcap_{i \in I} G_i'\bigr) \cap \bigl(\bigcap_{j \in J} K_j^\varepsilon\bigr)$ lies in $Q' \cap P_\varepsilon = F_Q$, and therefore equals
  $$
  \Bigl(\bigcap_{i \in I} (G_i' \cap F_Q)\Bigr) \cap \Bigl(\bigcap_{j \in J} (K_j^\varepsilon \cap F_Q)\Bigr) = E \cap E = E.
  $$
  Thus every nonempty proper face of $F_Q$ is indeed a face of $R$!

Thus the proper faces of $R$ are precisely the proper faces of $Q'$ together with the proper faces of $P_\varepsilon$, with the two copies of $F_Q$ itself removed (losing $2$ faces of dimension $d - 1$) and every proper face of $F_Q$ counted once instead of twice (losing $\binom{d}{i+1}$ faces of dimension $i$ for $0 \le i \le d - 2$). Setting $P \# Q := R$:
- For $i = 0$: $f_0(R) = f_0(P) + \bigl(f_0(Q) + d - 1\bigr) - d = f_0(P) + f_0(Q) - 1$.
- For $1 \le i \le d - 2$: $f_i(R) = f_i(P) + \bigl(f_i(Q) + \binom{d}{i+1}\bigr) - \binom{d}{i+1} = f_i(P) + f_i(Q)$.
- For $i = d - 1$: $f_{d-1}(R) = f_{d-1}(P) + \bigl(f_{d-1}(Q) + 1\bigr) - 2 = f_{d-1}(P) + f_{d-1}(Q) - 1$. $\square$

---

## Section 2. Exact Face Numbers of Cyclic Polytopes $C_d(n)$

Let $d \ge 4$ and $n > d$, and let $C_d(n) := \operatorname{conv}\{\gamma(t_1), \dots, \gamma(t_n)\} \subset \mathbb{R}^d$ be the cyclic $d$-polytope on the moment curve $\gamma(t) = (t, t^2, \dots, t^d)$ with $t_1 < t_2 < \dots < t_n$. Then $C_d(n)$ is a simplicial convex $d$-polytope, and by **Gale's evenness criterion** (Ziegler, GTM 152, Theorem 0.7), a $d$-element subset $S \subseteq [n]$ indexes the vertices of a facet of $C_d(n)$ if and only if for every pair $i, j \in [n] \setminus S$ with $i < j$, the number of elements of $S$ strictly between $i$ and $j$ is even (equivalently, every maximal contiguous block of $S$ not containing $1$ or $n$ has even cardinality).

### Lemma 2 (Low-dimensional face numbers of $C_d(n)$ for $d \ge 6$)

For every $d \ge 6$ and $n \ge d + 1$, $C_d(n)$ is $3$-neighborly, so
$$
f_0(C_d(n)) = n, \qquad f_1(C_d(n)) = \binom{n}{2}, \qquad f_2(C_d(n)) = \binom{n}{3}.
$$

*Proof.* For any subset $A \subseteq [n]$ of cardinality $k \in \{1, 2, 3\}$, consider the polynomial
$$
h(t) := \prod_{a \in A} (t - t_a)^2 = c_0 + c_1 t + \dots + c_d t^d.
$$
Because $\deg(h) = 2k \le 6 \le d$, the linear functional $\ell(x_1, \dots, x_d) := c_1 x_1 + \dots + c_d x_d$ satisfies $\ell(\gamma(t_i)) = h(t_i) - c_0 \ge -c_0$ for all $i \in [n]$, with equality if and only if $i \in A$. Therefore the supporting hyperplane $\{x \in \mathbb{R}^d : \ell(x) = -c_0\}$ meets $C_d(n)$ in precisely the $(k - 1)$-simplex $\operatorname{conv}\{\gamma(t_a) : a \in A\}$, so every $k$-element subset of $[n]$ forms a $(k - 1)$-face of $C_d(n)$. Hence $f_{k-1}(C_d(n)) = \binom{n}{k}$ for $k = 1, 2, 3$. $\square$

### Lemma 3 (Facet, ridge, and $(d-3)$-face counts of $C_6(m)$ and $C_7(m)$)

1. For $d = 6$ and $m \ge 7$:
   $$
   f_5(C_6(m)) = \binom{m - 3}{3} + \binom{m - 4}{2} = \frac{m(m - 4)(m - 5)}{6}, \qquad f_4(C_6(m)) = 3\, f_5(C_6(m)) = \frac{m(m - 4)(m - 5)}{2}.
   $$
   In particular, for $m = 10$: $f_5(C_6(10)) = 50$, $f_4(C_6(10)) = 150$, and $f_3(C_6(10)) = 185$ (verified by complete Gale-evenness facet enumeration of all $\binom{10}{6} = 210$ subsets in `verify.py`).
   *Proof.* A $6$-element subset $S \subseteq [m]$ satisfies Gale's evenness criterion if and only if every maximal contiguous block of $S$ not containing $1$ or $m$ has even cardinality. Since $|S| = 6$ is even, the lengths of the maximal block containing $1$ and the maximal block containing $m$ (each taken to be $0$ if absent) have the same parity. This partitions the facets into five mutually disjoint cases (recall that placing $p$ disjoint adjacent pairs $\{x_i, x_i + 1\}$ inside an interval of $L$ integers leaves $L - 2p$ unused elements, giving $\binom{L - p}{p}$ choices, with the convention $\binom{a}{b} = 0$ for $a < b$):
   - **$1 \notin S,\; m \notin S$:** $S$ is a union of $3$ disjoint adjacent pairs in $\{2, \dots, m - 1\}$ ($L = m - 2, p = 3$), giving $\binom{m - 5}{3}$ subsets.
   - **$1 \in S,\; m \notin S$:** the $1$-block has even length, so $S$ is $\{1, 2\}$ union $2$ disjoint adjacent pairs in $\{3, \dots, m - 1\}$ ($L = m - 3, p = 2$), giving $\binom{m - 5}{2}$ subsets.
   - **$1 \notin S,\; m \in S$:** by the reversal symmetry $i \mapsto m + 1 - i$, $\binom{m - 5}{2}$ subsets.
   - **$1 \in S,\; m \in S$, both boundary blocks odd:** removing $1$ and $m$ leaves a $4$-element subset of $\{2, \dots, m - 1\}$ that is a union of $2$ disjoint adjacent pairs ($L = m - 2, p = 2$; any pair adjacent to $1$ or $m$ merges into an odd boundary block), giving $\binom{m - 4}{2}$ subsets.
   - **$1 \in S,\; m \in S$, both boundary blocks even:** $\{1, 2, m - 1, m\} \subseteq S$, and the remaining $2$ elements form $1$ adjacent pair in $\{3, \dots, m - 2\}$ ($L = m - 4, p = 1$), giving $\binom{m - 5}{1}$ subsets.

   Summing via Pascal's identity gives, for all $m \ge 7$,
   $$
   f_5(C_6(m)) = \binom{m - 5}{3} + 2\binom{m - 5}{2} + \binom{m - 4}{2} + \binom{m - 5}{1} = \binom{m - 4}{3} + 2\binom{m - 4}{2} = \binom{m - 3}{3} + \binom{m - 4}{2} = \frac{m(m - 4)(m - 5)}{6}.
   $$
   Because every facet of a simplicial $6$-polytope is a $5$-simplex (having $6$ ridges) and every ridge lies in exactly $2$ facets, double-counting facet–ridge incidences gives $2 f_4(C_6(m)) = 6 f_5(C_6(m))$, i.e., $f_4(C_6(m)) = 3 f_5(C_6(m)) = \frac{m(m - 4)(m - 5)}{2}$.

2. For $d = 7$ and $m \ge 8$:
   $$
   f_6(C_7(m)) = 2\binom{m - 4}{3} = \frac{(m - 4)(m - 5)(m - 6)}{3}, \qquad f_5(C_7(m)) = \frac{7}{2} f_6(C_7(m)) = \frac{7(m - 4)(m - 5)(m - 6)}{6}.
   $$
   In particular, for $m = 11$: $f_6(C_7(11)) = 2\binom{7}{3} = 70$, $f_5(C_7(11)) = 245$, and $f_4(C_7(11)) = 371$ (verified by complete Gale-evenness facet enumeration of all $\binom{11}{7} = 330$ subsets in `verify.py`).
   *Proof.* Since $|S| = 7$ is odd and all interior blocks of a Gale-even $7$-subset $S \subseteq [m]$ have even length, the lengths of the $1$-block and $m$-block have opposite parity, so exactly one of them is odd (and in particular nonempty). By the reversal symmetry $i \mapsto m + 1 - i$, it suffices to count those with an odd $1$-block and multiply by $2$. Removing $1$ leaves a $6$-element subset $S' \subseteq \{2, \dots, m\}$ all of whose maximal contiguous blocks have even length (a block touching $2$ merges with $1$ into an odd $1$-block; a block touching $m$ is the $m$-block of $S$, which must be even). Equivalently, $S'$ is a union of $3$ disjoint adjacent pairs in $\{2, \dots, m\}$ ($L = m - 1, p = 3$), counted by $\binom{m - 4}{3}$. Multiplying by $2$ yields $f_6(C_7(m)) = 2\binom{m - 4}{3} = \frac{(m - 4)(m - 5)(m - 6)}{3}$. Finally, double-counting facet–ridge incidences in a simplicial $7$-polytope (each $6$-simplex facet has $7$ ridges, each ridge lies in $2$ facets) gives $f_5(C_7(m)) = \frac{7}{2} f_6(C_7(m))$. $\square$

---

## Section 3. Explicit Counterexamples in $d = 6$ and $d = 7$

By polar duality, for any simplicial $d$-polytope $C_d(m)$, its polar dual $Q := C_d(m)^\Delta$ is a simple convex $d$-polytope with $f_i(Q) = f_{d-1-i}(C_d(m))$ for all $0 \le i \le d - 1$.

### Counterexample 1: $d = 6$, $P_6 := C_6(33) \# C_6(10)^\Delta$

- For $P = C_6(33)$ (Lemma 2; complete $f$-vector cross-checked via Dehn–Sommerville in `verify.py`):
  $$f_0(P) = 33, \qquad f_1(P) = \binom{33}{2} = 528, \qquad f_2(P) = \binom{33}{3} = 5456$$
  (full $f$-vector: $(33, 528, 5456, 13893, 13398, 4466)$).
- For $Q = C_6(10)^\Delta$ (Lemma 3(1) and complete Gale-evenness enumeration in `verify.py`):
  $$f_0(Q) = f_5(C_6(10)) = 50, \qquad f_1(Q) = f_4(C_6(10)) = 150, \qquad f_2(Q) = f_3(C_6(10)) = 185$$
  (full $f$-vector: $(50, 150, 185, 120, 45, 10)$).
- By Lemma 1, the convex $6$-polytope $P_6 = P \# Q$ has
  $$f_0(P_6) = 33 + 50 - 1 = 82, \qquad f_1(P_6) = 528 + 150 = 678, \qquad f_2(P_6) = 5456 + 185 = 5641$$
  (full $f$-vector: $(82, 678, 5641, 14013, 13443, 4475)$; Euler–Poincaré check: $82 - 678 + 5641 - 14013 + 13443 - 4475 = 0$).
- Checking $\mathrm{(L)}$ at $k = 1$:
  $$f_1(P_6)^2 = 678^2 = 459{,}684 < 462{,}562 = 82 \cdot 5641 = f_0(P_6)\, f_2(P_6),$$
  with deficit $f_1(P_6)^2 - f_0(P_6)\, f_2(P_6) = -2{,}878 < 0$.

### Counterexample 2: $d = 7$, $P_7 := C_7(34) \# C_7(11)^\Delta$

- For $P = C_7(34)$ (Lemma 2; complete $f$-vector cross-checked via Dehn–Sommerville in `verify.py`):
  $$f_0(P) = 34, \qquad f_1(P) = \binom{34}{2} = 561, \qquad f_2(P) = \binom{34}{3} = 5984$$
  (full $f$-vector: $(34, 561, 5984, 22625, 37470, 28420, 8120)$).
- For $Q = C_7(11)^\Delta$ (Lemma 3(2) and complete Gale-evenness enumeration in `verify.py`):
  $$f_0(Q) = f_6(C_7(11)) = 70, \qquad f_1(Q) = f_5(C_7(11)) = 245, \qquad f_2(Q) = f_4(C_7(11)) = 371$$
  (full $f$-vector: $(70, 245, 371, 315, 165, 55, 11)$).
- By Lemma 1, the convex $7$-polytope $P_7 = P \# Q$ has
  $$f_0(P_7) = 34 + 70 - 1 = 103, \qquad f_1(P_7) = 561 + 245 = 806, \qquad f_2(P_7) = 5984 + 371 = 6355$$
  (full $f$-vector: $(103, 806, 6355, 22940, 37635, 28475, 8130)$; Euler–Poincaré check: $103 - 806 + 6355 - 22940 + 37635 - 28475 + 8130 = 2$).
- Checking $\mathrm{(L)}$ at $k = 1$:
  $$f_1(P_7)^2 = 806^2 = 649{,}636 < 654{,}565 = 103 \cdot 6355 = f_0(P_7)\, f_2(P_7),$$
  with deficit $f_1(P_7)^2 - f_0(P_7)\, f_2(P_7) = -4{,}929 < 0$.

---

## Section 4. Infinite Families in $d = 6$ and $d = 7$

For both $d = 6$ and $d = 7$, set $n = m^2$ and consider the convex $d$-polytope $R_{d, m} := C_d(m^2) \# C_d(m)^\Delta$. By Lemmas 1, 2, 3, and positivity of $f_2(Q)$:

1. **($d = 6$, all $m \ge 19$.)** Let $q_m := f_0(C_6(m)^\Delta) = \frac{m(m - 4)(m - 5)}{6}$. Then:
   - $f_0(R_{6,m}) = q_m + m^2 - 1 > q_m = \frac{m(m-4)(m-5)}{6}$;
   - $f_1(R_{6,m}) = 3 q_m + \frac{m^2(m^2 - 1)}{2} < \frac{m^3}{2} + \frac{m^4}{2} = \frac{m^3(m + 1)}{2}$;
   - $f_2(R_{6,m}) = f_2(C_6(m)^\Delta) + \frac{m^2(m^2 - 1)(m^2 - 2)}{6} > \frac{m^2(m^2 - 1)(m^2 - 2)}{6}$.

   Hence
   $$
   36\bigl(f_0 f_2 - f_1^2\bigr) > m^3(m - 4)(m - 5)(m^2 - 1)(m^2 - 2) - 9 m^6(m + 1)^2 = m^3(m + 1)\Bigl[(m - 4)(m - 5)(m - 1)(m^2 - 2) - 9 m^3(m + 1)\Bigr].
   $$
   For all $m \ge 19$:
   - $(m - 4)(m - 5) = m^2 - 9m + 20 \ge m^2\bigl(1 - \frac{9}{19}\bigr) = \frac{10}{19} m^2$;
   - $(m - 1)(m^2 - 2) = m^3 - m^2 - 2m + 2 > m^3\bigl(1 - \frac{1}{19} - \frac{2}{361}\bigr) = \frac{340}{361} m^3$;
   - $9 m^3(m + 1) \le 9 \cdot \frac{20}{19} m^4 = \frac{180}{19} m^4$.

   Thus $(m - 4)(m - 5)(m - 1)(m^2 - 2) > \frac{10 \cdot 340}{19 \cdot 361} m^5 = \frac{3400}{6859} m^5$, and for $m \ge 20$ we immediately have $\frac{3400}{6859} m \ge \frac{68000}{6859} > \frac{64980}{6859} = \frac{180}{19}$! (For $m = 19$, direct evaluation gives $15 \cdot 14 \cdot 18 \cdot 359 - 9 \cdot 19^3 \cdot 20 = 1{,}357{,}020 - 1{,}234{,}620 = 122{,}400 > 0$.) Therefore $f_1(R_{6,m})^2 < f_0(R_{6,m})\, f_2(R_{6,m})$ for every integer $m \ge 19$. *(And `verify.py` verifies exact negativity directly for all $m \in \{11, \dots, 50\}$.)*

2. **($d = 7$, all $m \ge 25$.)** Let $r_m := f_0(C_7(m)^\Delta) = \frac{(m - 4)(m - 5)(m - 6)}{3}$. Then:
   - $f_0(R_{7,m}) = r_m + m^2 - 1 > r_m = \frac{(m - 4)(m - 5)(m - 6)}{3}$;
   - $f_1(R_{7,m}) = \frac{7}{2} r_m + \frac{m^2(m^2 - 1)}{2} < \frac{7}{6} m^3 + \frac{1}{2} m^4$;
   - $f_2(R_{7,m}) > \frac{m^2(m^2 - 1)(m^2 - 2)}{6}$.

   For all $m \ge 25$: $m - 6 \ge \frac{19}{25} m$, so $r_m > \frac{1}{3} \cdot \bigl(\frac{19}{25}\bigr)^3 m^3 = \frac{6859}{46875} m^3 > \frac{1}{7} m^3$; $\frac{7}{6} m^3 + \frac{1}{2} m^4 \le \bigl(\frac{7}{150} + \frac{1}{2}\bigr) m^4 = \frac{41}{75} m^4$; and $\frac{m^2(m^2-1)(m^2-2)}{6} > \frac{m^6}{7}$. Thus
   $$
   f_0 f_2 > \frac{1}{49} m^9, \qquad f_1^2 < \frac{1681}{5625} m^8.
   $$
   Since $\frac{m}{49} \ge \frac{25}{49} > \frac{1}{2} > \frac{1681}{5625}$ for all $m \ge 25$, we get $f_1(R_{7,m})^2 < f_0(R_{7,m})\, f_2(R_{7,m})$ for every integer $m \ge 25$. *(And `verify.py` verifies exact negativity directly for all $m \in \{12, \dots, 50\}$.)* $\blacksquare$
