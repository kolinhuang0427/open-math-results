# NP-Completeness of $(1, 2)$- and $(2, 1)$-Bounded Acyclic Orientations (Complete Dichotomy for EgresOpen 2009 Problem 1)

**Target:** `targets/kiraly-2009-12-acyclic-orient/`  
**Primary Sources:**
- Zoltán Király, Category *"Orientations"* of **EgresOpen** (2009), cited as Problem 1 in Zoltán Király and Dömötör Pálvölgyi, *"Acyclic orientations with degree constraints"*, `arXiv:1806.03426v1` / `EGRES TR-18-07` (June 2018), pp. 1–2, 7.
- Restated verbatim open in *Vertex-ordering and arc-partitioning problems*, `arXiv:2509.05245` (Sept. 5, 2025), p. 2: *"For $k = \ell = 2$, the $(f', g')$-bounded acyclic orientation problem becomes $\mathsf{NP}$-complete [18], but the complexity of the case where $k = 1$ and $\ell = 2$ remains open."* (Equivalently, Open Problem 1 of `EGRES TR-18-07`, p. 7: *"Is Problem 1 in $\mathsf{P}$ for the special case $k = 2$ and $\ell = 1$?"*)

---

## 1. Exact Problem Statement and Main Results

Let $G = (V, E)$ be a finite, connected, loopless undirected multigraph (parallel edges allowed), with two distinct distinguished vertices $s, t \in V$ and positive integers $k, \ell \ge 1$. For an orientation $\vec{G}$ of $G$ and $v \in V$, let $\varrho(v)$ and $\delta(v)$ denote the indegree and outdegree of $v$, respectively.

**Problem 1 (`EgresOpen` 2009; `arXiv:1806.03426v1`, p. 2).** *Given $(G, s, t, k, \ell)$, decide whether $G$ admits an acyclic orientation such that for every vertex $v \in V \setminus \{s, t\}$, there exist $k$ pairwise arc-disjoint directed paths from $s$ to $v$ and $\ell$ pairwise arc-disjoint directed paths from $v$ to $t$.*

**Equivalence with vertex orderings (`arXiv:1806.03426v1`, Claim 1).** For completeness we recall the 3-line proof: if such paths exist, then $\varrho(v) \ge k$ and $\delta(v) \ge \ell$ for every $v \in V \setminus \{s, t\}$. Conversely, let $\vec{G}$ be an acyclic orientation with $\varrho(s) = \delta(t) = 0$ and $\varrho(v) \ge k$, $\delta(v) \ge \ell$ for all $v \in V \setminus \{s, t\}$. Notice that since $k, \ell \ge 1$, $s$ is the *unique* vertex of indegree $0$ and $t$ is the *unique* vertex of outdegree $0$; hence any topological ordering $(v_1, \dots, v_N)$ of $\vec{G}$ necessarily has $v_1 = s$ and $v_N = t$. For any $X \subseteq V$ with $s \notin X$ and $v \in X$, the first vertex $v_i \in X$ satisfies $\varrho(X) \ge \varrho(v_i) \ge k$; symmetrically, $\delta(Y) \ge \ell$ whenever $t \notin Y$ and $v \in Y$. By Menger's theorem, the required $k$ and $\ell$ arc-disjoint paths exist.

Thus $(G, s, t, k, \ell)$ is a YES-instance of Problem 1 **if and only if** there exists a strict total order $<$ on $V$ with $s$ first and $t$ last such that for every $v \in V \setminus \{s, t\}$, the number of edges (counted with multiplicity) connecting $v$ to vertices $u < v$ is at least $k$, and the number of edges (counted with multiplicity) connecting $v$ to vertices $w > v$ is at least $\ell$. We write $\operatorname{left}_<(v)$ and $\operatorname{right}_<(v)$ for these two counts.

**Main Theorem 1.** *Problem 1 is $\mathsf{NP}$-complete for $(k, \ell) = (1, 2)$ and for $(k, \ell) = (2, 1)$, even when restricted to connected loopless multigraphs of maximum edge multiplicity $2$ (with $s$ and $t$ having multiplicity at most $2$ to any other vertex).*

