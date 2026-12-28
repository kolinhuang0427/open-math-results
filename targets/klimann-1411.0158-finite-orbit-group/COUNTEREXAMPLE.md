# Counterexample: `G = S_3` Has an Infinite Orbit Group

## Answer

**No.** The conjecture of Klimann, Picantin, and Savchuk (`arXiv:1411.0158v2`, Section 2, lines `L462–464`; *Journal of Algebra* **445**:433–457, Jan 2016, `doi:10.1016/j.jalgebra.2015.07.003`) — *"For each finite automaton group $G$ all of the orbit groups of $G$ are finite"* — is **false**.

## The Finite Automaton Group $G = S_3$

Let $X = \{0, 1, 2\}$ with its standard increasing order $0 < 1 < 2$. Let $\mathcal{A}$ be the minimal, invertible, bireversible 2-state Mealy automaton over $X$ with state set $Q = \{s_1, s_2\}$ defined by the wreath recursion:
$$
s_1 = (s_1, s_1, s_1)\,(0\;1), \qquad s_2 = (s_2, s_2, s_2)\,(0\;1\;2).
$$
Equivalently, $s_1$ and $s_2$ act **diagonally** (letter by letter) on $X^*$ by the permutations $(0\;1)$ and $(0\;1\;2)$, respectively:
$$
g(x_1 x_2 \cdots x_n) = g(x_1) g(x_2) \cdots g(x_n) \qquad \forall g \in G = \langle s_1, s_2 \rangle = S_3,
$$
and $g|_v = g$ for every $g \in G$ and every $v \in X^*$.
- $\mathcal{A}$ is invertible, reversible, bireversible, and minimal ($s_1(2) = 2 \ne 0 = s_2(2)$).
- $G = \langle (0\;1), (0\;1\;2) \rangle \cong S_3$ is **finite** of order $6$. (Note that by `L420`, $G_{\mathcal{O}} = \langle (\overline{g|_v})_v : g \in G, v \in X^{\mathrm{cw}(G)} \rangle$ does not depend on the choice of generating automaton, e.g., $Q = \{s_1, s_2\}$ or $Q = S_3$.)

## Step 1: Maximum Transitivity Level $\mathrm{cw}(G) = 1$ and Orbital Tree $T_{\mathcal{O}}$

- On level $0$ ($X^0 = \{\varepsilon\}$) and level $1$ ($X^1 = \{0, 1, 2\}$), $G = S_3$ acts transitively.
- On level $2$ ($X^2$), because $g(xy) = g(x)g(y)$ preserves equality of coordinates, $X^2$ decomposes into exactly two orbits:
  $$\{00, 11, 22\} \quad (\text{size } 3) \qquad \text{and} \qquad \mathcal{O} = \{01, 02, 10, 12, 20, 21\} \quad (\text{size } 6).$$
  ($\mathcal{O}$ is a single orbit because $S_3$ is $2$-transitive on $\{0, 1, 2\}$.)

Hence $\mathrm{cw}(G) = 1$, and $k = |\mathcal{O}|/|X|^1 = 6/3 = 2$.

By Definition `\ref{def:orbital_tree}` (`L374–375`), $T_{\mathcal{O}}$ consists of all words in $\{0, 1, 2\}^*$ with no two equal consecutive letters. Since every non-identity $g \in S_3$ moves some $x \in X^1 \subset T_{\mathcal{O}}$, the action of $G$ on $T_{\mathcal{O}}$ is faithful: $\mathrm{St}_G(T_{\mathcal{O}}) = \{\mathrm{id}\}$ and $\overline{G} = G = S_3$.

## Step 2: Explicit Generators in $G_{\mathcal{O}}$

With $Y = \{1, 2\}$ and the increasing order $0 < 1 < 2$ (`L404–406`), the children of each $v \in X^1$ in $T_{\mathcal{O}}$ ordered increasingly are:
- $v = 0$: $01$ (label $1$), $02$ (label $2$);
- $v = 1$: $10$ (label $1$), $12$ (label $2$);
- $v = 2$: $20$ (label $1$), $21$ (label $2$).

