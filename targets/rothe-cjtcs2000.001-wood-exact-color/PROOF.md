# $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Completeness of `WOOD-EXACT-COLOR` (Rothe 2000 Open Question)

**Source:** Jörg Rothe, *"Heuristics versus Completeness for Graph Coloring"*, *Chicago Journal of Theoretical Computer Science* **2000**, Art. 1, pp. 1–16 (18 PDF pp. incl. `i–ii` front matter; `doi:10.4086/cjtcs.2000.001`, published Feb. 29, 2000), §3, numbered p. 14 (PDF p. 16; `cj00-01.tex` L1203–1220).

> *What is the complexity of the related problem of recognizing those graphs $G$ for which a fixed heuristic can **find** the chromatic number $\chi(G)$ (instead of merely deciding whether $\chi(G) \leq k$ as with $\mathrm{K\text{-}Colorability}$)?*

We resolve this question completely for **Wood's two-stage graph coloring heuristic `WOOD`** (existential nondeterministic tie-breaking, §3, `cj00-01.tex` L1091–1150): **`WOOD-EXACT-COLOR` is $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-complete ($\Theta_2^p$-complete)** under polynomial-time many-one reductions $\le_m^p$.

---

## 1. Exact Definition of `WOOD` and Main Theorem

For a finite simple undirected graph $G = (V, E)$ with $n = |V|$, the **similarity** of two distinct vertices $x, y \in V$ is
$$\mathrm{sim}_G(x, y) = \begin{cases} 0 & \text{if } \{x, y\} \in E, \\ |N_G(x) \cap N_G(y)| & \text{if } \{x, y\} \notin E. \end{cases}$$
Wood's algorithm `WOOD` runs in two stages (let $c$ track the number of distinct colors assigned so far, initially $c = 0$):
- **Stage 1:** Order all $\binom{n}{2}$ unordered pairs $\{x, y\} \subseteq V$ ($x \ne y$) in non-increasing order of $\mathrm{sim}_G(x, y)$ (ties broken nondeterministically). Process each pair $\{x, y\}$ in turn:
  1. If $\mathrm{sim}_G(x, y) = 0$, **halt** Stage 1.
  2. If both $x$ and $y$ are colored, continue to the next pair.
  3. If one vertex (say $x$) is colored and the other ($y$) is uncolored: (3a) if $\deg_G(y) < c$, continue; (3b) if some neighbor of $y$ has color $c(x)$, continue; (3c) otherwise set $c(y) = c(x)$.
  4. If both $x$ and $y$ are uncolored: (4a) if both $\deg_G(x) < c$ and $\deg_G(y) < c$, continue; (4b) otherwise assign both $x$ and $y$ the smallest positive integer $j \ge 1$ not assigned to any neighbor of $x$ or $y$ (and update $c \leftarrow \max(c, j)$).
- **Stage 2:** Complete the coloring of all remaining uncolored vertices using `DD-SEQ`: order the uncolored vertices in non-increasing order of their degree in $G$ (breaking ties nondeterministically) and color each with the smallest positive integer not already assigned to any of its colored neighbors.

*(Note: whether Stage 2 orders uncolored vertices by $\deg_G(v)$ or by degree in the uncolored induced subgraph does not affect our proof, because every vertex left uncolored after Stage 1 in our witness run has degree $2$ in $G$ and $0$ in the uncolored induced subgraph, and its only two neighbors already share a single color in $\{1, \dots, c\}$!)*

Let $\mathrm{wood}(G)$ denote the minimum number of colors used by any valid execution of `WOOD` on $G$ (with $\mathrm{wood}(\emptyset) = \chi(\emptyset) = 0$), and define:
$$\mathrm{WOOD\text{-}EXACT\text{-}COLOR} = \{ G : \mathrm{wood}(G) = \chi(G) \}.$$

**Theorem.** *$\mathrm{WOOD\text{-}EXACT\text{-}COLOR}$ is $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-complete.*

---

## 2. Proof

### 2.1. Upper Bound ($\in \mathrm{P}^{\mathrm{NP}}_{\parallel}$)

