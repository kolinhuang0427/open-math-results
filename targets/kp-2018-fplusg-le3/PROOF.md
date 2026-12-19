# NP-Completeness of Degree-Constrained Acyclic Orientations with $f(v) + g(v) \le 3$ (EGRES TR-18-07 Open Problem 3)

**Target:** `targets/kp-2018-fplusg-le3/`  
**Primary Source:** Zoltán Király and Dömötör Pálvölgyi, *"Acyclic orientations with degree constraints"*, `arXiv:1806.03426v1` / `EGRES TR-18-07` (June 2018), p. 2 (Problem 2) and p. 7 (**Open Problem 3**):
> *"Open Problem 3. Is Problem 2 in $\mathsf{P}$ for the special case $f(v) + g(v) \le 3$ for all $v \in V$?"*

*(Self-contained companion to `targets/kiraly-2009-12-acyclic-orient/`: removes the fixed source/sink assumption entirely and proves hardness on **simple** connected graphs as well.)*

---

## 1. Exact Problem Statement and Main Theorem

Given a finite connected loopless undirected (multi)graph $G = (V, E)$ and functions $f, g : V \to \mathbb{Z}_{\ge 0}$ satisfying $f(v) + g(v) \le d(v)$ for every $v \in V$, **Problem 2** asks whether $G$ admits an acyclic orientation with $\varrho(v) \ge f(v)$ and $\delta(v) \ge g(v)$ for all $v \in V$ — equivalently, a strict total order $<$ on $V$ such that for every $v \in V$, at least $f(v)$ incident edges go to vertices $u < v$ ($\operatorname{left}_<(v) \ge f(v)$) and at least $g(v)$ incident edges go to vertices $w > v$ ($\operatorname{right}_<(v) \ge g(v)$).

**Theorem 1.** *Problem 2 is $\mathsf{NP}$-complete even when:*
1. *(Multigraph version)* $G$ is connected, loopless, of maximum edge multiplicity $2$, $f(v) + g(v) \le 3$ for all $v \in V$, and $(f(v), g(v)) \in \{(0, 0), (1, 2)\}$ for all $v \in V$ (with only two vertices having $(0, 0)$);
2. *(Simple-graph version)* $G$ is **simple** and connected, $f(v) + g(v) \le 3$ for all $v \in V$, and $(f(v), g(v)) \in \{(0, 0), (1, 1), (1, 2)\}$ for all $v \in V$.

*(We do NOT assume any fixed source or sink: $s$ and $t$ may appear anywhere in the ordering.)*

---

## 2. Reduction from `NAE-3-SAT`

### Lemma 1 (Unconditional Arrow Gadget $\operatorname{arc}(a \prec b)$)
*Let $a, b \in V$ be distinct vertices, and add a fresh vertex $h$ with $(f(h), g(h)) = (1, 2)$, connected to $a$ by $1$ edge and to $b$ by $2$ parallel edges ($\deg(h) = 3$). Then in every valid ordering $<$ of $G$ (with no assumption on $a, b$, or any other vertex), we have $a < h < b$. Moreover, $h$ contributes $1$ to $\operatorname{right}_<(a)$, $2$ to $\operatorname{left}_<(b)$, and $0$ to $\operatorname{right}_<(b)$.*

*Proof.* Identical to the degree-$3$ check: if $b < h$, then $\operatorname{right}_<(h) \le 1 < 2$, impossible; hence $h < b$, so both edges $hb$ go right, forcing $\operatorname{left}_<(h) \ge 1$ to be supplied by $a < h$. $\square$

