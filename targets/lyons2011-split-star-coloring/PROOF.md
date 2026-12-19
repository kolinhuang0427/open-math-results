# NP-Completeness of Star Colouring on Split Graphs (and Complete $H$-Free Dichotomy)

## Primary Source & Problem Statement

- **Open Problem (`Lyons 2009`; `Bok–Jedličková–Martin–Ochem–Paulusma–Smith`, `arXiv:2008.09415v6`, rev. Jan. 29, 2026, Open Problem `\ref{o-split}`, `arxiv5plus.tex` L928–930):**
  > *"Determine the complexity of `Star Colouring` for split graphs, or equivalently, $(2P_2, C_4, C_5)$-free graphs."*
- **Companion Dichotomy (`arXiv:2008.09415v6`, Theorem `\ref{t-star}`(i), L183–189, and Open Problem `\ref{o-2p2}`, L916–918):**
  > *"Let $H$ be a graph. For the class of $H$-free graphs it holds that: (i) `Star Colouring` is polynomial-time solvable if $H \subseteq_i P_4$ and $\mathsf{NP}$-complete if $H \not\subseteq_i P_4$ and $H \neq 2P_2$."*

A **star $k$-coloring** of a simple undirected graph $G = (V, E)$ is a proper vertex coloring $\phi : V \to \{1, \dots, k\}$ such that no path $P_4$ on four vertices is $2$-colored (equivalently, every pair of color classes induces a star forest, i.e., a disjoint union of stars $K_{1, r}$). The **star chromatic number** $\chi_s(G)$ is the minimum $k$ for which $G$ admits a star $k$-coloring. The decision problem **$\mathrm{Star Colouring}$** takes $(G, k)$ as input and asks whether $\chi_s(G) \le k$.

A graph $G = (V, E)$ is a **split graph** if $V$ partitions into a clique $K$ and an independent set $I$. By Földes and Hammer (1977), split graphs are precisely the $(2P_2, C_4, C_5)$-free graphs. For every split graph $G$, $\chi_s(G) \in \{\omega(G), \omega(G) + 1\}$: giving distinct colors $1, \dots, \omega(G)$ to a maximum clique $K$ and color $\omega(G) + 1$ to all vertices of $I$ always produces a star $(\omega(G) + 1)$-coloring.

## Main Results

**Theorem 1.** *$\mathrm{Star Colouring}$ is $\mathsf{NP}$-complete when restricted to split graphs (equivalently, $(2P_2, C_4, C_5)$-free graphs), even for the threshold $k = \omega(G)$.*

**Corollary 1 (Complete $H$-Free Dichotomy for $\mathrm{Star Colouring}$).** *Because every split graph is $2P_2$-free, $\mathrm{Star Colouring}$ is $\mathsf{NP}$-complete on $2P_2$-free graphs. Combining Theorem 1 with Theorem `\ref{t-star}`(i) of Bok–Jedličková–Martin–Ochem–Paulusma–Smith (`arXiv:2008.09415v6`), for every fixed graph $H$, $\mathrm{Star Colouring}$ on $H$-free graphs is polynomial-time solvable if $H \subseteq_i P_4$ and $\mathsf{NP}$-complete otherwise.*

*Scope note:* Theorem 1 and Corollary 1 resolve $\mathrm{Star Colouring}$ (where $k$ is part of the input) on split graphs and $2P_2$-free graphs. They do not address $\mathrm{Acyclic Colouring}$ on $2P_2$-free graphs (which is polynomial-time on split graphs) or fixed-$k$ $\textsc{Star $k$-Colouring}$ (already known to be in $\mathsf{P}$ on $2P_2$-free graphs by `arXiv:2008.09415` Theorem `\ref{t-star}`(ii)).

---

## Proof of Theorem 1

Membership of $\mathrm{Star Colouring}$ in $\mathsf{NP}$ is immediate: given $(G, k)$ and a candidate coloring $\phi : V(G) \to \{1, \dots, k\}$, properness and the absence of any $2$-colored $P_4$ (equivalently, checking for each of the $\binom{k}{2}$ pairs of colors that every connected component of the induced bipartite subgraph has at most one vertex of degree at least $2$) are verifiable in polynomial time.

### Step 1: Exact Tournament Characterization on Split Graphs

**Lemma 1 (Tournament Characterization).** *Let $G = (K \sqcup I, E)$ be a split graph with clique $K$ of size $N \ge 1$ and independent set $I$ such that $|N_G(w)| < N$ for every $w \in I$. Then $\omega(G) = N$, and $\chi_s(G) = N$ if and only if there exists a tournament $T$ on vertex set $K$ such that*
$$\forall\, w \in I,\quad \exists\, c \in K \setminus N_G(w) \quad\text{with}\quad N_G(w) \subseteq N_T^+(c),$$
*where $N_T^+(c) := \{b \in K \setminus \{c\} : c \to_T b\}$ denotes the out-neighborhood of $c$ in $T$.*