**Corollary 1 (Complete dichotomy for all $(k, \ell) \in \mathbb{Z}_{\ge 1}^2$).** *For fixed positive integers $k, \ell \ge 1$, Problem 1 is solvable in polynomial time if $(k, \ell) = (1, 1)$ (Lempel–Even–Cederbaum 1967, via $st$-numbering), and is $\mathsf{NP}$-complete for every pair $(k, \ell) \ne (1, 1)$.*

**Corollary 2 (Simple-graph $(s, t_1, t_2)$ analogue).** *Given a finite simple undirected graph $G = (V, E)$ and three distinct vertices $s, t_1, t_2 \in V$, deciding whether $V$ admits a total order with $s$ first and $\{t_1, t_2\}$ last such that every $v \in V \setminus \{s, t_1, t_2\}$ has at least $1$ neighbor preceding it and at least $2$ neighbors succeeding it is $\mathsf{NP}$-complete.* *(Note: with a single fixed sink $t$, no simple graph on $n \ge 3$ vertices can satisfy $\operatorname{right}_<(v_{n-1}) \ge 2$ since only $t$ follows $v_{n-1}$.)*

---

## 2. Two Elementary Gadgets

Throughout Section 2, assume $s$ is first, $t$ is last, and every $v \in V \setminus \{s, t\}$ satisfies $\operatorname{left}_<(v) \ge 1$ and $\operatorname{right}_<(v) \ge 2$.

### Lemma 1 (Arrow gadget $\operatorname{arc}(a \prec b)$)
*Let $a, b \in V \setminus \{s, t\}$ be distinct vertices, and add a fresh vertex $h$ connected to $a$ by $1$ edge and to $b$ by $2$ parallel edges ($\deg(h) = 3$). Then in every valid ordering $<$ of $G$, we have $a < h < b$. Moreover, in the orientation induced by any ordering with $a < h < b$, vertex $h$ satisfies $\operatorname{left}_<(h) = 1$ and $\operatorname{right}_<(h) = 2$, contributes $1$ to $\operatorname{right}_<(a)$, and contributes $2$ to $\operatorname{left}_<(b)$ (and $0$ to $\operatorname{right}_<(b)$).*

*Proof.* All edges incident to $h$ go to $a$ ($1$ edge) or $b$ ($2$ edges). If $b < h$, then only the single edge $ha$ can go right from $h$, giving $\operatorname{right}_<(h) \le 1 < 2$, contradiction. Hence $h < b$. Since both edges $hb$ go right from $h$, only $ha$ can go left from $h$, so $\operatorname{left}_<(h) \ge 1$ forces $a < h$. Thus $a < h < b$, and the contributions to $a, b, h$ follow immediately. $\square$

### Lemma 2 (Uniform splitter/clause gadget $\operatorname{Split}(S; L, R)$)
*Let $L, R \in V \setminus \{s, t\}$ be distinct vertices and let $S \subseteq V \setminus \{s, t, L, R\}$ be a nonempty set of vertices. Define $\operatorname{Split}(S; L, R)$ by adding four fresh vertices $u^L, h^L, u^R, h^R$ with:*
- *an arrow gadget $\operatorname{arc}(u^L \prec L)$ (edges: $1\times u^L h^L$, $2\times h^L L$), plus $1$ edge $u^L w$ for each $w \in S$ and $1$ edge $u^L t$;*
- *an arrow gadget $\operatorname{arc}(R \prec u^R)$ (edges: $1\times R h^R$, $2\times h^R u^R$), plus $1$ edge $u^R w$ for each $w \in S$ and $1$ edge $u^R t$.*