### Lemma 2 (Anchor-Free Splitter/Clause Gadget $\operatorname{Split}_2(S; L, R, t)$)
*Let $L, R, t \in V$ be distinct vertices and $S \subseteq V \setminus \{L, R, t\}$ be nonempty. Define $\operatorname{Split}_2(S; L, R, t)$ by adding six fresh vertices $u^L, h^L, q^L, u^R, h^R, q^R$, all with $(f, g) = (1, 2)$, and edges:*
- *$\operatorname{arc}(u^L \prec L)$ (via $h^L$), $\operatorname{arc}(u^L \prec t)$ (via $q^L$), and $1$ edge $u^L w$ for each $w \in S$;*
- *$\operatorname{arc}(R \prec u^R)$ (via $h^R$), $\operatorname{arc}(u^R \prec t)$ (via $q^R$), and $1$ edge $u^R w$ for each $w \in S$.*

*Then:*
1. *(Soundness — independent of where $t$ is placed.) In every valid ordering $<$, there exists $w_1 \in S$ with $w_1 < L$ and there exists $w_2 \in S$ with $R < w_2$.*
2. *(Completeness.) Given any ordering of $V \setminus \{u^L, h^L, q^L, u^R, h^R, q^R\}$ with $t$ last, some $w_1 \in S$ before $L$, and some $w_2 \in S$ after $R$, placing $u^L < h^L$ immediately before $L$, $h^R < u^R$ immediately after $R$, and $q^L, q^R$ immediately before $t$ satisfies $(f, g) = (1, 2)$ on all six fresh vertices.*

*Proof.*
1. By Lemma 1, $u^L < h^L < L$, $u^L < q^L < t$, $R < h^R < u^R$, and $u^R < q^R < t$.
   - The edges incident to $u^L$ are $u^L h^L$, $u^L q^L$, and $\{u^L w : w \in S\}$. Both $h^L$ and $q^L$ lie strictly right of $u^L$, so $\operatorname{left}_<(u^L) \ge 1$ forces some $w_1 \in S$ with $w_1 < u^L < L$.
   - The edges incident to $u^R$ are $2\times h^R u^R$, $u^R q^R$, and $\{u^R w : w \in S\}$. Both parallel edges $h^R u^R$ lie strictly left of $u^R$, and $q^R$ contributes only $1$ right edge; hence $\operatorname{right}_<(u^R) \ge 2$ forces some $w_2 \in S$ with $R < u^R < w_2$.
2. With $t$ last, $w_1 < u^L < h^L < L$, $R < h^R < u^R < w_2$, and $u^L, u^R < q^L, q^R < t$ (with no vertex of $S$ between $u^L$ and $L$, or between $R$ and $u^R$):
   - $h^L, h^R, q^L, q^R$ each satisfy Lemma 1 ($\operatorname{left} = 1, \operatorname{right} = 2$);
   - $\operatorname{left}_<(u^L) \ge 1$ (from $w_1$) and $\operatorname{right}_<(u^L) \ge 2$ (from $h^L, q^L$);
   - $\operatorname{left}_<(u^R) \ge 2 \ge 1$ (from $2\times h^R$) and $\operatorname{right}_<(u^R) \ge 2$ (from $w_2, q^R$). $\square$

### Proof of Theorem 1
Membership in $\mathsf{NP}$ is immediate. For Part (1), given an instance $\Phi$ of `NAE-3-SAT` ($n \ge 1$ variables, $m \ge 1$ clauses, each $C_j$ consisting of $3$ distinct literals), construct $(G_\Phi, f, g)$:
- Vertices $s, t$ with $(f, g) = (0, 0)$; vertices $L, R$ and literals $\mathcal{L} = \{x_1, \bar{x}_1, \dots, x_n, \bar{x}_n\}$ with $(f, g) = (1, 2)$, each connected to $s$ by $1$ edge and to $t$ by $2$ parallel edges.
- Wall arrow $\operatorname{arc}(L \prec R)$ (fresh $h_0$ with $(1, 2)$).
- Variable splitters $\operatorname{Split}_2(\{x_i, \bar{x}_i\}; L, R, t)$ for $i = 1, \dots, n$.
- Clause checkers $\operatorname{Split}_2(C_j; L, R, t)$ for $j = 1, \dots, m$.