Consider the three elements of $G_{\mathcal{O}}$ induced by $s_2 = (0\;1\;2)$ (recall $s_2|_v = s_2$ for all $v \in X$):
$$
a := (\overline{s_2|_0})_0 = (\overline{s_2})_0, \qquad
b := (\overline{s_2|_1})_1 = (\overline{s_2})_1, \qquad
c := (\overline{s_2|_2})_2 = (\overline{s_2})_2.
$$
By `eqn:orbit_aut` (`L427`, `L435`), computing $s_2(vx)$ for each $v \in X$ and child $x \in X \setminus \{v\}$:
- At $v = 0$ ($s_2(0) = 1$): $s_2(01) = 12$ ($1 \mapsto 2$, section $(\overline{s_2})_1 = b$) and $s_2(02) = 10$ ($2 \mapsto 1$, section $(\overline{s_2})_2 = c$). Thus
  $$a = (b, c)\,(1\;2).$$
- At $v = 1$ ($s_2(1) = 2$): $s_2(10) = 21$ ($1 \mapsto 2$, section $(\overline{s_2})_0 = a$) and $s_2(12) = 20$ ($2 \mapsto 1$, section $(\overline{s_2})_2 = c$). Thus
  $$b = (a, c)\,(1\;2).$$
- At $v = 2$ ($s_2(2) = 0$): $s_2(20) = 01$ ($1 \mapsto 1$, section $(\overline{s_2})_0 = a$) and $s_2(21) = 02$ ($2 \mapsto 2$, section $(\overline{s_2})_1 = b$). Thus
  $$c = (a, b).$$

*(Note: Because any total order on a $3$-element set has a unique maximum or minimum element $v_{\mathrm{id}}$ mapped by $s_2$ to the minimum or maximum respectively—so $s_2$ preserves the order of the two children of $v_{\mathrm{id}}$ while both remaining vertices place $v_{\mathrm{id}}$ at the same child index, either both at $1$ or both at $2$—replacing $0 < 1 < 2$ by any of the other $5$ total orders on $X$ produces the exact same wreath recursion up to relabeling $(a, b, c)$ and/or swapping $1 \leftrightarrow 2$.)*

## Step 3: Proof That $a \in G_{\mathcal{O}}$ Has Infinite Order (Hence $|G_{\mathcal{O}}| = \infty$)

We use the paper's exact action convention (`L266`, `L275`): $gh(y) = h(g(y))$, and for any word $w = g_1 g_2 \cdots g_r \in \{a, b, c\}^*$ and $y \in Y^*$,
$$w|_y = g_1|_y \cdot g_2|_{g_1(y)} \cdots g_r|_{g_1 \cdots g_{r-1}(y)}.$$

For $w \in \{a, b, c\}^*$, let $n_a(w), n_b(w), n_c(w)$ denote the numbers of occurrences of $a, b, c$ in $w$. Since $\lambda(a) = \lambda(b) = (1\;2)$ and $\lambda(c) = \mathrm{id}$, the root permutation of $w$ on $Y = \{1, 2\}$ is $\lambda(w) = (1\;2)^{n_a(w) + n_b(w)}$.