Given $G = (V, E)$ with $n = |V|$, accept if $n = 0$. Otherwise, issue $2n$ non-adaptive parallel `NP` queries for $k = 1, \dots, n$:
- $Q_k$: "Is $\chi(G) \le k$?" (witness: a proper $k$-coloring $V \to \{1, \dots, k\}$).
- $R_k$: "Is $\mathrm{wood}(G) \le k$?" (witness: a permutation $\sigma$ of all $\binom{n}{2}$ unordered pairs of vertices and a permutation $\tau$ of $V$; check in $O(n^3)$ time that $\sigma$ is non-increasing in $\mathrm{sim}_G$, simulate Stage 1 along $\sigma$, check that $\tau$ restricted to the uncolored vertices is non-increasing in degree, simulate Stage 2, and accept iff $\le k$ colors are used).

Compute $\chi(G) = \min\{k : Q_k = \text{YES}\}$ and $\mathrm{wood}(G) = \min\{k : R_k = \text{YES}\}$ in polynomial time, and accept iff $\mathrm{wood}(G) = \chi(G)$.

### 2.2. Lower Bound ($\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Hardness)

Reuse **Lemma 3** (Wagner's monotone 3-CNF tuple $(\varphi_1, \dots, \varphi_{2d})$, $d \ge 1$, with $t = |\{i : \varphi_i \in \mathrm{SAT}\}|$ odd $\iff x \in L$) and **Lemma 4** (chromatic-gap 3-SAT graphs $G_1, \dots, G_{2d}$ with $\chi(G_i) = 3$ if $\varphi_i \in \mathrm{SAT}$, $4$ otherwise) from `rothe-cjtcs2000.001-sl-seq-exact-color/PROOF.md`.

Set the two joined core graphs:
$$A_0 = \bigoplus_{j=1}^d G_{2j}, \qquad A_1 = A_0 \oplus K_2, \qquad B_0 = \bigoplus_{j=1}^d G_{2j-1},$$
where $K_2 = (\{p_0, q_0\}, \{\{p_0, q_0\}\})$ is disjoint from $A_0, B_0$. By monotonicity and join additivity:
- $\chi(B_0) \ge 3d \ge 3$, $\chi(A_0) \ge 3d \ge 3$, and $\chi(A_1) = \chi(A_0) + 2$;
- if $t = 2s$ (**even**), then $\chi(A_0) = \chi(B_0)$;
- if $t = 2s + 1$ (**odd**), then $\chi(A_0) = \chi(B_0) + 1$.

Set the integer parameters (all linear in the input size, so total vertex count is $O(N^2)$):
$$s_A = s_B = |V(A_1)| + |V(B_0)| + 20, \qquad s_3 = s_B + 100, \qquad s_2 = s_3 + 100, \qquad s_1 = s_2 + 100.$$
Notice $s_A = s_B > \max(\chi(A_1), \chi(B_0) + 3)$ and $s_A > |V(A_1)|$, $s_B > |V(B_0)| + 6$.

#### Construction of $A_0^{\mathrm{good}}$ (Rothe's twin construction on $A_1$)

Form $A_0^{\mathrm{good}}$ from $A_1$ by adding, for each $v \in V(A_1)$, one twin vertex $v'$ and $s_A$ fresh degree-$2$ vertices $x_{v, 1}, \dots, x_{v, s_A}$ adjacent only to $v$ and $v'$.

- **Chromatic number:** $\chi(A_0^{\mathrm{good}}) \ge \chi(A_1) = \chi(A_0) + 2$ since $A_1$ is a subgraph. Conversely, any optimal coloring $\psi$ of $A_1$ extends by setting $\psi(v') = \psi(v)$ and assigning each $x_{v, k}$ a color in $\{1, 2\} \setminus \{\psi(v)\}$. Hence **$\chi(A_0^{\mathrm{good}}) = \chi(A_0) + 2$**.

#### Construction of $B_0^{\mathrm{bad}}$

Let $C_6 = K_{3, 3} - M$ be disjoint from $B_0$, with vertices $\{a_1, a_2, a_3, b_1, b_2, b_3\}$ and edges $\{\{a_i, b_j\} : 1 \le i, j \le 3,\ i \ne j\}$. Form $B_0^{\mathrm{bad}}$ from $B_0 \sqcup C_6$ by:
1. Adding all edges between $V(B_0)$ and $V(C_6)$ (i.e., $B_0 \oplus C_6$).
2. For each $i \in \{1, 2, 3\}$, adding $s_i$ fresh degree-$2$ vertices $z_{i, 1}, \dots, z_{i, s_i}$ adjacent only to $a_i$ and $b_i$.
3. For each $v \in V(B_0)$, adding one twin vertex $v'$ and $s_B$ fresh degree-$2$ vertices $x_{v, 1}, \dots, x_{v, s_B}$ adjacent only to $v$ and $v'$.

- **Chromatic number:** $\chi(B_0^{\mathrm{bad}}) \ge \chi(B_0 \oplus C_6) = \chi(B_0) + 2$. Conversely, color $a_1, a_2, a_3 \mapsto 1$, $b_1, b_2, b_3 \mapsto 2$, all $z_{i, k} \mapsto 3$, $B_0$ with an optimal coloring $\psi$ in $\{3, \dots, \chi(B_0) + 2\}$ (legal since $\chi(B_0) \ge 3$), each $v' \mapsto \psi(v)$, and each $x_{v, k}$ with color $1$ (since $\psi(v) \ge 3$). Hence **$\chi(B_0^{\mathrm{bad}}) = \chi(B_0) + 2$**.

#### Final Graph $G = A_0^{\mathrm{good}} \sqcup B_0^{\mathrm{bad}}$

Output the disjoint union $G = A_0^{\mathrm{good}} \sqcup B_0^{\mathrm{bad}}$. Immediately:
$$\chi(G) = \max\bigl(\chi(A_0^{\mathrm{good}}),\ \chi(B_0^{\mathrm{bad}})\bigr) = \max\bigl(\chi(A_0) + 2,\ \chi(B_0) + 2\bigr).$$

#### Complete Similarity Classification in $G$

Since no edge joins $A_0^{\mathrm{good}}$ and $B_0^{\mathrm{bad}}$, every cross-component pair has similarity $0$. Checking every unordered non-adjacent pair inside each component:
1. $\{a_1, b_1\}$: $N(a_1) \cap N(b_1) = V(B_0) \cup \{z_{1, 1}, \dots, z_{1, s_1}\}$, so $\mathrm{sim}_G(a_1, b_1) = s_1 + |V(B_0)|$.
2. $\{a_2, b_2\}$: $\mathrm{sim}_G(a_2, b_2) = s_2 + |V(B_0)|$.
3. $\{a_3, b_3\}$: $\mathrm{sim}_G(a_3, b_3) = s_3 + |V(B_0)|$.
4. $\{v, v'\}$ for $v \in V(A_1)$: $N(v) \cap N(v') = \{x_{v, 1}, \dots, x_{v, s_A}\}$, so $\mathrm{sim}_G(v, v') = s_A$.
5. $\{v, v'\}$ for $v \in V(B_0)$: $N(v) \cap N(v') = \{x_{v, 1}, \dots, x_{v, s_B}\}$, so $\mathrm{sim}_G(v, v') = s_B = s_A$.
6. **Every other non-adjacent pair in $G$** has similarity strictly less than $s_A$:
   - $\{u, w\} \subseteq V(A_1)$: $\mathrm{sim} \le |V(A_1)| < s_A$ (no $x_{v, k}$ connects two distinct vertices of $A_1$).
   - $\{u, w\} \subseteq V(B_0)$: $\mathrm{sim} \le |V(B_0)| + 6 < s_A$ (common neighbors lie in $V(B_0) \cup V(C_6)$).
   - $\{a_i, a_j\}$ ($i \ne j$): $N(a_i) \cap N(a_j) = V(B_0) \cup \{b_l : l \notin \{i, j\}\}$, so $\mathrm{sim} = |V(B_0)| + 1 < s_A$.
   - Any pair involving $v'$ ($v \in V(A_1) \cup V(B_0)$) other than $\{v, v'\}$: since $N(v') = \{x_{v, k}\}$ and $N(x_{v, k}) = \{v, v'\}$, the similarity is $0$.
   - Any pair $\{x_{v, k}, x_{v, k'}\}$ or $\{z_{i, k}, z_{i, k'}\}$: $\mathrm{sim} = 2 < s_A$.
   - Any pair $\{z_{i, k}, u\}$ ($u \in V(B_0)$): $N(z_{i, k}) = \{a_i, b_i\}$, so $\mathrm{sim} = 2 < s_A$.
   - Any pair $\{z_{i, k}, a_j\}$ or $\{z_{i, k}, b_j\}$ ($j \ne i$): $\mathrm{sim} = 1 < s_A$.
   - Any pair $\{x_{v, k}, w\}$ ($w \notin \{v, v'\}$): $\mathrm{sim} \le 1 < s_A$.
   - Any remaining pair ($\{a_i, b_j\}$ for $i \ne j$, $\{a_i, u\}$ for $u \in V(B_0)$, $\{z_{i, k}, a_i\}$, $\{z_{i, k}, b_i\}$, $\{x_{v, k}, v\}$, $\{x_{v, k}, v'\}$) is an **edge** ($\mathrm{sim} = 0$).

Note the strict chain:
$$s_1 + |V(B_0)| > s_2 + |V(B_0)| > s_3 + |V(B_0)| > s_A = s_B > \text{all other similarities}.$$

#### Lower Bound: $\mathrm{wood}(G) \ge \max(\chi(A_0) + 2,\ \chi(B_0) + 3)$

Consider **any** valid execution of `WOOD` on $G$. By the strict similarity chain above, the first three pairs processed by Stage 1 are necessarily $\{a_1, b_1\}$, $\{a_2, b_2\}$, and $\{a_3, b_3\}$, in that exact order:
1. $\{a_1, b_1\}$: both uncolored, $c = 0 \le \deg(a_1), \deg(b_1)$, no colored neighbors $\implies$ rule (4b) sets $c(a_1) = c(b_1) = 1$, $c \leftarrow 1$.
2. $\{a_2, b_2\}$: both uncolored, $\deg(a_2), \deg(b_2) \ge s_2 \ge 1 = c$, both adjacent to $b_1, a_1$ (color $1$) $\implies$ rule (4b) sets $c(a_2) = c(b_2) = 2$, $c \leftarrow 2$.
3. $\{a_3, b_3\}$: both uncolored, $\deg(a_3), \deg(b_3) \ge s_3 \ge 2 = c$, both adjacent to $\{b_1, a_1\}$ (color $1$) and $\{b_2, a_2\}$ (color $2$) $\implies$ rule (4b) sets $c(a_3) = c(b_3) = 3$, $c \leftarrow 3$.

Since every vertex of $B_0$ is adjacent to all of $V(C_6)$, colors $\{1, 2, 3\}$ are forbidden on all of $V(B_0)$ throughout the rest of Stage 1 and Stage 2. Thus `WOOD` uses at least $\chi(B_0)$ colors outside $\{1, 2, 3\}$ on $V(B_0)$, giving $\ge \chi(B_0) + 3$ colors total! Combined with the trivial bound $\mathrm{wood}(G) \ge \chi(G) \ge \chi(A_0) + 2$, we obtain
$$\mathrm{wood}(G) \ge \max\bigl(\chi(A_0) + 2,\ \chi(B_0) + 3\bigr).$$

#### Upper Bound: $\mathrm{wood}(G) \le \max(\chi(A_0) + 2,\ \chi(B_0) + 3)$

Pick $\psi_A : V(A_1) \to \{1, \dots, \chi(A_1)\}$ and $\psi_B : V(B_0) \to \{4, \dots, \chi(B_0) + 3\}$ to be **Grundy-canonical** optimal proper colorings: repeatedly recolor any vertex $v$ whose color $j$ exceeds the smallest positive integer $j'$ not occurring on any neighbor of $v$ (within $\{1, \dots\}$ for $A_1$, and within $\{4, \dots\}$ for $B_0$) to $j'$. Each step keeps the coloring proper, strictly decreases $\sum_v \psi(v)$, and never introduces a color above the original maximum; hence the process terminates in at most $n^2$ steps at an optimal proper coloring in which every vertex of color $j$ has a neighbor of every smaller allowed color ($1, \dots, j - 1$ for $A_1$; $4, \dots, j - 1$ for $B_0$, plus $\{1, 2, 3\}$ from $V(C_6)$).

Order all pairs of similarity $s_A = s_B$ as $\{v, v'\}$ for $v \in V(A_1)$ by increasing $\psi_A(v)$, followed by $\{v, v'\}$ for $v \in V(B_0)$ by increasing $\psi_B(v)$. Trace Stage 1:
1. Pairs $\{a_1, b_1\}, \{a_2, b_2\}, \{a_3, b_3\}$ assign $a_i, b_i \mapsto i$ ($i = 1, 2, 3$), setting $c = 3$.
2. When $\{v, v'\}$ is processed, both are uncolored, $\deg(v') = s_A > \max(\chi(A_1), \chi(B_0) + 3) \ge c$ (and $\deg(v) \ge s_A$), $v'$ has no colored neighbors, and $v$ sees all colors in $\{1, \dots, \psi(v) - 1\}$ (and none $\ge \psi(v)$). Thus rule (4b) assigns **exact** color $\psi(v)$ to both $v$ and $v'$!
3. Once all $\{v, v'\}$ are processed, the **only** uncolored vertices left in $G$ are the degree-$2$ vertices $x_{v, k}$ and $z_{i, k}$, and we have $c = \max(\chi(A_0) + 2,\ \chi(B_0) + 3) \ge 6 > 2$. Therefore every remaining pair with $\mathrm{sim} > 0$ has at least one uncolored vertex of degree $2 < c$ (and if both are uncolored, both have degree $2 < c$), so rules (3a) and (4a) skip **every** remaining pair until Stage 1 halts at $\mathrm{sim} = 0$!

Trace Stage 2 (`DD-SEQ`): every uncolored vertex is either $x_{v, k}$ (whose only two neighbors $v, v'$ share color $\psi(v)$) or $z_{i, k}$ (whose only two neighbors $a_i, b_i$ share color $i$). Hence Stage 2 assigns every uncolored vertex color $1$ or $2$ (both $\le 3 < c$), introducing zero new colors!

Therefore **$\mathrm{wood}(G) = \max(\chi(A_0) + 2,\ \chi(B_0) + 3)$**!

#### Parity Equivalence

- **If $x \in L$ ($t$ odd):** $\chi(A_0) = \chi(B_0) + 1$, so $\chi(G) = \chi(B_0) + 3 = \mathrm{wood}(G)$, hence $G \in \mathrm{WOOD\text{-}EXACT\text{-}COLOR}$.
- **If $x \notin L$ ($t$ even):** $\chi(A_0) = \chi(B_0)$, so $\chi(G) = \chi(B_0) + 2 < \chi(B_0) + 3 = \mathrm{wood}(G)$, hence $G \notin \mathrm{WOOD\text{-}EXACT\text{-}COLOR}$.

Thus $x \in L \iff G \in \mathrm{WOOD\text{-}EXACT\text{-}COLOR}$, completing the proof. $\square$

---

## 3. Verification

Run `.venv/bin/python -B -W error -u targets/rothe-cjtcs2000.001-wood-exact-color/verify.py` (pure integer arithmetic, zero floats/`Fraction`/`Decimal`/division operators, AST-self-audited). It builds the literal graph `G = A_0^{good} ⊔ B_0^{bad}` (using `K_3`/`K_4` core proxies with compact gaps `(8, 4)` inside `G`, checking the `(20, 100)` inequalities separately, and verifying a 1-clause SAT and 3-clause UNSAT Lemma 4 graph canonicalization independently) and executes a **literal line-by-line simulator of Wood's algorithm** (rules `(1), (2), (3a–c), (4a–b)` + Stage 2 `DD-SEQ`) across all `5` monotonicity patterns `t ∈ {0, 1, 2, 3, 4}`, checking:
- Exact similarity table and strict chain `s_1 + |V(B_0)| > s_2 + |V(B_0)| > s_3 + |V(B_0)| > s_A = s_B >` all other pairs (via exhaustive 2-hop scan, mathematically equivalent to checking all $\binom{|V(G)|}{2}$ unordered pairs).
- Witness run attains `wood(G) = max(χ(A_0) + 2, χ(B_0) + 3)` and colors `a_i, b_i ↦ i`, `v, v' ↦ ψ(v)`, and all `x_{v, k}, z_{i, k} ∈ {1, 2}`.
- First 3 pairs of **every** valid similarity ordering are forced to `{a_1, b_1}, {a_2, b_2}, {a_3, b_3}` assigning `1, 2, 3` (verified against reversed/adversarial tie-breaking on all remaining pairs!).
- Canonicalization helper preserves properness and never increases max color.
- `wood(G) == χ(G) ⇔ t` is odd across all `t ∈ {0, 1, 2, 3, 4}`.