Size: $|V| = 8n + 6m + 5$, $|E| = 22n + 18m + 9$. The graph is connected, loopless, has maximum edge multiplicity $2$, satisfies $f(v) + g(v) \le d(v)$ everywhere (check: $d(s) = 2n+2 \ge 0$, $d(t) = 4n+4+4(n+m) \ge 0$, $d(L) = 3 + 1 + 2(n+m) \ge 3$, $d(R) = 3 + 2 + (n+m) \ge 3$, $d(\ell) \ge 3$, $d(h^\bullet) = d(q^\bullet) = 3$, $d(y_i^L) = 4 \ge 3$, $d(y_i^R) = 5 \ge 3$, $d(c_j^L) = 5 \ge 3$, $d(c_j^R) = 6 \ge 3$), and satisfies $f(v) + g(v) \le 3$ for all $v \in V$.

- **($\Rightarrow$) Completeness:** For a satisfying `NAE-3-SAT` assignment $\alpha$, place:
  $$s,\ A_{\mathrm{T}},\ \big(y_i^L, h_{y,i}^L\big)_i,\ \big(c_j^L, h_{c,j}^L\big)_j,\ L,\ h_0,\ R,\ \big(h_{y,i}^R, y_i^R\big)_i,\ \big(h_{c,j}^R, c_j^R\big)_j,\ A_{\mathrm{F}},\ \big(\text{all } q^\bullet\big),\ t.$$
  Since $s$ is first, $t$ is last, and all $q^\bullet$ sit between $A_{\mathrm{F}}$ and $t$, every vertex satisfies $\operatorname{left}_<(v) \ge f(v)$ and $\operatorname{right}_<(v) \ge g(v)$ by Lemma 1 and Lemma 2(2).
- **($\Leftarrow$) Soundness:** For any valid ordering $<$ (with no restriction on $s$ or $t$), Lemma 1 gives $L < h_0 < R$. By Lemma 2(1) on each $\operatorname{Split}_2(\{x_i, \bar{x}_i\}; L, R, t)$, exactly one of $x_i, \bar{x}_i$ precedes $L$ and the other succeeds $R$. Defining $\alpha(x_i) = \mathrm{T} \iff x_i < L$ gives $\alpha(\ell) = \mathrm{T} \iff \ell < L$ and $\alpha(\ell) = \mathrm{F} \iff \ell > R$ for every $\ell \in \mathcal{L}$. By Lemma 2(1) on each $\operatorname{Split}_2(C_j; L, R, t)$, every clause $C_j$ contains one literal $< L$ ($\mathrm{T}$) and one literal $> R$ ($\mathrm{F}$).

For **Part (2) (simple graphs)**: subdivide every edge $e = uv$ of $G_\Phi$ by introducing a fresh degree-$2$ vertex $w_e$ with $(f(w_e), g(w_e)) = (1, 1)$ (so $f(w_e) + g(w_e) = 2 \le 3$ and $f(w_e) + g(w_e) = d(w_e)$). In every valid ordering, $w_e$ satisfies $\operatorname{left}_<(w_e) \ge 1$ and $\operatorname{right}_<(w_e) \ge 1$, which holds iff $\min(u, v) < w_e < \max(u, v)$; thus the subdivision eliminates all parallel edges while preserving $\operatorname{left}_<$ and $\operatorname{right}_<$ at every original vertex identically, keeping the graph simple, connected, and polynomial-sized ($|V'| = |V| + |E| = 30n + 24m + 14$, $|E'| = 2|E| = 44n + 36m + 18$). $\square$

---

## 3. Honest Scope Exclusions

- Does **not** resolve `Open Problem 2` ($f(v) + g(v) \le 2$ for all $v \in V$) or `Open Problem 4` ($f(v)g(v) \le 1$ for all $v \in V$) of `EGRES TR-18-07`.
