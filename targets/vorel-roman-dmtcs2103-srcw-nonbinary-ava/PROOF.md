# Proof: Non-Binary $\mathrm{SRCW}$ with $W = \{ava\}$ ($v \notin a^*$) Is $\mathsf{NP}$-Complete

## Scope and Non-Claims
- **Status disclaimer:** Written proof verified internally by exact pure-integer computation (`verify.py`); **not externally peer-reviewed** and **not formalized in Lean 4**.
- **Scope:** Establishes $\mathsf{NP}$-completeness of $\mathrm{SRCW}_{I,\{w\}}$ and $\mathrm{SRCW}_{I,\{w\}}^{\mathcal{SC}}$ for every $|I| \ge 3$ and every $w = ava$ with $a \in I$ and $v \in I^+ \setminus \{a\}^+$ (both `general` and `S.C.` columns of Table 3, p. 304). Leaves open $|I| \ge 3$ for $W = \{a^l b^k\}$ ($l \ge 1, k \ge 2$) and words whose first and last letters differ, binary $|I| = 2$ `S.C.` for $T_3 \setminus \{abb, baa\}$, and non-singleton $W$.

## 1. Preliminaries and Problem Statement
Let $I$ be a finite alphabet of size $d := |I| \ge 3$, let $a \in I$, and let $w = ava \in I^*$ where $v \in I^+ \setminus \{a\}^+$ (so $v$ contains at least one letter distinct from $a$). Following Vorel and Roman (*DMTCS* **17**:1, 2015, §§2.2 and 5, pp. 286, 303–304):
- A directed multigraph $G = (Q, E)$ is **admissible** if it is aperiodic (the lengths of its directed cycles have greatest common divisor $1$) and all vertices have equal out-degree.
- Given a directed multigraph $G = (Q, E)$ of constant out-degree $d$, a **coloring** (or edge-labeling) is a map $\delta : Q \times I \to Q$ such that for every $q \in Q$ and $r \in Q$, the number of letters $\gamma \in I$ with $\delta(q, \gamma) = r$ equals the multiplicity of the directed edge $(q, r)$ in $E$. We extend $\delta$ naturally to $Q \times I^* \to Q$ and $\delta(S, u) = \{\delta(q, u) \mid q \in S\}$.
- Write $G \in \mathbb{G}_w^d$ if there exists a coloring $\delta$ of $G$ such that $|\delta(Q, w)| = 1$.
- For fixed $I$ ($|I| = d \ge 3$) and fixed $w = ava$ ($v \notin a^*$), $\mathrm{SRCW}_{I,\{w\}}$ (resp. $\mathrm{SRCW}_{I,\{w\}}^{\mathcal{SC}}$) asks whether a given admissible (resp. strongly connected admissible) directed multigraph $G = (Q, E)$ of constant out-degree $d$ satisfies $G \in \mathbb{G}_w^d$.

**Theorem 1.** For every finite alphabet $I$ with $d = |I| \ge 3$ and every word $w = ava$ with $a \in I$ and $v \in I^+ \setminus \{a\}^+$, both $\mathrm{SRCW}_{I,\{w\}}$ and $\mathrm{SRCW}_{I,\{w\}}^{\mathcal{SC}}$ are $\mathsf{NP}$-complete.

Since every strongly connected admissible graph is admissible, it suffices to prove membership in $\mathsf{NP}$ for $\mathrm{SRCW}_{I,\{w\}}$ and $\mathsf{NP}$-hardness for $\mathrm{SRCW}_{I,\{w\}}^{\mathcal{SC}}$ (by a polynomial-time many-one reduction for fixed $I$ and $w$).

**Membership in $\mathsf{NP}$.** A coloring $\delta : Q \times I \to Q$ has size $O(|Q| \cdot d)$, respecting edge multiplicities is checkable in polynomial time, and computing $\delta(Q, w)$ takes $O(|Q| \cdot |w|)$ transitions. (Checking admissibility — constant out-degree and $\gcd$ of cycle lengths — is also polynomial-time; the problem statement guarantees admissible input graphs.)

### Source Problem $\mathrm{W\text{-}SAT}$
Recall the Boolean constraint satisfaction problem $\mathrm{W\text{-}SAT}$:
- **Input:** A finite variable set $X = \{x_1, \dots, x_n\}$ ($n \ge 1$) and a finite list of 4-tuples $\Phi = (C_1, \dots, C_m)$ ($m \ge 1$), where $C_j = (z_{j,1}, z_{j,2}, z_{j,3}, z_{j,4}) \in \{1, \dots, n\}^4$ (repetitions allowed).
- **Question:** Does there exist an assignment $\xi : X \to \{\mathbf{0}, \mathbf{1}\}$ such that for every $j \in \{1, \dots, m\}$:
  1. $\xi(x_{z_{j,r}}) = \mathbf{1}$ for at least one $r \in \{1, 2, 3, 4\}$,
  2. $\xi(x_{z_{j,r}}) = \mathbf{0}$ for at least one $r \in \{1, 2\}$,
  3. $\xi(x_{z_{j,r}}) = \mathbf{0}$ for at least one $r \in \{3, 4\}$?