*Then:*
1. *(Soundness.) In every valid ordering $<$, there exists $w_1 \in S$ with $w_1 < L$ and there exists $w_2 \in S$ with $R < w_2$.*
2. *(Completeness.) For any ordering of $V \setminus \{u^L, h^L, u^R, h^R\}$ with $s$ first, $t$ last, some $w_1 \in S$ strictly preceding $L$, and some $w_2 \in S$ strictly succeeding $R$, inserting $u^L, h^L$ immediately before $L$ (in order $u^L < h^L < L$) and inserting $h^R, u^R$ immediately after $R$ (in order $R < h^R < u^R$) satisfies $\operatorname{left}_< \ge 1$ and $\operatorname{right}_< \ge 2$ on all four vertices $u^L, h^L, u^R, h^R$.*

*Proof.*
1. By Lemma 1, $u^L < h^L < L$ and $R < h^R < u^R$.
   - The edges incident to $u^L$ are $u^L h^L$, $u^L t$, and $\{u^L w : w \in S\}$. Because $u^L < h^L$ and $u^L < t$, neither $h^L$ nor $t$ lies left of $u^L$. Therefore $\operatorname{left}_<(u^L) \ge 1$ forces some $w_1 \in S$ to satisfy $w_1 < u^L < L$.
   - The edges incident to $u^R$ are $2\times h^R u^R$, $u^R t$, and $\{u^R w : w \in S\}$. Because $h^R < u^R$, the two parallel edges $h^R u^R$ contribute $0$ to $\operatorname{right}_<(u^R)$, and $u^R t$ contributes $1$. Therefore $\operatorname{right}_<(u^R) \ge 2$ forces some $w_2 \in S$ to satisfy $R < u^R < w_2$.
2. Place $u^L, h^L$ immediately before $L$ (so $w_1 < u^L < h^L < L < t$ since $w_1 < L$ and no vertex of $S$ lies between $u^L$ and $L$) and place $h^R, u^R$ immediately after $R$ (so $R < h^R < u^R < w_2 < t$ since $R < w_2$ and no vertex of $S$ lies between $R$ and $u^R$). Then:
   - $\operatorname{left}_<(u^L) \ge 1$ (from $w_1$) and $\operatorname{right}_<(u^L) \ge 2$ (from $h^L$ and $t$);
   - $\operatorname{left}_<(h^L) = 1$ (from $u^L$) and $\operatorname{right}_<(h^L) = 2$ (from $2\times L$);
   - $\operatorname{left}_<(h^R) = 1$ (from $R$) and $\operatorname{right}_<(h^R) = 2$ (from $2\times u^R$);
   - $\operatorname{left}_<(u^R) \ge 2 \ge 1$ (from $2\times h^R$) and $\operatorname{right}_<(u^R) \ge 2$ (from $w_2$ and $t$). $\square$

---

## 3. Proof of Main Theorem 1

Membership in $\mathsf{NP}$ is immediate: a candidate total ordering $<$ (or orientation $\vec{G}$) can be verified in polynomial time by checking acyclicity and counting $\varrho(v), \delta(v)$ at every vertex (equivalently checking $\operatorname{left}_<(v) \ge k, \operatorname{right}_<(v) \ge \ell$).

To prove $\mathsf{NP}$-hardness for $(k, \ell) = (1, 2)$, we reduce from **`Not-All-Equal 3-SAT` (`NAE-3-SAT`)** (Schaefer 1978; Garey–Johnson 1979, `[LO3]`): given variables $x_1, \dots, x_n$ ($n \ge 1$) and clauses $C_1, \dots, C_m$ ($m \ge 1$), each a set of exactly $3$ distinct literals from $\{x_1, \bar{x}_1, \dots, x_n, \bar{x}_n\}$, decide whether there is a truth assignment $\alpha : \{x_1, \dots, x_n\} \to \{\mathrm{T}, \mathrm{F}\}$ such that every clause $C_j$ contains at least one true literal and at least one false literal.