*Proof.* Because $I$ is an independent set, every clique of $G$ contains at most one vertex of $I$. If a clique contains $w \in I$, its other vertices lie in $N_G(w)$, giving size $\le 1 + |N_G(w)| \le N$. Since $K$ is a clique of size $N$, $\omega(G) = N$.

($\Rightarrow$) Suppose $\phi : V(G) \to K$ is a star $N$-coloring. Since $K$ is an $N$-clique, $\phi|_K$ is a bijection; by permuting color names, assume $\phi(c) = c$ for all $c \in K$. For each $w \in I$, set $f(w) := \phi(w) \in K \setminus N_G(w)$ (by properness). Define a directed graph $D$ on $K$ with arc $c \to_D b$ whenever there exists $w \in I$ with $f(w) = c$ and $b \in N_G(w)$. We claim $D$ contains no directed $2$-cycle $c_1 \leftrightarrow_D c_2$. Otherwise, there exist $w_1, w_2 \in I$ with $f(w_1) = c_1$, $c_2 \in N_G(w_1)$, $f(w_2) = c_2$, and $c_1 \in N_G(w_2)$. Because $f(w_1) = c_1 \neq c_2 = f(w_2)$, we have $w_1 \neq w_2$, so $w_1 - c_2 - c_1 - w_2$ is a $P_4$ in $G$ alternating colors $c_1, c_2, c_1, c_2$, contradicting that $\phi$ is a star coloring. Thus $D$ is an oriented graph (asymmetric digraph) and extends arbitrarily to a tournament $T$ on $K$. For every $w \in I$, $c := f(w) \in K \setminus N_G(w)$ satisfies $N_G(w) \subseteq N_D^+(c) \subseteq N_T^+(c)$.

($\Leftarrow$) Conversely, let $T$ be a tournament on $K$ and let $f : I \to K$ satisfy $f(w) \in K \setminus N_G(w)$ and $N_G(w) \subseteq N_T^+(f(w))$ for all $w \in I$. Define $\phi(c) := c$ for $c \in K$ and $\phi(w) := f(w)$ for $w \in I$. Since $I$ is independent and $f(w) \notin N_G(w)$, $\phi$ is a proper $N$-coloring. For any two distinct colors $c_1, c_2 \in K$, assume without loss of generality that $c_1 \to_T c_2$. Let $H := G[\phi^{-1}(c_1) \cup \phi^{-1}(c_2)]$. For every $w \in \phi^{-1}(c_2) \cap I$, we have $N_G(w) \subseteq N_T^+(c_2)$; since $c_1 \to_T c_2$, $c_1 \notin N_T^+(c_2)$ and hence $c_1 \notin N_G(w)$. Since $I$ is independent and $\phi$ is proper, every vertex $w \in \phi^{-1}(c_2) \cap I$ has degree $0$ in $H$. Every vertex $w \in \phi^{-1}(c_1) \cap I$ can only be adjacent to $c_2$ in $H$, and $c_1$ is adjacent only to $c_2$ in $H$. Therefore $H$ consists of a single star centered at $c_2$ (with leaves $\{c_1\} \cup \{w \in \phi^{-1}(c_1) \cap I : c_2 \in N_G(w)\}$) together with isolated vertices. Hence $H$ is a star forest, and $\phi$ is a star $N$-coloring of $G$. $\square$

---

### Step 2: Reduction from $\mathrm{3-SAT}$

We reduce from $\mathrm{3-SAT}$ (Karp 1972). Let $\Phi = C_1 \wedge \dots \wedge C_m$ be a CNF formula over Boolean variables $x_1, \dots, x_n$ ($n \ge 1, m \ge 1$). After standard polynomial-time simplification (deleting tautological clauses containing both $x_i$ and $\neg x_i$ and removing duplicate literals inside each clause; if no clauses remain, output a trivial YES split graph $K_1$), every clause $C_j$ is a set of $1, 2,$ or $3$ literals over pairwise distinct variables.

We construct a split graph $G_\Phi = (K \sqcup I, E)$ in three transparent layers.

#### Layer 1: Core Gadget Tournament $T_{\mathrm{gad}}$ on $K_0$