**Fact 1 ($\mathrm{W\text{-}SAT}$ is $\mathsf{NP}$-complete).** The single 4-ary relation $R = \{(u_1,u_2,u_3,u_4) \in \{0,1\}^4 \mid (u_1 \vee u_2 \vee u_3 \vee u_4) \wedge (\neg u_1 \vee \neg u_2) \wedge (\neg u_3 \vee \neg u_4)\}$ contains $8$ tuples and violates all six Schaefer tractability conditions:
- not $0$-valid: $(0,0,0,0) \notin R$;
- not $1$-valid: $(1,1,1,1) \notin R$;
- not Horn (weakly negative): $(1,0,0,1), (0,1,1,0) \in R$, componentwise AND is $(0,0,0,0) \notin R$;
- not dual-Horn (weakly positive): $(1,0,1,0), (0,1,0,1) \in R$, componentwise OR is $(1,1,1,1) \notin R$;
- not bijunctive: $(1,0,0,0), (0,1,0,0), (0,0,1,0) \in R$, componentwise majority is $(0,0,0,0) \notin R$;
- not affine: $(1,0,0,0), (0,1,0,0), (0,0,1,0) \in R$, componentwise XOR is $(1,1,1,0) \notin R$.

By Schaefer's dichotomy theorem (1978), $\mathrm{W\text{-}SAT}$ is $\mathsf{NP}$-complete. (Allowing trivial inputs $n = 0$ or $m = 0$ is handled directly.)

---

## 2. Decomposition of $w = ava$
Decompose $w$ uniquely into maximal nonempty runs of identical letters. Since $w$ begins with $a$, ends with $a$, and contains at least one letter distinct from $a$, this decomposition has at least $3$ runs. Therefore we can factor $w$ in two ways:
1. **Suffix factorization (for Step 1):** Taking the last two maximal runs together with the final letter of the third-to-last run yields
   $$w = u_0 \cdot w', \qquad w' = x y^k a^l,$$
   where $u_0 \in I^*$ (possibly empty), $k \ge 1$, $l \ge 1$, $y \in I \setminus \{a\}$, and $x \in I \setminus \{y\}$. Note that $x$ may equal $a$ (e.g., $w = aba$, $u_0 = \varepsilon, x = a, y = b, k = l = 1$) or may be a third letter distinct from both $a$ and $y$ (e.g., $w = acba$, $u_0 = a, x = c, y = b, k = l = 1$). Notice $|w'| = k + l + 1$.
2. **Prefix factorization (for Step 2):** Taking the leading maximal $a$-run and the immediately following maximal block of letters in $I \setminus \{a\}$ yields
   $$w = a^\alpha \cdot c_1 c_2 \cdots c_\beta \cdot a \cdot u_1,$$
   where $\alpha \ge 1$, $\beta \ge 1$, $c_1, \dots, c_\beta \in I \setminus \{a\}$, and $u_1 \in I^*$ (possibly empty; guaranteed to be preceded by an $a$ because $w$ ends with $a$). Note that every maximal contiguous block of letters in $I \setminus \{a\}$ appearing anywhere in $w$ has length at most $|w| - 2$ (since both the first and last letters of $w$ are $a$).

---

## 3. Step 1: The Base Sink-State Graph $G_{w,\Phi}$
Given a $\mathrm{W\text{-}SAT}$ instance $(X, \Phi)$ with $n \ge 1, m \ge 1$, construct a directed multigraph $G_{w,\Phi} = (Q, E)$ of constant out-degree $d$ with distinguished sink vertex $q_0$.