### Construction
Given an instance $\Phi$ with $n$ variables and $m$ clauses, build the multigraph $G_\Phi = (V, E)$ with source $s$ and sink $t$:
1. **Base vertices:** $s, t, L, R$, and the $2n$ literal vertices $\mathcal{L} := \{x_1, \bar{x}_1, \dots, x_n, \bar{x}_n\}$.
2. **Anchor edges:** For every $v \in \{L, R\} \cup \mathcal{L}$, add $1$ edge $sv$ and $2$ parallel edges $vt$.
3. **Wall arrow:** Add $\operatorname{arc}(L \prec R)$ (one fresh vertex $h_0$ with $1\times Lh_0$ and $2\times h_0 R$).
4. **Variable splitters:** For each $i \in \{1, \dots, n\}$, add $\operatorname{Split}(\{x_i, \bar{x}_i\}; L, R)$ (fresh vertices $y_i^L, h_{y,i}^L, y_i^R, h_{y,i}^R$).
5. **Clause checkers:** For each $j \in \{1, \dots, m\}$, add $\operatorname{Split}(C_j; L, R)$ (fresh vertices $c_j^L, h_{c,j}^L, c_j^R, h_{c,j}^R$).

**Graph parameters:**
- $|V| = 4 + 2n + 1 + 4(n + m) = 6n + 4m + 5$;
- $|E| = 3(2n + 2) + 3 + 12n + 14m = 18n + 14m + 9$ (strictly polynomial, constructed in linear time!).
- **Connected & loopless:** Every vertex in $\{L, R\} \cup \mathcal{L}$ connects directly to $s$ and $t$; every splitter/checker vertex $u^\bullet$ connects directly to $t$, and every arrow vertex $h^\bullet$ connects to $L, R, u^\bullet$. No loops exist.
- **Maximum edge multiplicity is $2$:** The only parallel edges are the $2\times vt$ anchor edges and the $2\times h^\bullet b$ arrow edges (all gadget vertex sets are disjoint, and each clause $C_j$ consists of $3$ distinct literals).

### Correctness ($\Phi \in \text{NAE-3-SAT} \iff (G_\Phi, s, t, 1, 2)$ is a YES-instance)

**($\Rightarrow$) Completeness.** Suppose $\alpha$ is a satisfying `NAE-3-SAT` assignment for $\Phi$. Partition the $2n$ literal vertices into $A_{\mathrm{T}}$ (the $n$ literals evaluated to $\mathrm{T}$ by $\alpha$) and $A_{\mathrm{F}}$ (the $n$ literals evaluated to $\mathrm{F}$ by $\alpha$). Consider the linear ordering:
$$s,\ A_{\mathrm{T}},\ \big(y_1^L, h_{y,1}^L, \dots, y_n^L, h_{y,n}^L,\ c_1^L, h_{c,1}^L, \dots, c_m^L, h_{c,m}^L\big),\ L,\ h_0,\ R,\ \big(h_{y,1}^R, y_1^R, \dots, h_{y,n}^R, y_n^R,\ h_{c,1}^R, c_1^R, \dots, h_{c,m}^R, c_m^R\big),\ A_{\mathrm{F}},\ t,$$
with elements inside $A_{\mathrm{T}}$ and inside $A_{\mathrm{F}}$ ordered arbitrarily. Clearly $s$ is first and $t$ is last. Check every $v \in V \setminus \{s, t\}$:
- Every $v \in \{L, R\} \cup \mathcal{L}$ has $1$ edge $sv$ going left and $2$ parallel edges $vt$ going right, so $\operatorname{left}_<(v) \ge 1$ and $\operatorname{right}_<(v) \ge 2$.
- Vertex $h_0$ lies between $L$ and $R$, so $\operatorname{left}_<(h_0) = 1$ and $\operatorname{right}_<(h_0) = 2$ (Lemma 1).
- For every $i \in \{1, \dots, n\}$, exactly one of $x_i, \bar{x}_i$ lies in $A_{\mathrm{T}}$ (strictly before every $y_i^L$) and the other lies in $A_{\mathrm{F}}$ (strictly after every $y_i^R$). By Lemma 2(2), $y_i^L, h_{y,i}^L, h_{y,i}^R, y_i^R$ all satisfy $\operatorname{left}_< \ge 1$ and $\operatorname{right}_< \ge 2$. (Explicitly, no vertex of $\{x_i, \bar{x}_i\}$ lies between $y_i^L$ and $L$, or between $R$ and $y_i^R$, so the proof of Lemma 2(2) holds verbatim for the entire interleaved block!)
- For every $j \in \{1, \dots, m\}$, $\alpha$ sets at least one literal of $C_j$ to $\mathrm{T}$ (in $A_{\mathrm{T}}$, strictly before $c_j^L$) and at least one literal of $C_j$ to $\mathrm{F}$ (in $A_{\mathrm{F}}$, strictly after $c_j^R$). Again no literal lies between $c_j^L$ and $L$ or between $R$ and $c_j^R$, so by Lemma 2(2), $c_j^L, h_{c,j}^L, h_{c,j}^R, c_j^R$ all satisfy $\operatorname{left}_< \ge 1$ and $\operatorname{right}_< \ge 2$.