**Lemma.** *If $n_a(w) + n_b(w)$ is odd, then $\lambda(w^2) = \mathrm{id}$ and the word $w' := w^2|_1 = w|_1 \cdot w|_2 \in \{a, b, c\}^*$ satisfies*
$$
n_a(w') = n_b(w) + n_c(w), \qquad
n_b(w') = n_a(w) + n_c(w), \qquad
n_c(w') = n_a(w) + n_b(w).
$$

*Proof.* Since $n_a(w) + n_b(w)$ is odd, $\lambda(w) = (1\;2)$ swaps $1 \leftrightarrow 2$, so $\lambda(w^2) = \mathrm{id}$ and `L275` gives $w^2|_1 = w|_1 \cdot w|_{\lambda(w)(1)} = w|_1 \cdot w|_2$. Writing $w = g_1 \cdots g_r$, for each $t \in \{1, \dots, r\}$ let $p_t = g_1 \cdots g_{t-1}(1) \in \{1, 2\}$ and $q_t = g_1 \cdots g_{t-1}(2) \in \{1, 2\}$. Because $g_1 \cdots g_{t-1}$ acts as a bijection on $\{1, 2\}$, we have $\{p_t, q_t\} = \{1, 2\}$. Thus the two factors $g_t|_{p_t}$ and $g_t|_{q_t}$ contributed by position $t$ to $w|_1 \cdot w|_2$ are $\{g_t|_1, g_t|_2\}$: $\{b, c\}$ if $g_t = a$, $\{a, c\}$ if $g_t = b$, and $\{a, b\}$ if $g_t = c$. Summing over $t = 1, \dots, r$ yields the stated counts. $\square$

**Claim.** *For every integer $k \ge 0$, the element $a^{2^k}$ fixes the vertex $1^k \in Y^k$, and its section $w_k := a^{2^k}|_{1^k}$ (represented as a word in $\{a, b, c\}^*$) satisfies $n_a(w_k) + n_b(w_k) \equiv 1 \pmod 2$, with $(n_a(w_k), n_b(w_k), n_c(w_k)) \equiv (0, 1, 1) \pmod 2$ for all $k \ge 1$.*

*Proof by induction on $k$:*
- *Base case ($k = 0$):* $a^{1}$ fixes $\varepsilon$, $w_0 = a$, and $(n_a(w_0), n_b(w_0), n_c(w_0)) = (1, 0, 0)$, so $n_a(w_0) + n_b(w_0) = 1 \equiv 1 \pmod 2$.
- *Inductive step ($k \to k+1$):* By the induction hypothesis, $a^{2^k}$ fixes $1^k$ and $w_k = a^{2^k}|_{1^k}$ has $n_a(w_k) + n_b(w_k)$ odd. Then $a^{2^{k+1}} = a^{2^k} \cdot a^{2^k}$ fixes $1^k$ with section $a^{2^{k+1}}|_{1^k} = w_k \cdot w_k = w_k^2$ (by `L275`). By the Lemma, $\lambda(w_k^2) = \mathrm{id}$, so $a^{2^{k+1}}$ fixes $1^{k+1}$ and $w_{k+1} = a^{2^{k+1}}|_{1^{k+1}} = w_k^2|_1$ has counts:
  - If $k = 0$: $(0+0, 1+0, 1+0) = (0, 1, 1) \equiv (0, 1, 1) \pmod 2$.
  - If $k \ge 1$: by IH, $(n_a, n_b, n_c) \equiv (0, 1, 1) \pmod 2$, so $(n_b+n_c, n_a+n_c, n_a+n_b) \equiv (2, 1, 1) \equiv (0, 1, 1) \pmod 2$.
  In both cases $n_a(w_{k+1}) + n_b(w_{k+1}) \equiv 1 \pmod 2$. $\square$

**Infinite order:** For every $k \ge 0$, the Claim implies $\lambda(w_k) = (1\;2)$, so $a^{2^k}(1^{k+1}) = 1^k 2 \ne 1^{k+1}$. On the finite binary tree $Y^{k+1}$, the automorphism group $\mathrm{Aut}(Y^{k+1})$ is an iterated wreath product of $C_2$ and hence a finite $2$-group of order $2^{2^{k+1}-1}$. Therefore the order of the permutation induced by $a$ on $Y^{k+1}$ is a power of $2$ that does not divide $2^k$, so it is at least $2^{k+1}$. If $a$ had finite order $m$, then $m$ would be divisible by the order of $a$ on $Y^{k+1}$ for every $k \ge 0$, forcing $m \ge 2^{k+1}$ for all $k \ge 0$, a contradiction.

Thus $a \in G_{\mathcal{O}}$ has infinite order, so the orbit group $G_{\mathcal{O}}$ of the finite automaton group $G = S_3$ is **infinite**. $\blacksquare$

## Remarks

1. **Independence of the generating automaton:** By `L420`, $G_{\mathcal{O}}$ depends only on the finite group $G = S_3$ acting diagonally on $X^*$, not on whether we present it by the $2$-state bireversible automaton $\{s_1, s_2\}$ or the full $6$-state group automaton $S_3$.
2. **Independence of the total order on $X$:** All $6$ total orders on $\{0, 1, 2\}$ yield the exact same infinite orbit group (up to relabeling).
3. **Note on arbitrary non-order bijections $\psi_v$:** While `L405` explicitly specifies the increasing order $0 < 1 < 2$, for $S_3$ a cyclic choice of $\psi_v$ happens to make $G_{\mathcal{O}} \cong C_2$ finite; however, already for $G = S_4$ acting diagonally on $\{0, 1, 2, 3\}^*$ with $g = (0\;1\;2\;3)$, fixing $\psi_0 = (1, 2, 3)$ and ranging $(\psi_1, \psi_2, \psi_3)$ over all $6^3 = 216$ bijections yields $192/216$ choices with some generator $(\overline{g})_v$ ($v \in \{0,1,2,3\}$) of order $\ge 20$ on $Y^5$ ($189/216$ at $v = 0$), and the standard increasing order yields order $243 = 3^5$ on $Y^5$ (verified in `verify.py`, Check 8).