First define the core graph $H_{w',\Phi}$ on vertex set $\{q_0\} \cup V_{\mathrm{core}}$:
- **Clause gadgets** (for each $j \in \{1, \dots, m\}$): three vertices $\mathrm{C}_j, \mathrm{C}'_j, \mathrm{C}''_j$, with outgoing edge multisets (each of size $d$):
  - $\mathrm{C}_j$: $d - 1$ edges to $\mathrm{C}'_j$ and $1$ edge to $\mathrm{C}''_j$;
  - $\mathrm{C}'_j$: $d - 1$ edges to $x_{z_{j,1}}$ and $1$ edge to $x_{z_{j,2}}$ (so $d$ parallel edges if $z_{j,1} = z_{j,2}$);
  - $\mathrm{C}''_j$: $d - 1$ edges to $x_{z_{j,3}}$ and $1$ edge to $x_{z_{j,4}}$.
- **Variable gadgets** (for each $i \in \{1, \dots, n\}$): vertices $x_i, \mathrm{W}_i, \mathrm{W}'_i$, plus $\mathrm{V}_{i,1}, \dots, \mathrm{V}_{i,k-1}$ (if $k \ge 2$) and $\mathrm{Z}_{i,1}, \dots, \mathrm{Z}_{i,l-1}$ (if $l \ge 2$). Write $\hat{v}_i := x_i$ if $k = 1$ and $\hat{v}_i := \mathrm{V}_{i,k-1}$ if $k \ge 2$; write $\hat{z}_i := q_0$ if $l = 1$ and $\hat{z}_i := \mathrm{Z}_{i,1}$ if $l \ge 2$. Outgoing edge multisets (each of size $d$):
  - if $k \ge 2$: $d$ edges from $x_i$ to $\mathrm{V}_{i,1}$, and $d$ edges from $\mathrm{V}_{i,t}$ to $\mathrm{V}_{i,t+1}$ ($1 \le t \le k - 2$);
  - $\hat{v}_i$: **$1$ edge to $\hat{z}_i$ and $d - 1$ edges to $\mathrm{W}_i$**;
  - $d$ edges from $\mathrm{W}_i$ to $\mathrm{W}'_i$, and $d$ edges from $\mathrm{W}'_i$ to $\hat{z}_i$;
  - if $l \ge 2$: $d$ edges from $\mathrm{Z}_{i,t}$ to $\mathrm{Z}_{i,t+1}$ ($1 \le t \le l - 2$), and $d$ edges from $\mathrm{Z}_{i,l-1}$ to $q_0$.
- **Sink:** $d$ self-loops from $q_0$ to $q_0$.

Next, if $|u_0| \ge 1$, for every vertex $u \in V_{\mathrm{core}}$ attach a chain of $|u_0|$ new vertices $\mathrm{P}_{u,0}, \dots, \mathrm{P}_{u,|u_0|-1}$ with $d$ parallel edges along each step $\mathrm{P}_{u,0} \to \mathrm{P}_{u,1} \to \cdots \to \mathrm{P}_{u,|u_0|-1} \to u$. If $|u_0| = 0$, no prefix vertices are added. Let $S := Q \setminus \{q_0\}$ and $N := |S|$. Note that $N \ge |V_{\mathrm{core}}| \ge 3m + 3n \ge 6$.

**Lemma 1 (Properties of $G_{w,\Phi}$).**
1. *(Forward)* If $G_{w,\Phi}$ admits a coloring $\delta$ with $\delta(Q, w) = \{q_0\}$, then $(X, \Phi) \in \mathrm{W\text{-}SAT}$.
2. *(Reverse)* If $\xi : X \to \{\mathbf{0}, \mathbf{1}\}$ satisfies $(X, \Phi)$, then $G_{w,\Phi}$ admits a coloring $\delta$ with $\delta(Q, w) = \{q_0\}$.
3. *(Acyclic sink structure)* In $G_{w,\Phi}$, every vertex has out-degree $d$, $q_0$ is the unique vertex with a self-loop, $G_{w,\Phi}[S]$ is a DAG, and every vertex of $S$ has a directed path to $q_0$.

*Proof of Lemma 1.*
First record the exact directed path lengths to $q_0$ in $H_{w',\Phi}$:
- $\mathrm{W}_i$ has unique path length $l + 1$ ($\mathrm{W}_i \to \mathrm{W}'_i \to \hat{z}_i \to \cdots \to q_0$);
- $\mathrm{W}'_i$ has unique path length $l$;
- $\mathrm{Z}_{i,t}$ ($1 \le t \le l - 1$) has unique path length $l - t$, so $\hat{z}_i$ has unique path length $l - 1$ (including $l = 1$, where $\hat{z}_i = q_0$ has length $0$);
- $\hat{v}_i$ has path lengths $l$ (via $\hat{z}_i$) and $l + 2$ (via $\mathrm{W}_i$);
- $\mathrm{V}_{i,t}$ ($1 \le t \le k - 2$) has path lengths $k - 1 - t + l$ and $k - 1 - t + l + 2$;
- $x_i$ has path lengths $k + l - 1$ and $k + l + 1 = |w'|$.
Note that any vertex of $H_{w',\Phi}$ can reach $q_0$ in $G_{w,\Phi}$ along a walk of length $L'$ if and only if its shortest path to $q_0$ has length at most $L'$ (since $q_0$ is a sink in $G_{w,\Phi}$). In particular, if the shortest path from a vertex $s \in S$ to $q_0$ is strictly greater than $L'$, then $\delta(s, u) \neq q_0$ for every word $u$ of length $L'$.

**(1) Forward.** Let $\delta$ be a coloring of $G_{w,\Phi}$ with $\delta(Q, w) = \{q_0\}$. For each $u \in V_{\mathrm{core}}$, let $\tilde{u} := \mathrm{P}_{u,0}$ if $|u_0| \ge 1$ and $\tilde{u} := u$ if $|u_0| = 0$. Since every prefix step consists of $d$ parallel edges, $\delta(\tilde{u}, u_0) = u$, and therefore $\delta(u, w') = \delta(\tilde{u}, w) = q_0$ for all $u \in V_{\mathrm{core}}$.

Define $\xi : X \to \{\mathbf{0}, \mathbf{1}\}$ by setting $\xi(x_i) := \mathbf{1}$ if $\delta(\hat{v}_i, a) = \hat{z}_i$, and $\xi(x_i) := \mathbf{0}$ otherwise. Observe that $\hat{v}_i$ has **only one** outgoing edge to $\hat{z}_i$ and $a \neq y$. Consequently, if $\delta(\hat{v}_i, y) = \hat{z}_i$, then $\delta(\hat{v}_i, a) = \mathrm{W}_i \neq \hat{z}_i$ (since all other $d - 1$ edges leave $\hat{v}_i$ for $\mathrm{W}_i$), so $\xi(x_i) = \mathbf{0}$.

Fix any clause $C_j = (z_{j,1}, z_{j,2}, z_{j,3}, z_{j,4})$ and recall $w' = x y^k a^l$:
- From $\mathrm{C}_j$: $\delta(\mathrm{C}_j, x) \in \{\mathrm{C}'_j, \mathrm{C}''_j\}$, so $\delta(\mathrm{C}_j, xy) = x_i$ for some $i \in \{z_{j,1}, z_{j,2}, z_{j,3}, z_{j,4}\}$. Reading $y^{k-1}$ moves $x_i$ deterministically to $\hat{v}_i$, leaving the suffix $a^l$ of length $l$. If $\delta(\hat{v}_i, a) = \mathrm{W}_i$, then after reading the first $a$ the walk is at $\mathrm{W}_i$ with $l - 1$ steps remaining, impossible because the unique distance from $\mathrm{W}_i$ to $q_0$ is $l + 1 > l - 1$. Thus $\delta(\hat{v}_i, a) = \hat{z}_i$, so $\xi(x_i) = \mathbf{1}$, verifying condition (1).
- From $\mathrm{C}'_j$: $\delta(\mathrm{C}'_j, x) = x_i$ for some $i \in \{z_{j,1}, z_{j,2}\}$. Reading $y^{k-1}$ reaches $\hat{v}_i$, leaving $y a^l$ of length $l + 1$. If $\delta(\hat{v}_i, y) = \mathrm{W}_i$, then after reading $y$ the walk is at $\mathrm{W}_i$ with $l$ steps remaining, impossible because the unique distance from $\mathrm{W}_i$ to $q_0$ is $l + 1 > l$. Thus $\delta(\hat{v}_i, y) = \hat{z}_i$, which forces $\delta(\hat{v}_i, a) = \mathrm{W}_i$ and hence $\xi(x_i) = \mathbf{0}$, verifying condition (2).
- Identically, $\delta(\mathrm{C}''_j, w') = q_0$ yields some $i \in \{z_{j,3}, z_{j,4}\}$ with $\xi(x_i) = \mathbf{0}$, verifying condition (3).

Thus $(X, \Phi) \in \mathrm{W\text{-}SAT}$.

**(2) Reverse.** Let $\xi : X \to \{\mathbf{0}, \mathbf{1}\}$ satisfy $(X, \Phi)$. Construct a coloring $\delta$ of $G_{w,\Phi}$ respecting all edge multiplicities:
- On every vertex whose outgoing edges all share a single target ($q_0$, $\mathrm{P}_{u,t}$, $\mathrm{W}_i$, $\mathrm{W}'_i$, $\mathrm{Z}_{i,t}$, and $x_i, \mathrm{V}_{i,t}$ when $k \ge 2$ except $\hat{v}_i$), the coloring is uniquely forced.
- On $\hat{v}_i$ ($1 \le i \le n$): if $\xi(x_i) = \mathbf{1}$, assign letter $a$ to the single edge $\hat{v}_i \to \hat{z}_i$ and all $d - 1$ letters of $I \setminus \{a\}$ to the $d - 1$ edges $\hat{v}_i \to \mathrm{W}_i$. If $\xi(x_i) = \mathbf{0}$, assign letter $y$ to the single edge $\hat{v}_i \to \hat{z}_i$ and all $d - 1$ letters of $I \setminus \{y\}$ to the $d - 1$ edges $\hat{v}_i \to \mathrm{W}_i$.
- On $\mathrm{C}_j$ ($1 \le j \le m$): by condition (1), at least one vertex $c_1 \in \{\mathrm{C}'_j, \mathrm{C}''_j\}$ has an outgoing edge to a variable vertex $x_i$ with $\xi(x_i) = \mathbf{1}$; let $c_2$ be the other vertex of $\{\mathrm{C}'_j, \mathrm{C}''_j\}$. Since $\mathrm{C}_j$ has at least one edge to each of $c_1$ and $c_2$ (specifically, $d - 1 \ge 2$ to $\mathrm{C}'_j$ and $1$ to $\mathrm{C}''_j$), assign letter $x$ to an edge $\mathrm{C}_j \to c_1$ and assign the remaining $d - 1$ letters of $I \setminus \{x\}$ to the remaining $d - 1$ edges (including $\mathrm{C}_j \to c_2$).
- On $c_1$: by conditions (2)–(3), $c_1$ has an outgoing edge to some $\mathbf{0}$-variable $x_{i_0}$, and by choice of $c_1$, $c_1$ also has an outgoing edge to some $\mathbf{1}$-variable $x_{i_1}$. Necessarily $i_0 \neq i_1$, so these are two distinct outgoing edges of $c_1$ (the two endpoints listed in the clause gadget differ, hence both endpoints receive multiplicity $\ge 1$ in $c_1$'s edge multiset). Since $x \neq y$, assign $x$ to an edge $c_1 \to x_{i_0}$, assign $y$ to an edge $c_1 \to x_{i_1}$, and assign the remaining $d - 2$ letters of $I \setminus \{x, y\}$ arbitrarily to the remaining $d - 2$ edges of $c_1$.
- On $c_2$: by conditions (2)–(3), $c_2$ has an outgoing edge to some $\mathbf{0}$-variable $x_{i'_0}$. Assign $x$ to an edge $c_2 \to x_{i'_0}$ and assign the remaining $d - 1$ letters of $I \setminus \{x\}$ arbitrarily to the remaining $d - 1$ edges of $c_2$.

We verify $\delta(q, w) = q_0$ for every $q \in Q$. First check $\delta(u, w') = q_0$ for every $u \in V_{\mathrm{core}}$ (where $w' = x y^k a^l$, $|w'| = k + l + 1$):
- $u = \mathrm{C}_j$: $\mathrm{C}_j \xrightarrow{x} c_1 \xrightarrow{y} x_{i_1}$ ($\xi = \mathbf{1}$) $\xrightarrow{y^{k-1}} \hat{v}_{i_1} \xrightarrow{a} \hat{z}_{i_1} \xrightarrow{a^{l-1}} q_0$, total length $1 + 1 + (k - 1) + 1 + (l - 1) = k + l + 1 = |w'|$.
- $u \in \{\mathrm{C}'_j, \mathrm{C}''_j\}$: $u \xrightarrow{x} x_i$ ($\xi = \mathbf{0}$) $\xrightarrow{y^{k-1}} \hat{v}_i \xrightarrow{y} \hat{z}_i \xrightarrow{a^{l-1}} q_0$ (then $a$ loops at $q_0$), reaching $q_0$ in $1 + (k - 1) + 1 + (l - 1) = k + l < |w'|$ steps.
- $u = x_i$:
  - If $k = 1$, then $x_i = \hat{v}_i$ and $w' = x y a^l$. Reading $x$ reaches either $\hat{z}_i$ (distance $l - 1$ to $q_0$) or $\mathrm{W}_i$ (distance $l + 1$ to $q_0$). The remaining word $y a^l$ has length $l + 1$, so in both cases $\delta(x_i, w') = q_0$.
  - If $k \ge 2$, reading $x y^{k-2}$ moves $x_i$ deterministically to $\hat{v}_i$, leaving $y^2 a^l$. Reading the next $y$ reaches either $\hat{z}_i$ (distance $l - 1$) or $\mathrm{W}_i$ (distance $l + 1$), and $y a^l$ has length $l + 1$, so $\delta(x_i, w') = q_0$.
- $u = \mathrm{V}_{i,t}$ ($1 \le t \le k - 2$): reading $x y^{k-2-t}$ moves $u$ to $\hat{v}_i$, leaving $y^{t+2} a^l$. Reading one more $y$ lands in $\{\hat{z}_i, \mathrm{W}_i\}$ (max distance $l + 1$), and $y^{t+1} a^l$ has length $t + l + 1 > l + 1$. For $t = k - 1$, $u = \hat{v}_i$ reads $x$ into $\{\hat{z}_i, \mathrm{W}_i\}$ with $y^k a^l$ remaining (length $k + l \ge l + 2 > l + 1$ since $k \ge 2$).
- $u \in \{\mathrm{W}_i, \mathrm{W}'_i, \mathrm{Z}_{i,t}\}$: every path to $q_0$ has length $\le l + 1 < k + l + 1 = |w'|$.

Now check $\delta(q, w) = q_0$ for every $q \in Q$ (if $|u_0| = 0$, $w = w'$ and we are done). Assume $|u_0| \ge 1$ and write $v_{\mathrm{last}} \in I$ for the final letter of $u_0$:
- $q = q_0$: trivial ($q_0$ is a sink).
- $q = \mathrm{P}_{u,0}$ ($u \in V_{\mathrm{core}}$): reads $u_0$ to $u$, then $w'$ to $q_0$ by above.
- $q = \mathrm{P}_{u,t}$ ($1 \le t \le |u_0| - 1$): reads $|u_0| - t$ steps to $u$, leaving a suffix $\sigma_t$ of $w$ of length $|w'| + t$ ending in $w'$.
  - If $u \in V_{\mathrm{core}} \setminus \{\mathrm{C}_j, \mathrm{C}'_j, \mathrm{C}''_j \mid 1 \le j \le m\}$ (variable gadget): maximum path length from $u$ to $q_0$ is $\le k + l + 1 = |w'| < |w'| + t$.
  - If $u \in \{\mathrm{C}'_j, \mathrm{C}''_j\}$: after $1$ step we reach some $x_i$ with remaining length $|w'| + t - 1 \ge |w'| = k + l + 1$ (maximum path length from $x_i$ to $q_0$).
  - If $u = \mathrm{C}_j$ and $t \ge 2$: after $2$ steps we reach some $x_i$ with remaining length $|w'| + t - 2 \ge |w'|$.
  - If $u = \mathrm{C}_j$ and $t = 1$: the remaining word is $v_{\mathrm{last}} w' = v_{\mathrm{last}} x y^k a^l$. Reading $v_{\mathrm{last}}$ lands in $\{c_1, c_2\}$. By construction, **both** $c_1$ and $c_2$ map $x$ to a $\mathbf{0}$-variable $x_i$, from which $y^{k-1} y$ reaches $\hat{z}_i$ and $a^{l-1}$ reaches $q_0$ (total $1 + 1 + (k - 1) + 1 + (l - 1) = k + l + 1 < |w'| + 1$; the last $a$ loops at $q_0$).
- $q = u \in V_{\mathrm{core}}$: same check as $t = |u_0| \ge 1$ above (in particular, when $u = \mathrm{C}_j$ and $|u_0| = 1$, the first letter read is $v_{\mathrm{last}}$, mapping $\mathrm{C}_j$ into $\{c_1, c_2\}$, followed by $w'$, which resets both $c_1$ and $c_2$ to $q_0$ via a $\mathbf{0}$-variable).

**(3) Acyclic sink structure.** Immediate from the directed edges: $\mathrm{P}_{u,0} \to \cdots \to \mathrm{P}_{u,|u_0|-1} \to u$, $\mathrm{C}_j \to \{\mathrm{C}'_j, \mathrm{C}''_j\} \to \{x_i\} \to \mathrm{V}_{i,1} \to \cdots \to \hat{v}_i \to \{\mathrm{W}_i \to \mathrm{W}'_i, \hat{z}_i\} \to \mathrm{Z}_{i,1} \to \cdots \to q_0$ is strictly acyclic on $S$ and reaches $q_0$ from every vertex of $S$, and only $q_0$ carries self-loops. $\square$

---

## 4. Step 2: The Delay-Protected Sink Gadget $B_K(w)$ and Strongly Connected Graph $\overline{G}_{w,\Phi}$
Fix $K := |w| + 1$, and fix any single letter $b^* \in I \setminus \{a\}$ (exists since $d \ge 3$). Define the incomplete partial DFA $B_K(w) = (Q_B, I, \delta_B)$ on $K + 1 = |w| + 2$ states $Q_B := \{q_0, b_1, \dots, b_K\}$ with a unique missing transition $(b_K, b^*)$:
- For $q_0$: $\delta_B(q_0, a) := q_0$, and $\delta_B(q_0, \gamma) := b_1$ for all $\gamma \in I \setminus \{a\}$.
- For $1 \le i \le K - 1$: $\delta_B(b_i, a) := q_0$, and $\delta_B(b_i, \gamma) := b_{i+1}$ for all $\gamma \in I \setminus \{a\}$.
- For $b_K$: $\delta_B(b_K, a) := q_0$, $\delta_B(b_K, \gamma) := b_K$ for all $\gamma \in I \setminus \{a, b^*\}$, and $(b_K, b^*)$ is **undefined**.

(Note that $|I \setminus \{a, b^*\}| = d - 2 \ge 1$ since $d \ge 3$.)

**Lemma 2 (Properties of $B_K(w)$).**
1. *(Suffix stability)* For every suffix $\sigma$ of $w$, $\delta_B(q_0, \sigma)$ is defined and equals $q_0$.
2. *(Reset to $q_0$)* For every $q \in Q_B$, $\delta_B(q, w)$ is defined and equals $q_0$.
3. *(Distance barrier)* Every directed path in $B_K(w)$ from $q_0$ to $b_K$ has length at least $K = |w| + 1$.
4. *(Reachability)* In $B_K(w)$, every state of $Q_B$ is reachable from $q_0$, and $q_0$ is reachable from every state of $Q_B$.

*Proof of Lemma 2.*
1. The empty suffix $\sigma = \varepsilon$ is trivial. Any nonempty suffix $\sigma$ of $w$ ends with $a$ (since $w$ ends with $a$), and every maximal contiguous block of letters from $I \setminus \{a\}$ in $\sigma$ has length at most $|w| - 2 < K$ (Section 2). Starting at $q_0$, each $a$ maps $q_0 \mapsto q_0$; each maximal block of $s$ letters from $I \setminus \{a\}$ ($1 \le s \le |w| - 2 \le K - 3$) moves $q_0 \to b_1 \to \cdots \to b_s$ (never hitting $b_K$ and hence always defined), and the immediately following $a$ maps $b_s \mapsto q_0$. Because $\sigma$ ends with $a$, we conclude $\delta_B(q_0, \sigma) = q_0$.
2. For $q = q_0$, apply (1) with $\sigma = w$. For $q = b_i$ ($1 \le i \le K$), the first letter of $w$ is $a$, so $\delta_B(b_i, a) = q_0$ (defined), and the remaining suffix $\sigma$ satisfies $\delta_B(q_0, \sigma) = q_0$ by (1).
3. In $B_K(w)$, every transition either resets to $q_0$, keeps $b_K$ at $b_K$, or increases the subscript index by $+1$ (from $0$ for $q_0$ to $1, \dots, K$). Thus any path from $q_0$ to $b_K$ has length at least $K = |w| + 1$ (attained by $q_0 \to b_1 \to \cdots \to b_K$).
4. The path $q_0 \to b_1 \to \cdots \to b_K$ reaches every $q \in Q_B$ from $q_0$, and every $b_i$ has an edge $b_i \to q_0$. $\square$

### Construction of $\overline{G}_{w,\Phi}$
Using the prefix factorization $w = a^\alpha c_1 \cdots c_\beta a u_1$ ($\alpha \ge 1, \beta \ge 1$, $c_1, \dots, c_\beta \in I \setminus \{a\}$) and an enumeration $S = Q \setminus \{q_0\} = \{s_1, \dots, s_N\}$, form the directed multigraph $\overline{G}_{w,\Phi} = (\overline{Q}, \overline{E})$ by taking the disjoint union of:
1. $G_{w,\Phi}$ with the $d$ self-loops at $q_0$ removed;
2. The underlying unlabeled directed multigraph of $B_K(w)$ (identifying its state $q_0$ with the state $q_0$ of $G_{w,\Phi}$), with the single missing edge $(b_K, b^*)$ replaced by one edge $b_K \to \mathrm{F}_{1,0}$;
3. Feed states $F := \{\mathrm{F}_{i,p} \mid 1 \le i \le N,\; 0 \le p \le \beta\}$ with outgoing edge multisets (each of size $d$):
   - $\mathrm{F}_{i,0}$: $1$ edge to $\mathrm{F}_{\min(i+1, N), 0}$ and $d - 1$ edges to $\mathrm{F}_{i,1}$ ($1 \le i \le N$);
   - $\mathrm{F}_{i,p}$: $1$ edge to $\mathrm{F}_{i,0}$ and $d - 1$ edges to $\mathrm{F}_{i,p+1}$ ($1 \le i \le N$, $1 \le p \le \beta - 1$);
   - $\mathrm{F}_{i,\beta}$: $1$ edge to $q_0$ and $d - 1$ edges to $s_i$ ($1 \le i \le N$).

Check the structural properties of $\overline{G}_{w,\Phi}$:
- **Constant out-degree $d$:** Every vertex in $S$, $Q_B$, and $F$ has out-degree exactly $d$.
- **Strong connectivity:** From $q_0$, Lemma 2(4) reaches all of $Q_B$ (including $b_K$), hence reaches $\mathrm{F}_{1,0}$ via $b_K \to \mathrm{F}_{1,0}$, hence reaches every $\mathrm{F}_{i,0}$ ($i = 1, \dots, N$), hence reaches every $\mathrm{F}_{i,p}$ ($0 \le p \le \beta$), and hence reaches every $s_i \in S$ via $\mathrm{F}_{i,\beta} \to s_i$. Conversely, every $s_i \in S$ reaches $q_0$ by Lemma 1(3), every $\mathrm{F}_{i,p}$ reaches $q_0$ via $\mathrm{F}_{i,p} \to \cdots \to \mathrm{F}_{i,\beta} \to q_0$, and every $q \in Q_B$ reaches $q_0$ by Lemma 2(4).
- **Aperiodicity (admissibility):** $q_0$ has a self-loop ($q_0 \to q_0$ from $B_K(w)$), giving a cycle of length $1$, so the $\gcd$ of cycle lengths is $1$.
- **Polynomial size and time:** $|\overline{Q}| = N + (|w| + 2) + N(\beta + 1)$, where $N = |V_{\mathrm{core}}| \cdot (|u_0| + 1) = O(|w| \cdot (n + m))$. Since $d$ and $w$ are fixed, $\overline{G}_{w,\Phi}$ is constructed in polynomial time.

---

## 5. Proof of Theorem 1 ($\overline{G}_{w,\Phi} \in \mathbb{G}_w^d \iff (X, \Phi) \in \mathrm{W\text{-}SAT}$)

**($\Rightarrow$ Forward.)** Suppose $\overline{\delta}$ is a coloring of $\overline{G}_{w,\Phi}$ with $\overline{\delta}(\overline{Q}, w) = \{q^*\}$ for some $q^* \in \overline{Q}$.
The unique directed edge in $\overline{G}_{w,\Phi}$ with tail in $Q_B$ and head outside $Q_B$ is $b_K \to \mathrm{F}_{1,0}$. By Lemma 2(3), every directed path in $B_K(w)$ from $q_0$ to $b_K$ has length at least $K = |w| + 1$, so no directed walk in $\overline{G}_{w,\Phi}$ of length $|w|$ starting at $q_0$ can traverse the edge $b_K \to \mathrm{F}_{1,0}$. Therefore $q^* = \overline{\delta}(q_0, w) \in Q_B$. Since $Q_B \cap S = \emptyset$, we have $q^* \notin S$.

Define a coloring $\delta$ of $G_{w,\Phi}$ by keeping $\overline{\delta}$ on all edges with tail in $S$ (whose heads all lie in $S \cup \{q_0\}$) and assigning all letters of $I$ to the $d$ self-loops at $q_0$. For any $s \in S$, since $\overline{\delta}(s, w) = q^* \notin S$, the $w$-walk from $s$ in $\overline{G}_{w,\Phi}$ must leave $S$ at some step $r \in \{1, \dots, |w|\}$. Because the only vertex outside $S$ reachable in one step from $S$ is $q_0$, the walk visits $q_0$ at some step $r \le |w|$ (agreeing with $\delta$ on steps $1, \dots, r$). Since $q_0$ is a sink in $G_{w,\Phi}$, we obtain $\delta(s, w) = q_0$ for every $s \in S$, and trivially $\delta(q_0, w) = q_0$. Thus $\delta(Q, w) = \{q_0\}$, and by Lemma 1(1), $(X, \Phi) \in \mathrm{W\text{-}SAT}$.

**($\Leftarrow$ Reverse.)** Suppose $(X, \Phi) \in \mathrm{W\text{-}SAT}$, and let $\delta$ be a coloring of $G_{w,\Phi}$ with $\delta(Q, w) = \{q_0\}$ given by Lemma 1(2). Define a coloring $\overline{\delta}$ of $\overline{G}_{w,\Phi}$ respecting all edge multiplicities:
- On edges with tail in $S$: set $\overline{\delta} := \delta$.
- On edges with tail in $Q_B$: set $\overline{\delta} := \delta_B$, and label the edge $b_K \to \mathrm{F}_{1,0}$ with $b^*$.
- On $F$:
  - $\overline{\delta}(\mathrm{F}_{i,0}, a) := \mathrm{F}_{\min(i+1, N), 0}$, and $\overline{\delta}(\mathrm{F}_{i,0}, \gamma) := \mathrm{F}_{i,1}$ for all $\gamma \in I \setminus \{a\}$;
  - $\overline{\delta}(\mathrm{F}_{i,p}, a) := \mathrm{F}_{i,0}$, and $\overline{\delta}(\mathrm{F}_{i,p}, \gamma) := \mathrm{F}_{i,p+1}$ for all $\gamma \in I \setminus \{a\}$ ($1 \le p \le \beta - 1$);
  - $\overline{\delta}(\mathrm{F}_{i,\beta}, a) := q_0$, and $\overline{\delta}(\mathrm{F}_{i,\beta}, \gamma) := s_i$ for all $\gamma \in I \setminus \{a\}$.

Verify $\overline{\delta}(q, w) = q_0$ for every $q \in \overline{Q}$ (recall $w = a^\alpha c_1 \cdots c_\beta a u_1$ with $c_1, \dots, c_\beta \in I \setminus \{a\}$):
1. **$q \in Q_B$:** By Lemma 2(2), $\delta_B(q, w)$ is defined and equals $q_0$; thus the $w$-walk from $q$ never traverses $(b_K, b^*)$ and ends at $q_0$.
2. **$q \in S$:** Since $\delta(q, w) = q_0$ in $G_{w,\Phi}$, let $r \in \{1, \dots, |w|\}$ be the first step at which the $w$-walk from $q$ in $G_{w,\Phi}$ visits $q_0$. Up to step $r$, $\overline{\delta}$ agrees with $\delta$, so $\overline{\delta}(q, w_1 \cdots w_r) = q_0$. The remaining word $\sigma := w_{r+1} \cdots w_{|w|}$ is a suffix of $w$ (possibly empty if $r = |w|$), and by Lemma 2(1), $\overline{\delta}(q, w) = \delta_B(q_0, \sigma) = q_0$.
3. **$q = \mathrm{F}_{i,p} \in F$:**
   - If $p = 0$: $a^\alpha$ maps $\mathrm{F}_{i,0} \mapsto \mathrm{F}_{i',0}$ with $i' = \min(i + \alpha, N)$; $c_1 \cdots c_\beta \in (I \setminus \{a\})^\beta$ maps $\mathrm{F}_{i',0} \mapsto \mathrm{F}_{i',\beta}$; $a$ maps $\mathrm{F}_{i',\beta} \mapsto q_0$; and the suffix $u_1$ maps $q_0 \mapsto q_0$ by Lemma 2(1).
   - If $1 \le p \le \beta - 1$: the first $a$ maps $\mathrm{F}_{i,p} \mapsto \mathrm{F}_{i,0}$; the remaining $a^{\alpha - 1}$ maps $\mathrm{F}_{i,0} \mapsto \mathrm{F}_{i',0}$ with $i' = \min(i + \alpha - 1, N)$; $c_1 \cdots c_\beta$ maps $\mathrm{F}_{i',0} \mapsto \mathrm{F}_{i',\beta}$; $a$ maps $\mathrm{F}_{i',\beta} \mapsto q_0$; and $u_1$ maps $q_0 \mapsto q_0$ by Lemma 2(1).
   - If $p = \beta$: the first $a$ maps $\mathrm{F}_{i,\beta} \mapsto q_0$, and the remaining suffix $a^{\alpha - 1} c_1 \cdots c_\beta a u_1$ of $w$ maps $q_0 \mapsto q_0$ by Lemma 2(1).

Therefore $\overline{\delta}(\overline{Q}, w) = \{q_0\}$, so $\overline{G}_{w,\Phi} \in \mathbb{G}_w^d$. This completes the proof of Theorem 1. $\square$