Orienting every edge from left to right gives a valid $(1, 2)$-bounded acyclic orientation of $G_\Phi$ with unique source $s$ and unique sink $t$.

**($\Leftarrow$) Soundness.** Conversely, let $<$ be any valid ordering of $V$ with $s$ first, $t$ last, and $\operatorname{left}_<(v) \ge 1, \operatorname{right}_<(v) \ge 2$ for all $v \in V \setminus \{s, t\}$.
1. By Lemma 1 on $\operatorname{arc}(L \prec R)$, we have $L < h_0 < R$.
2. For each variable $i \in \{1, \dots, n\}$, Lemma 2(1) applied to $\operatorname{Split}(\{x_i, \bar{x}_i\}; L, R)$ implies that at least one of $\{x_i, \bar{x}_i\}$ lies strictly before $L$, and at least one lies strictly after $R$. Since $L < R$ and $|\{x_i, \bar{x}_i\}| = 2$, **exactly one** of $\{x_i, \bar{x}_i\}$ satisfies $\ell < L$, and the other satisfies $\ell > R$.
3. Define a truth assignment $\alpha : \{x_1, \dots, x_n\} \to \{\mathrm{T}, \mathrm{F}\}$ by setting $\alpha(x_i) := \mathrm{T}$ if $x_i < L$, and $\alpha(x_i) := \mathrm{F}$ otherwise (i.e., if $x_i > R$, which by step 2 holds iff $\bar{x}_i < L$). Thus, for **every** literal $\ell \in \mathcal{L}$:
   $$\alpha(\ell) = \mathrm{T} \iff \ell < L, \qquad \alpha(\ell) = \mathrm{F} \iff \ell > R.$$
4. For each clause $j \in \{1, \dots, m\}$, Lemma 2(1) applied to $\operatorname{Split}(C_j; L, R)$ guarantees the existence of literals $\ell_1, \ell_2 \in C_j$ with $\ell_1 < L$ and $R < \ell_2$. By step 3, $\alpha(\ell_1) = \mathrm{T}$ and $\alpha(\ell_2) = \mathrm{F}$. Thus $\alpha$ is a satisfying `NAE-3-SAT` assignment for $\Phi$.

**Result for $(k, \ell) = (2, 1)$.** Reversing every arc in an acyclic orientation swaps $\varrho$ and $\delta$ and swaps the roles of $s$ and $t$. Hence $(G, s, t, 1, 2)$ is a YES-instance iff $(G, t, s, 2, 1)$ is a YES-instance, proving $\mathsf{NP}$-completeness for $(k, \ell) = (2, 1)$ as well. $\square$

---

## 4. Proofs of Corollaries 1 and 2