Set $M_0 := 5n + m + 7$. Let $K_0$ consist of six disjoint vertex groups:
- **Literals** $L := \{t_i, f_i : i \in [n]\}$ ($2n$ vertices; identify positive literal $x_i$ with $t_i$ and negative literal $\neg x_i$ with $f_i$);
- **Partners** $P := \{p(t_i), p(f_i) : i \in [n]\}$ ($2n$ vertices);
- **Variable guards** $H_{\mathrm{var}} := \{h_i : i \in [n]\}$ ($n$ vertices);
- **Clause guards** $G_{\mathrm{cls}} := \{g_j : j \in [m]\}$ ($m$ vertices);
- **Two block filters** $\{b_L, b_P\}$ ($2$ vertices);
- **A $5$-vertex anchor** $A := \{a_0, a_1, a_2, a_3, a_4\}$ ($5$ vertices).

Fix the linear order $t_1 < f_1 < \dots < t_n < f_n < p(t_1) < p(f_1) < \dots < p(t_n) < p(f_n) < h_1 < \dots < h_n < g_1 < \dots < g_m < b_L < b_P < a_0 < \dots < a_4$ on $K_0$. Define a tournament $T_{\mathrm{gad}}$ on $K_0$ as follows (where $X \to Y$ means $x \to y$ for all $x \in X, y \in Y$):
1. **Within each of $L, P, H_{\mathrm{var}}, G_{\mathrm{cls}}$:** $u \to v$ iff $u < v$.
2. **Between $L$ and $P$:** for $i \neq i'$, $\{t_i, f_i\} \to \{p(t_{i'}), p(f_{i'})\}$; for each $i \in [n]$, orient
   $$t_i \to p(t_i), \qquad f_i \to p(f_i), \qquad p(t_i) \to f_i, \qquad p(f_i) \to t_i.$$
   Define the set of $2n$ pairwise vertex-disjoint **free pairs** $E_{\mathrm{free}} := \{\{t_i, p(t_i)\}, \{f_i, p(f_i)\} : i \in [n]\}$.
3. **Between $H_{\mathrm{var}}$ and $L \cup P$:** $H_{\mathrm{var}} \to L$; for each $i \in [n]$, $\{p(t_i), p(f_i)\} \to h_i$ and $h_i \to P \setminus \{p(t_i), p(f_i)\}$.
4. **Between $G_{\mathrm{cls}}$ and $L \cup P \cup H_{\mathrm{var}}$:** for each $j \in [m]$, $\{\ell \in L : \ell \in C_j\} \to g_j$ and $g_j \to (L \setminus C_j)$; also $P \to G_{\mathrm{cls}}$ and $H_{\mathrm{var}} \to G_{\mathrm{cls}}$.
5. **Block filters $\{b_L, b_P\}$ vs. $L \cup P \cup H_{\mathrm{var}} \cup G_{\mathrm{cls}}$:**
   $$L \to b_L \to \bigl(P \cup H_{\mathrm{var}} \cup G_{\mathrm{cls}} \cup \{b_P\}\bigr), \qquad P \to b_P \to \bigl(L \cup H_{\mathrm{var}} \cup G_{\mathrm{cls}}\bigr).$$
6. **Inside anchor $A$:** regular $5$-tournament $C_5^+$, i.e., $a_r \to a_{(r+1)\bmod 5}$ and $a_r \to a_{(r+2)\bmod 5}$ for all $r \in \mathbb{Z}_5$.
7. **Between $A$ and $K_0 \setminus A$:**
   - For every $z \in L \cup P \cup H_{\mathrm{var}} \cup G_{\mathrm{cls}}$: $\{a_0, a_1\} \to z \to \{a_2, a_3, a_4\}$.
   - For $b_L$: $a_3 \to b_L \to \{a_0, a_1, a_2, a_4\}$.
   - For $b_P$: $a_4 \to b_P \to \{a_0, a_1, a_2, a_3\}$.

Every unordered pair of distinct vertices in $K_0$ receives exactly one orientation, so $T_{\mathrm{gad}}$ is a well-defined tournament on $K_0$.

#### Layer 2: Anti-Chain Signature Double $T_{\mathrm{base}}$ on $U = K_0 \sqcup Q$

Introduce a copy $Q := \{q_u : u \in K_0\}$ of size $M_0$, set $U := K_0 \sqcup Q$ ($|U| = 2M_0$), and define a tournament $T_{\mathrm{base}}$ on $U$ by:
- $T_{\mathrm{base}}[K_0] := T_{\mathrm{gad}}$;
- for every $u \in K_0$: $q_u \to u$, and $v \to q_u$ for every $v \in K_0 \setminus \{u\}$;
- for distinct $u, v \in K_0$: $q_u \to q_v$ iff $v \to_{T_{\mathrm{gad}}} u$.

Write $N_b^+(x)$ and $N_b^-(x)$ for the out- and in-neighborhoods of $x \in U$ in $T_{\mathrm{base}}$.

**Lemma 2 (Structural Properties of $T_{\mathrm{base}}$).** *The tournament $T_{\mathrm{base}}$ on $U = K_0 \sqcup Q$ satisfies:*
- **(P1) Transitive-triangle enclosure in $U \setminus L$:** *For every $z \in U$, there exist $v, u \in U \setminus L$ such that $v \to z$, $z \to u$, and $v \to u$ in $T_{\mathrm{base}}$.*
- **(P2) Partner-guard $2$-path:** *For every $i \in [n]$ and $\ell \in \{t_i, f_i\}$, $p(\ell) \to h_i \to \ell$ in $T_{\mathrm{base}}$.*
- **(P3) In-neighborhood antichain:** *For all distinct $x, y \in U$, $N_b^-(x) \not\subseteq N_b^-(y)$.*

*Proof.*
For **(P1)**, exhibit $(v, u) \in (U \setminus L)^2$ explicitly for every $z \in U$:
- $z = a_r \in A$: take $(a_{(r-1)\bmod 5}, a_{(r+1)\bmod 5})$ (steps $+1, +1, +2$ in $C_5^+$).
- $z = b_L$: take $(a_3, a_0)$ ($a_3 \to b_L \to a_0$ and $a_3 \to a_0$).
- $z = b_P$: take $(a_4, a_1)$ ($a_4 \to b_P \to a_1$ and $a_4 \to a_1$).
- $z \in L \cup P \cup H_{\mathrm{var}} \cup G_{\mathrm{cls}}$: take $(a_0, a_2)$ ($a_0 \to z \to a_2$ and $a_0 \to a_2$).
- $z = q_x \in Q$ with $x \in K_0 \setminus L$: every $x \in K_0 \setminus L$ has an in-neighbor $v \in A \subseteq K_0 \setminus (L \cup \{x\})$ (namely $a_{(r-1)\bmod 5}$ if $x = a_r$, $a_3$ if $x = b_L$, $a_4$ if $x = b_P$, and $a_0$ if $x \in P \cup H_{\mathrm{var}} \cup G_{\mathrm{cls}}$). Since $v \in K_0 \setminus \{x\}$, we have $v \to q_x$, $q_x \to x$, and $v \to x$, so $(v, x) \in (U \setminus L)^2$ works.
- $z = q_\ell \in Q$ with $\ell \in L$: take $(a_1, q_{a_0}) \in (U \setminus L)^2$. Since $a_1 \neq \ell$, $a_1 \to q_\ell$; since $a_0 \to_{T_{\mathrm{gad}}} \ell$, $q_\ell \to q_{a_0}$; and since $a_1 \neq a_0$, $a_1 \to q_{a_0}$.

Property **(P2)** holds immediately by Rule 3 of $T_{\mathrm{gad}}$.

For **(P3)**, let $x \neq y \in U$:
- *Case 1 ($x, y \in K_0$):* $q_x \in N_b^-(x)$ because $q_x \to x$, whereas $y \to q_x$ (as $y \neq x$), so $q_x \notin N_b^-(y)$.
- *Case 2 ($x = q_u, y = q_v \in Q$ with $u \neq v$):* $v \in K_0 \setminus \{u\} \implies v \to q_u$, so $v \in N_b^-(q_u)$, whereas $q_v \to v$, so $v \notin N_b^-(q_v)$.
- *Case 3 ($x = q_u \in Q$ and $y \in K_0$):* Every $y \in K_0$ has at least $2$ out-neighbors in $K_0$ (at least $3$ in $\{a_2, a_3, a_4\}$ if $y \in L \cup P \cup H_{\mathrm{var}} \cup G_{\mathrm{cls}}$; at least $4$ in $A$ if $y \in \{b_L, b_P\}$; and $2$ in $A$ if $y \in A$). Hence $|N_b^-(y) \cap K_0| \le M_0 - 3$, whereas $N_b^-(q_u) \cap K_0 = K_0 \setminus \{u\}$ has size $M_0 - 1 > M_0 - 3$, so $N_b^-(q_u) \not\subseteq N_b^-(y)$.
- *Case 4 ($x \in K_0$ and $y = q_v \in Q$):* If $x = v$, then $q_v \in N_b^-(v) \setminus N_b^-(q_v)$. If $x \neq v$ and $v \to_{T_{\mathrm{gad}}} x$, then $v \in N_b^-(x) \setminus N_b^-(q_v)$ (since $q_v \to v$). If $x \neq v$ and $x \to_{T_{\mathrm{gad}}} v$, then $q_v \to q_x$ by definition of $T_{\mathrm{base}}[Q]$, so $q_x \in N_b^-(x) \setminus N_b^-(q_v)$. $\square$

#### Layer 3: Antipodal Double $T_0$ on $K$ and Split Graph $G_\Phi$

Let $U' := \{x' : x \in U\}$ be a disjoint copy of $U$, and introduce one apex vertex $\star$. Set
$$K \;:=\; U \;\sqcup\; U' \;\sqcup\; \{\star\}, \qquad N \;:=\; |K| \;=\; 2|U| + 1 \;=\; 4M_0 + 1 \;=\; 20n + 4m + 29.$$
Define the **Antipodal Double** tournament $T_0$ on $K$ by:
- for every $x \in U$: $x \to_{T_0} \star$, $\star \to_{T_0} x'$, and $x' \to_{T_0} x$;
- for all distinct $x, y \in U$ with $x \to_{T_{\mathrm{base}}} y$:
  $$x \to_{T_0} y, \qquad x' \to_{T_0} y', \qquad y' \to_{T_0} x, \qquad y \to_{T_0} x'.$$

Directly from this definition, $T_0$ is a $2M_0$-regular tournament on $K$ whose out-neighborhoods are:
- $N_{T_0}^+(\star) = U'$;
- $N_{T_0}^+(x) = N_b^+(x) \sqcup (N_b^-(x))' \sqcup \{\star\}$ for every $x \in U$;
- $N_{T_0}^+(x') = \{x\} \sqcup N_b^-(x) \sqcup (N_b^+(x))'$ for every $x' \in U'$.

Notice that for every $x \in U$, the sets $N_{T_0}^+(x)$ and $N_{T_0}^+(x')$ are **disjoint** and satisfy
$$N_{T_0}^+(x) \;\sqcup\; N_{T_0}^+(x') \;=\; K \setminus \{x'\}. \tag{1}$$

Now define the split graph $G_\Phi = (K \sqcup I, E)$ with clique $K$ (size $N$) and independent set $I$ containing $|I| = N + n + m$ vertices specified by their neighborhoods $B_w := N_{G_\Phi}(w) \subseteq K$:
1. **Locking vertices** $w_a$ ($a \in K$):
   $$B_a \;:=\; \begin{cases} N_{T_0}^+(\ell) \setminus \{p(\ell)\} & \text{if } a = \ell \in L, \\ N_{T_0}^+(a) & \text{if } a \in K \setminus L. \end{cases}$$
2. **Variable consistency vertices** $w_{\mathrm{var}, i}$ ($i \in [n]$):
   $$B_{\mathrm{var}, i} \;:=\; \{\star,\; b_P,\; h_i,\; t_i,\; f_i\}.$$
3. **Clause vertices** $w_{\mathrm{cls}, j}$ ($j \in [m]$):
   $$B_{\mathrm{cls}, j} \;:=\; \{\star,\; b_L,\; g_j\} \;\cup\; \{p(\ell) : \ell \in C_j\}.$$

Since $M_0 = 5n + m + 7 \ge 13$, every $w \in I$ satisfies $|N_{G_\Phi}(w)| \le \max(2M_0, 6) = 2M_0 < 4M_0 + 1 = N$. Hence by Lemma 1, $\omega(G_\Phi) = N$, and $|V(G_\Phi)| = 2N + n + m = 41n + 9m + 58$, so $G_\Phi$ is constructed in $O((n+m)^2)$ time.

---

### Step 3: Exact Antipodal Rigidity

**Lemma 3 (Antipodal Rigidity).** *Let $T$ be any tournament on $K$ that satisfies Lemma 1 for the $N$ locking vertices $\{w_a : a \in K\}$, i.e., there exists $\pi : K \to K$ such that $B_a \subseteq N_T^+(\pi(a))$ for all $a \in K$. Then $\pi(a) = a$ for every $a \in K$, and $T$ agrees with $T_0$ on every unordered pair $\{a, b\} \in \binom{K}{2} \setminus E_{\mathrm{free}}$.*

*Proof.* Note first that $\pi(a) \notin B_a$ for all $a \in K$ (since $T$ has no self-loops).

**Claim 3.1 (Antipodal dichotomy).** *For every $x \in U \setminus L$, $\pi(x) = x'$ or $\pi(x') = x'$. For every $\ell \in L$, $\{\pi(\ell), \pi(\ell')\} \cap \{\ell', p(\ell)\} \neq \emptyset$.*

*Proof of Claim 3.1.* For $x \in U \setminus L$, $B_x = N_{T_0}^+(x)$ and $B_{x'} = N_{T_0}^+(x')$, so $B_x \sqcup B_{x'} = K \setminus \{x'\}$ by (1). If $\pi(x) \neq x'$ and $\pi(x') \neq x'$, then $\pi(x) \in K \setminus (B_x \cup \{x'\}) = B_{x'}$ and $\pi(x') \in K \setminus (B_{x'} \cup \{x'\}) = B_x$. Consequently, $\pi(x) \to_T \pi(x')$ (as $\pi(x') \in B_x \subseteq N_T^+(\pi(x))$) and $\pi(x') \to_T \pi(x)$ (as $\pi(x) \in B_{x'} \subseteq N_T^+(\pi(x'))$), contradicting that $T$ is a tournament. For $\ell \in L$, $B_\ell = N_{T_0}^+(\ell) \setminus \{p(\ell)\}$ and $B_{\ell'} = N_{T_0}^+(\ell')$ are disjoint with $B_\ell \sqcup B_{\ell'} = K \setminus \{\ell', p(\ell)\}$; if $\{\pi(\ell), \pi(\ell')\} \cap \{\ell', p(\ell)\} = \emptyset$, then again $\pi(\ell) \in B_{\ell'}$ and $\pi(\ell') \in B_\ell$, giving the same contradiction. $\square$

**Claim 3.2 ($\pi(\star) = \star$).**

*Proof of Claim 3.2.* Since $B_\star = U'$, we have $z := \pi(\star) \in K \setminus U' = U \cup \{\star\}$. Suppose for contradiction that $z \in U$. By Lemma 2(P1), choose $v, u \in U \setminus L$ such that $v \to_{T_{\mathrm{base}}} z \to_{T_{\mathrm{base}}} u$ and $v \to_{T_{\mathrm{base}}} u$.
- Since $z \to_{T_{\mathrm{base}}} u$, we have $z \in N_b^-(u) \subseteq B_{u'}$. Because $z = \pi(\star)$ beats every vertex of $U'$, we have $z \to_T u'$, so $u'$ cannot beat $z \in B_{u'}$; hence $\pi(u') \neq u'$. As $u \in U \setminus L$, Claim 3.1 forces $\pi(u) = u'$.
- Since $v \to_{T_{\mathrm{base}}} z$ and $v \in U \setminus L$, we have $z \in N_b^+(v) \subseteq B_v$. Because $z = \pi(\star)$ beats $v' \in U'$, $v'$ cannot beat $z \in B_v$; hence $\pi(v) \neq v'$. As $v \in U \setminus L$, Claim 3.1 forces $\pi(v') = v'$.
- Finally, since $v \to_{T_{\mathrm{base}}} u$, we have both $v' \in (N_b^-(u))' \subseteq B_u$ and $u' \in (N_b^+(v))' \subseteq B_{v'}$. Thus $\pi(u) = u'$ gives $u' \to_T v'$, while $\pi(v') = v'$ gives $v' \to_T u'$, a contradiction. Therefore $\pi(\star) = \star$. $\square$

**Claim 3.3 ($\pi(x') = x'$ for all $x \in U$, and $\pi(x) \in U$ for all $x \in U$).**

*Proof of Claim 3.3.* By Claim 3.2, $\star \to_T y'$ for all $y' \in U'$. For every $x \in U$, we have $\star \in B_x$ (even when $x \in L$, since $p(x) \neq \star$). Hence no vertex of $U' \cup \{\star\}$ can beat $\star \in B_x$, so $\pi(x) \in U$ (in particular, $\pi(x) \neq x'$). For every $x \in U \setminus L$, Claim 3.1 immediately forces $\pi(x') = x'$.

Now let $i \in [n]$ and $\ell \in \{t_i, f_i\} \subseteq L$. Both $h_i$ and $p(\ell)$ lie in $U \setminus L$, so we already have $\pi(h_i') = h_i'$ and $\pi(p(\ell)') = p(\ell)'$.
- By Lemma 2(P2), $p(\ell) \to_{T_{\mathrm{base}}} h_i \to_{T_{\mathrm{base}}} \ell$. Thus $p(\ell) \in N_b^-(h_i) \subseteq B_{h_i'}$, so $\pi(h_i') = h_i'$ gives $h_i' \to_T p(\ell)$. Meanwhile $h_i \to_{T_{\mathrm{base}}} \ell$ gives $h_i' \in (N_b^-(\ell))' \subseteq B_\ell$. Hence $p(\ell)$ cannot beat $h_i' \in B_\ell$, so $\pi(\ell) \neq p(\ell)$.
- Since $p(\ell) \in B_{p(\ell)'}$, $\pi(p(\ell)') = p(\ell)'$ gives $p(\ell)' \to_T p(\ell)$. Meanwhile $\ell \to_{T_{\mathrm{base}}} p(\ell)$ gives $p(\ell)' \in (N_b^+(\ell))' \subseteq B_{\ell'}$. Hence $p(\ell)$ cannot beat $p(\ell)' \in B_{\ell'}$, so $\pi(\ell') \neq p(\ell)$.

Combining $\pi(\ell) \notin \{\ell', p(\ell)\}$ and $\pi(\ell') \neq p(\ell)$ with Claim 3.1 forces $\pi(\ell') = \ell'$. $\square$

**Claim 3.4 ($\pi(x) = x$ for all $x \in U$).**

*Proof of Claim 3.4.* Fix $x \in U$, and set $y := \pi(x) \in U$ (Claim 3.3). For every $w \in \{y\} \cup N_b^+(y)$, we have $y \in \{w\} \cup N_b^-(w) \subseteq B_{w'}$; since $\pi(w') = w'$ (Claim 3.3), it follows that $w' \to_T y$. Therefore
$$N_T^+(y) \cap U' \;\subseteq\; U' \setminus \bigl(\{y'\} \cup (N_b^+(y))'\bigr) \;=\; (N_b^-(y))'.$$
On the other hand, because the omitted element $p(\ell)$ (when $x = \ell \in L$) lies in $U$ rather than $U'$, we have $B_x \cap U' = (N_b^-(x))'$ for all $x \in U$. Since $y = \pi(x)$ beats all of $B_x$, we obtain
$$(N_b^-(x))' \;=\; B_x \cap U' \;\subseteq\; N_T^+(y) \cap U' \;\subseteq\; (N_b^-(y))',$$
hence $N_b^-(x) \subseteq N_b^-(y)$. By Lemma 2(P3), $y = x$. $\square$

By Claims 3.2–3.4, $\pi(a) = a$ for every $a \in K$. For any unordered pair $\{a, b\} \in \binom{K}{2} \setminus E_{\mathrm{free}}$, orient $\{a, b\}$ as $a \to_{T_0} b$; then $b \in B_a \subseteq N_T^+(\pi(a)) = N_T^+(a)$, so $a \to_T b$. Thus $T$ agrees with $T_0$ on every non-free pair. $\square$

---

### Step 4: Completeness and Soundness

**Lemma 4 (Equivalence with $\mathrm{3-SAT}$).** *$\Phi$ is satisfiable if and only if $\chi_s(G_\Phi) = N$.*

*Proof.*
($\Rightarrow$ **Completeness**) Suppose $\alpha : \{1, \dots, n\} \to \{\mathrm{True}, \mathrm{False}\}$ satisfies $\Phi$. Construct a tournament $T_\alpha$ on $K$ by modifying $T_0$ only on $E_{\mathrm{free}}$: for each $i \in [n]$, keep $t_i \to p(t_i)$ and reverse to $p(f_i) \to f_i$ if $\alpha(i) = \mathrm{True}$; reverse to $p(t_i) \to t_i$ and keep $f_i \to p(f_i)$ if $\alpha(i) = \mathrm{False}$. We verify the tournament condition of Lemma 1 for every $w \in I$:
- *Locking vertices $w_a$ ($a \in K$):* For every $a \in K$, $B_a$ contains only vertices $b$ with $a \to_{T_0} b$ and $\{a, b\} \notin E_{\mathrm{free}}$ (for $a = \ell \in L$, $p(\ell)$ was removed; for $a = p(\ell) \in P$, $\ell \to_{T_0} p(\ell)$ so $\ell \notin N_{T_0}^+(p(\ell)) = B_{p(\ell)}$). Since $T_\alpha$ preserves all non-free arcs of $T_0$, $a$ beats all of $B_a$ in $T_\alpha$.
- *Variable consistency vertices $w_{\mathrm{var}, i}$ ($i \in [n]$):* If $\alpha(i) = \mathrm{True}$, pick $c := p(f_i) \notin B_{\mathrm{var}, i}$; in $T_\alpha$, $p(f_i)$ beats $\star$, $b_P$, $h_i$, $t_i$ (all non-free arcs of $T_0$) and $f_i$ (by construction of $T_\alpha$). If $\alpha(i) = \mathrm{False}$, symmetrically $c := p(t_i) \notin B_{\mathrm{var}, i}$ beats all of $B_{\mathrm{var}, i} = \{\star, b_P, h_i, t_i, f_i\}$.
- *Clause vertices $w_{\mathrm{cls}, j}$ ($j \in [m]$):* Since $\alpha$ satisfies $C_j$, pick a true literal $\ell^* \in C_j$ (say of variable $i^*$). Then $c := \ell^* \notin B_{\mathrm{cls}, j}$ beats $\star$, $b_L$, $g_j$ (since $\ell^* \in C_j$), $p(\ell^*)$ (since $\ell^*$ is true under $\alpha$), and $p(\ell')$ for every other literal $\ell' \in C_j \setminus \{\ell^*\}$ (because distinct literals in $C_j$ belong to distinct variables $i' \neq i^*$, and $\{t_{i^*}, f_{i^*}\} \to_{T_0} \{p(t_{i'}), p(f_{i'})\}$ is non-free). Thus $\ell^*$ beats all of $B_{\mathrm{cls}, j}$.

By Lemma 1, $\chi_s(G_\Phi) = N$.

($\Leftarrow$ **Soundness**) Suppose $\chi_s(G_\Phi) = N$. By Lemma 1, there exists a tournament $T$ on $K$ covering $B_w$ for all $w \in I$. By Lemma 3, $T$ agrees with $T_0$ on every unordered pair outside $E_{\mathrm{free}}$.

First consider $B_{\mathrm{var}, i} = \{\star, b_P, h_i, t_i, f_i\}$ ($i \in [n]$), covered by some $c_i \in K \setminus B_{\mathrm{var}, i}$:
- Since $\star \in B_{\mathrm{var}, i}$ and $\star \to_T U'$ (non-free), $c_i \notin U' \cup \{\star\}$, so $c_i \in U = K_0 \sqcup Q$.
- Every $q_u \in Q$ has only one non-free out-neighbor $u$ in $K_0$ (and no free edges), while $|B_{\mathrm{var}, i} \cap K_0| = 4 \ge 2$; hence $c_i \notin Q$, so $c_i \in K_0$.
- Since $b_P \in B_{\mathrm{var}, i}$ and $b_P$ has no free edges, the only vertices of $K_0$ beating $b_P$ in $T$ are $P \cup \{b_L, a_4\}$; and since $t_i \in B_{\mathrm{var}, i}$ with $t_i \to_T b_L$ (non-free, Rule 5), $c_i \neq b_L$, so $c_i \in P \cup \{a_4\}$.
- Since $h_i \in B_{\mathrm{var}, i}$ has no free edges and $h_i \to_T \{a_4\} \cup (P \setminus \{p(t_i), p(f_i)\})$, we must have $c_i \in \{p(t_i), p(f_i)\}$.
- Because $t_i, f_i \in B_{\mathrm{var}, i}$, $c_i = p(t_i)$ forces $p(t_i) \to_T t_i$, while $c_i = p(f_i)$ forces $p(f_i) \to_T f_i$. Hence **not both $t_i \to_T p(t_i)$ and $f_i \to_T p(f_i)$ hold**.

Next consider $B_{\mathrm{cls}, j} = \{\star, b_L, g_j\} \cup \{p(\ell) : \ell \in C_j\}$ ($j \in [m]$), covered by some $d_j \in K \setminus B_{\mathrm{cls}, j}$:
- As above, $\star \in B_{\mathrm{cls}, j}$ rules out $U' \cup \{\star\}$, and $|B_{\mathrm{cls}, j} \cap K_0| = 2 + |C_j| \ge 3 \ge 2$ rules out $Q$, so $d_j \in K_0$.
- Since $b_L \in B_{\mathrm{cls}, j}$ has no free edges, the only vertices of $K_0$ beating $b_L$ in $T$ are $L \cup \{a_3\}$.
- Since $g_j \in B_{\mathrm{cls}, j}$ has no free edges and $g_j \to_T \{a_3\} \cup (L \setminus C_j)$, we must have $d_j = \ell^* \in C_j$.
- Since $p(\ell^*) \in B_{\mathrm{cls}, j}$, this forces $\ell^* \to_T p(\ell^*)$.

Define a truth assignment $\alpha : \{1, \dots, n\} \to \{\mathrm{True}, \mathrm{False}\}$ by setting $\alpha(i) := \mathrm{True}$ if $t_i \to_T p(t_i)$ and $\alpha(i) := \mathrm{False}$ otherwise. For every clause $C_j$, let $\ell^* := d_j \in C_j$ satisfy $\ell^* \to_T p(\ell^*)$:
- If $\ell^* = t_i$, then $t_i \to_T p(t_i)$, so $\alpha(i) = \mathrm{True}$ satisfies $C_j$.
- If $\ell^* = f_i$, then $f_i \to_T p(f_i)$; by variable consistency above, $t_i \not\to_T p(t_i)$, so $\alpha(i) = \mathrm{False}$ satisfies $\neg x_i \in C_j$.

Hence $\alpha$ satisfies $\Phi$. $\square$

Combining Lemmas 1–4 establishes Theorem 1, and Corollary 1 follows immediately since every split graph is $2P_2$-free. $\square$