**Proof of Corollary 1.** The case $(k, \ell) = (1, 1)$ is classical (`st`-numbering: YES iff $G + st$ is biconnected). For any fixed $(k, \ell) \in \mathbb{Z}_{\ge 1}^2$ with $(k, \ell) \ne (1, 1)$:
- If $k \ge 1$ and $\ell \ge 2$, reduce from $(1, 2)$ by taking any connected loopless multigraph $(G, s, t)$ and adding $(k - 1)$ parallel edges $sv$ and $(\ell - 2)$ parallel edges $vt$ for every $v \in V \setminus \{s, t\}$. In every ordering with $s$ first and $t$ last, $\operatorname{left}'_<(v) = \operatorname{left}_<(v) + (k - 1)$ and $\operatorname{right}'_<(v) = \operatorname{right}_<(v) + (\ell - 2)$, so $\operatorname{left}'_<(v) \ge k \land \operatorname{right}'_<(v) \ge \ell$ iff $\operatorname{left}_<(v) \ge 1 \land \operatorname{right}_<(v) \ge 2$. Since $k, \ell$ are fixed constants, the blowup is linear ($O(|V|)$ added edges).
- If $k \ge 2$ and $\ell = 1$, reduce from $(2, 1)$ on $(G, s, t)$ by adding $(k - 2)$ parallel edges $sv$ for every $v \in V \setminus \{s, t\}$.

(Since $G$ is connected and $s, t$ remain unique source/sink by $\varrho'(v) \ge k \ge 1$ and $\delta'(v) \ge \ell \ge 1$, equivalence with Problem 1 holds exactly.) $\square$

**Proof of Corollary 2.** Take the multigraph $G_\Phi$ from the proof of Main Theorem 1 (which has maximum edge multiplicity $2$). First, replace every edge $e = uv$ with $u, v \in V \setminus \{t\}$ by a path $u - w_e - v$ through a fresh vertex $w_e$ and add a single edge $w_e t$. In any ordering with $s$ first and $t$ last, $w_e$ has degree $3$ (neighbors $u, v, t$): since $t$ is last, $\operatorname{right}_<(w_e) \ge 2$ forces $w_e < \max(u, v)$, and $\operatorname{left}_<(w_e) \ge 1$ forces $\min(u, v) < w_e$. Thus $\min(u, v) < w_e < \max(u, v)$, so the contribution of $u - w_e - v$ to $\operatorname{left}_<$ and $\operatorname{right}_<$ at both $u$ and $v$ is *identical* to the original edge $uv$! (Conversely, inserting each $w_e$ immediately between $u$ and $v$ preserves all degrees.) Now the only remaining parallel edges are pairs of multiplicity $2$ incident to $t$ (connecting $t$ to $L, R$, and each $\ell \in \mathcal{L}$). Replace $t$ by two vertices $t_1, t_2$ placed last in the order, splitting each double edge $vt$ into $vt_1$ and $vt_2$, and routing every single edge $vt$ to $t_1$. The resulting graph is **simple**, connected, has size $O(n + m)$, and admits an ordering with $s$ first, $\{t_1, t_2\}$ last, $\operatorname{left}_<(v) \ge 1$, and $\operatorname{right}_<(v) \ge 2$ for all $v \in V \setminus \{s, t_1, t_2\}$ iff $G_\Phi$ is a YES-instance of $(1, 2)$, i.e., iff $\Phi \in \text{NAE-3-SAT}$. $\square$

---

## 5. Honest Scope Exclusions

- On **simple** graphs with a **single** fixed sink $t$ and $n \ge 3$, Problem 1 with $(k, \ell) = (1, 2)$ is trivially NO for every input (the vertex immediately preceding $t$ has at most $1$ neighbor to its right). Like Theorem 10 of `arXiv:1806.03426v1`, Problem 1 is posed on loopless multigraphs, and Corollary 2 gives the exact simple-graph $(s, t_1, t_2)$ counterpart (analogous to Problem 3 of `arXiv:1806.03426v1`).
- This proof does **not** settle `Open Problem 2` ($f(v) + g(v) \le 2$), `Open Problem 3` ($f(v) + g(v) \le 3$ without fixed source/sink), or `Open Problem 4` ($f(v)g(v) \le 1$) of `EGRES TR-18-07`.
