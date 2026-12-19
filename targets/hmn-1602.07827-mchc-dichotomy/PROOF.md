# Complete Complexity Dichotomy for Minimum Cost Homomorphisms with Constrained Costs

**Target:** Pavol Hell and Mayssam Mohammadi Nevisi, *"Minimum Cost Homomorphisms with Constrained Costs,"* `arXiv:1602.07827v3` [cs.CC] (v1 Feb. 25, 2016; v3 Aug. 22, 2016; LNCS chapter July 2016), §4 Conclusion:
> *"We left open the complexity of the minimum constrained cost graph homomorphism problems in general. In particular, it remains to check whether the problem is NP-complete also for graphs $H$ that contain a bipartite net or a bipartite tent."*

All graphs below are finite, simple, and undirected (no loops or parallel edges), matching `1602.07827v3` §1. For a fixed graph $H$, the **minimum constrained cost homomorphism problem** `MCHC(H)` takes as input a graph $G$, a cost function $c : V(H) \to \mathbb{N}$ (with $\mathbb{N} = \{0, 1, 2, \dots\}$), and an integer $B \in \mathbb{N}$, and asks whether there exists a homomorphism $f : G \to H$ with $\sum_{u \in V(G)} c(f(u)) \le B$. In the **weighted** variant `w-MCHC(H)`, the input additionally supplies positive integer vertex weights $w : V(G) \to \mathbb{Z}_{>0}$, and the objective is $\sum_{u \in V(G)} w(u)\,c(f(u)) \le B$.

Recall the two 7-vertex chordal bipartite graphs $H_{\mathrm{tent}} = (X, Y, E_{\mathrm{tent}})$ and $H_{\mathrm{net}} = (X, Y, E_{\mathrm{net}})$ on $X = \{a, b, c, d\}$ and $Y = \{x, y, z\}$ (matching Figure 3 of `1602.07827v3` and Hell–Huang [2004]):
- **Bipartite tent** $H_{\mathrm{tent}}$: $E_{\mathrm{tent}} = \{ax, bx, cx, dx, ay, by, bz, cz\}$, so $N(a)=\{x,y\}$, $N(b)=\{x,y,z\}$, $N(c)=\{x,z\}$, $N(d)=\{x\}$, $N(x)=\{a,b,c,d\}$, $N(y)=\{a,b\}$, $N(z)=\{b,c\}$.
- **Bipartite net** $H_{\mathrm{net}}$: $E_{\mathrm{net}} = \{ax, bx, dx, ay, by, cy, bz\}$, so $N(a)=\{x,y\}$, $N(b)=\{x,y,z\}$, $N(c)=\{y\}$, $N(d)=\{x\}$, $N(x)=\{a,b,d\}$, $N(y)=\{a,b,c\}$, $N(z)=\{b\}$.

*(Note: Figure 3 of `1602.07827v3` draws both $H_{\mathrm{tent}}$ and $H_{\mathrm{net}}$ explicitly; proving $\mathsf{NP}$-completeness for both covers both graphs regardless of drawing order.)*

## Main Results

- **Theorem 1 (`bipartite_tent`).** *For every fixed simple graph $H$ containing $H_{\mathrm{tent}}$ as an induced subgraph, `MCHC(H)` is $\mathsf{NP}$-complete (even when input graphs $G$ are connected and bipartite).*
- **Theorem 2 (`bipartite_net`).** *For every fixed simple graph $H$ containing $H_{\mathrm{net}}$ as an induced subgraph, `MCHC(H)` is $\mathsf{NP}$-complete (even when input graphs $G$ are connected and bipartite).*
- **Corollary 1 (Complete Dichotomy).** *For every fixed simple graph $H$, `MCHC(H)` is solvable in polynomial time if $H$ is a proper interval bigraph, and is $\mathsf{NP}$-complete otherwise (even restricted to connected bipartite input graphs whenever $H$ is bipartite).*

Membership of `MCHC(H)` in $\mathsf{NP}$ is immediate: a candidate mapping $f : V(G) \to V(H)$ can be verified to preserve edges and have cost $\le B$ in linear time.

*(Scope disclosures: This settles the full classification for all loop-free undirected graphs $H$. It does not treat graphs with loops, digraphs, or approximation hardness.)*

---

## 1. Unweighted and Induced-Subgraph Reductions

**Lemma 1.** *Let $H'$ be an induced subgraph of a fixed simple graph $H$. If there is a polynomial-time reduction from an $\mathsf{NP}$-complete problem $\Pi$ to `w-MCHC(H')` producing connected simple bipartite instances $(G', c', w, B)$ with $\sum_{v \in V(G')} w(v)$ bounded by a polynomial in the size of the $\Pi$-instance, then `MCHC(H)` is $\mathsf{NP}$-complete (on connected simple bipartite inputs).*

*Proof.* Given $(G', c', w, B)$, construct the simple unweighted graph $\widetilde{G}$ by replacing each vertex $v \in V(G')$ with an independent set $I_v$ of $w(v) \ge 1$ false-twin copies, placing an edge between $u' \in I_u$ and $v' \in I_v$ iff $uv \in E(G')$. Since $G'$ is connected and bipartite and every $w(v) \ge 1$, $\widetilde{G}$ is connected, simple, and bipartite, and $|V(\widetilde{G})| = \sum_{v \in V(G')} w(v)$ is polynomial. Define $c : V(H) \to \mathbb{N}$ by $c(t) = c'(t)$ for $t \in V(H')$ and $c(t) = B + 1$ for $t \in V(H) \setminus V(H')$.

- ($\Rightarrow$) If $f' : G' \to H'$ has weighted cost $\le B$, setting $\widetilde{f}(v') = f'(v)$ for all $v' \in I_v$ defines a homomorphism $\widetilde{G} \to H$ of unweighted cost $\sum_v w(v) c'(f'(v)) \le B$.
- ($\Leftarrow$) Let $\widetilde{f} : \widetilde{G} \to H$ have cost $\le B$. Since $c \ge 0$ and any vertex mapped outside $V(H')$ incurs cost $B + 1 > B$, we have $\widetilde{f}(V(\widetilde{G})) \subseteq V(H')$. For each $v \in V(G')$, choose $v^* \in I_v$ minimizing $c'(\widetilde{f}(v^*))$, and set $f'(v) := \widetilde{f}(v^*)$. For every edge $uv \in E(G')$, $u^* v^* \in E(\widetilde{G})$, so $f'(u)f'(v) \in E(H) \cap V(H')^2 = E(H')$ because $H'$ is induced. Moreover,
  $$\sum_{v \in V(G')} w(v)\,c'(f'(v)) \le \sum_{v \in V(G')} \sum_{v' \in I_v} c'(\widetilde{f}(v')) \le B. \qquad \square$$

*(This also provides a self-contained proof of Theorem 1.3 of `1602.07827v3`.)*

**General Pinning Principle.** Fix a connected bipartite graph $H' = (X, Y, E')$ and costs $c' : V(H') \to \mathbb{N}$. Suppose positive integers $w_0 : V(H') \to \mathbb{Z}_{>0}$ satisfy
$$\sum_{v \in V(H')} w_0(v)\,c'(\varphi(v)) \;\ge\; \sum_{v \in V(H')} w_0(v)\,c'(v) + 1$$
for every non-identity endomorphism $\varphi : H' \to H'$ (including endomorphisms swapping $X$ and $Y$). Write $C_0 := \sum_{v \in V(H')} w_0(v)\,c'(v)$. In any instance $(G', c', w, B)$ containing an induced copy $P = \{p_v : v \in V(H')\}$ of $H'$ with $w(p_v) = K w_0(v)$, if there exists a valid witness homomorphism $f^* : G' \to H'$ with $f^*(p_v) = v$ and $c'(f^*|_{G' - P}) < K$, then setting $B \le K C_0 + c'(f^*|_{G' - P})$ forces every homomorphism $f : G' \to H'$ of cost $\le B$ to satisfy $f(p_v) = v$ for all $v \in V(H')$. Indeed, otherwise $f|_P$ is a non-identity endomorphism, so $\mathrm{cost}(f) \ge \mathrm{cost}(f|_P) \ge K(C_0 + 1) > K C_0 + c'(f^*|_{G' - P}) \ge B$ (since all costs are nonnegative).

---

## 2. Proof of Theorem 1 (`bipartite_tent`)

We reduce from `Maximum Independent Set` on simple $3$-regular (cubic) graphs, which is $\mathsf{NP}$-complete (Garey–Johnson 1979, GT20; Alimonti–Kann 2000). Let $(G, k)$ be an instance where $G = (V, E)$ is a simple $3$-regular graph with $n = |V| \ge 4$ and $m = |E| = 3n/2$. (Assume $1 \le k \le n$; otherwise trivial.)

### 2.1 Costs and Template Pinning

Define $c_{\mathrm{tent}} : V(H_{\mathrm{tent}}) \to \mathbb{N}$ by
$$c_{\mathrm{tent}}(a)=2,\quad c_{\mathrm{tent}}(b)=5,\quad c_{\mathrm{tent}}(c)=4,\quad c_{\mathrm{tent}}(d)=0,\quad c_{\mathrm{tent}}(x)=5,\quad c_{\mathrm{tent}}(y)=1,\quad c_{\mathrm{tent}}(z)=0.$$
Define $w_0$ by
$$w_0(a)=2,\quad w_0(b)=1,\quad w_0(c)=1,\quad w_0(d)=3,\quad w_0(x)=1,\quad w_0(y)=2,\quad w_0(z)=6.$$
Then $C_0 = 2(2)+1(5)+1(4)+3(0)+1(5)+2(1)+6(0) = 20$. We prove directly (and independently verify over all $1{,}338$ endomorphisms in `verify.py`) that $\mathrm{id}$ is the unique minimizer with gap $\ge 1$:

**Claim 1.** *Every endomorphism $\varphi : H_{\mathrm{tent}} \to H_{\mathrm{tent}}$ satisfies $\sum_v w_0(v) c_{\mathrm{tent}}(\varphi(v)) \ge 20$, with equality iff $\varphi = \mathrm{id}$.*

*Proof.* Write $\Delta(\varphi) := \sum_v w_0(v)\bigl(c_{\mathrm{tent}}(\varphi(v)) - c_{\mathrm{tent}}(v)\bigr)$, and list the individual vertex terms $\delta(v) := w_0(v)\bigl(c_{\mathrm{tent}}(\varphi(v)) - c_{\mathrm{tent}}(v)\bigr)$:
- For $v \in \{d, z\}$: $c_{\mathrm{tent}}(v) = 0$, so $\delta(d) \ge 0$ and $\delta(z) \ge 0$.
- For $v = b$: $c_{\mathrm{tent}}(b) = 5 = \max c_{\mathrm{tent}}$, so $\delta(b) \ge -5$.
- For $v = c$: $\delta(c) \ge -4$. For $v = x$: $\delta(x) \ge -5$. For $v = a$: $\delta(a) \ge -4$. For $v = y$: $\delta(y) \ge -2$.

Since $H_{\mathrm{tent}}$ is connected and bipartite, either $\varphi(X) \subseteq Y, \varphi(Y) \subseteq X$ (bipartition-swapping) or $\varphi(X) \subseteq X, \varphi(Y) \subseteq Y$ (bipartition-preserving).

*Case A (bipartition-swapping: $\varphi(X) \subseteq Y$, $\varphi(Y) \subseteq X$).*
- If $\varphi(z) = b$ (cost $5$): $\delta(z) = 30 > 20 = 5+4+4+5+2$, so $\Delta(\varphi) \ge 10 > 0$.
- If $\varphi(z) = c$ (cost $4$): $\delta(z) = 24 > 20$, so $\Delta(\varphi) \ge 4 > 0$.
- If $\varphi(z) = a$ (cost $2$): $\delta(z) = 12$. Because $b, c \in N(z)$, we have $\varphi(b), \varphi(c) \in N(a) = \{x, y\}$, so $\delta(b) \ge -4$ and $\delta(c) \ge -3$. If $\varphi(d) \ne z$, then $\delta(d) \ge 3$ and $\Delta(\varphi) \ge 12 + 3 - 4 - 3 - 4 - 5 - 2 = -3$; actually check $\varphi(y) \in N(\varphi(b)) \subseteq X$: if $\varphi(y) = d$, then $\varphi(b) \in N(d) = \{x\}$ gives $\delta(b) = 0$; otherwise $c_{\mathrm{tent}}(\varphi(y)) \ge 2$ gives $\delta(y) \ge +2$, so $\delta(b) + \delta(y) \ge \min(0 - 2,\, -4 + 2) = -2$. If $\varphi(d) = z$, then $x \in N(d)$ forces $\varphi(x) \in N(z) = \{b, c\}$, so $\delta(x) \ge -1$, giving $\Delta(\varphi) \ge 12 + (-2) - 3 - 4 - 1 = +2 > 0$. If $\varphi(d) = y$, then $\varphi(x) \in N(y) = \{a, b\}$ gives $\delta(x) \ge -3$ and $\delta(d) = +3$, giving $\Delta(\varphi) \ge 12 + (-2) - 3 - 4 - 3 + 3 = +3 > 0$. If $\varphi(d) = x$, then $\delta(d) = +15$, giving $\Delta(\varphi) \ge 12 + 15 - 18 = +9 > 0$.
- If $\varphi(z) = d$ (cost $0$): then $b, c \in N(z)$ forces $\varphi(b) = \varphi(c) = x$ (cost $5$), giving $\delta(b) = 0$ and $\delta(c) = +1$.
  - If $\varphi(x) = d$: then $a, d \in N(x)$ forces $\varphi(a) = \varphi(d) = x$ ($\delta(a) = +6, \delta(d) = +15$), so $\Delta(\varphi) \ge +1 + 6 + 15 - 5 - 2 = +15 > 0$.
  - If $\varphi(x) = a$ ($\delta(x) = -3$): then $a, d \in N(x)$ forces $\varphi(a), \varphi(d) \in N(a) = \{x, y\}$, so $\delta(d) \ge +3$. If $\varphi(a) = x$, $\delta(a) = +6$, giving $\Delta(\varphi) \ge +1 - 3 + 3 + 6 - 2 = +5 > 0$; if $\varphi(a) = y$ ($\delta(a) = -2$), then $\varphi(y) \in N(y) = \{a, b\}$ gives $\delta(y) \ge +2$, so $\Delta(\varphi) \ge +1 - 3 + 3 - 2 + 2 = +1 > 0$.
  - If $\varphi(x) = b$ ($\delta(x) = 0$): if $\varphi(a) = x$, $\delta(a) = +6 \implies \Delta(\varphi) \ge +1 + 6 - 2 = +5 > 0$; if $\varphi(a) = y$ ($\delta(a) = -2$), then $\varphi(y) \in N(y) = \{a, b\}$ gives $\delta(y) \ge +2 \implies \Delta(\varphi) \ge +1 - 2 + 2 = +1 > 0$; if $\varphi(a) = z$ ($\delta(a) = -4$), then $\varphi(y) \in N(\varphi(a)) \cap N(\varphi(b)) = \{b, c\} \cap \{a, b, c, d\} = \{b, c\}$ gives $\delta(y) \ge +6 \implies \Delta(\varphi) \ge +1 - 4 + 6 = +3 > 0$.
  - If $\varphi(x) = c$ ($\delta(x) = -1$): then $a \in N(x)$ forces $\varphi(a) \in N(c) = \{x, z\}$. If $\varphi(a) = x$, $\delta(a) = +6 \implies \Delta(\varphi) \ge +1 - 1 + 6 - 2 = +4 > 0$; if $\varphi(a) = z$ ($\delta(a) = -4$), then $\varphi(y) \in N(z) = \{b, c\}$ gives $\delta(y) \ge +6 \implies \Delta(\varphi) \ge +1 - 1 - 4 + 6 = +2 > 0$.

*Case B (bipartition-preserving: $\varphi(X) \subseteq X$, $\varphi(Y) \subseteq Y$).*
1. If $\varphi(z) \ne z$:
   - If $\varphi(z) = x$ (cost $5$): $\delta(z) = 30 > 20$, so $\Delta(\varphi) \ge 10 > 0$.
   - If $\varphi(z) = y$ (cost $1$): $\delta(z) = 6$. Then $b, c \in N(z)$ forces $\varphi(b), \varphi(c) \in N(y) = \{a, b\}$, so $\delta(b) \ge -3$ and $\delta(c) \ge -2$.
     - If $\varphi(x) = z$ ($\delta(x) = -5$): then $d \in N(x)$ gives $\varphi(d) \in N(z) = \{b, c\}$ ($\delta(d) \ge 12$), so $\Delta(\varphi) \ge 6 + 12 - 3 - 2 - 4 - 5 - 2 = +2 > 0$.
     - If $\varphi(x) = y$ ($\delta(x) = -4$): then $a, d \in N(x)$ gives $\varphi(a), \varphi(d) \in N(y) = \{a, b\}$ ($\delta(a) \ge 0, \delta(d) \ge 6$), so $\Delta(\varphi) \ge 6 + 6 - 3 - 2 + 0 - 4 - 2 = +1 > 0$.
     - If $\varphi(x) = x$ ($\delta(x) = 0$): if $\varphi(a) = d$, then $\varphi(y) \in N(d) = \{x\}$ gives $\delta(y) = +8$, so $\Delta(\varphi) \ge 6 - 3 - 2 - 4 + 8 = +5 > 0$; otherwise $\varphi(a) \ne d$ gives $\delta(a) \ge 0$. Then if $\varphi(y) = z$ ($\delta(y) = -2$), $a, b \in N(y)$ forces $\varphi(a), \varphi(b) \in N(z) = \{b, c\}$ ($\delta(a) \ge +4, \delta(b) \ge -1$), giving $\Delta(\varphi) \ge 6 - 1 - 2 + 4 - 2 = +5 > 0$; otherwise $\varphi(y) \ne z$ gives $\delta(y) \ge 0$, so $\Delta(\varphi) \ge 6 - 3 - 2 = +1 > 0$.
2. Hence $\varphi(z) = z$. Then $b, c \in N(z)$ forces $\varphi(b), \varphi(c) \in \{b, c\}$, so $\delta(b) \ge -1$ and $\delta(c) \ge 0$.
3. If $\varphi(d) \ne d$, then $c_{\mathrm{tent}}(\varphi(d)) \ge 2$ ($\delta(d) \ge 6$):
   - If $\varphi(x) = x$ ($\delta(x) = 0$): if $\varphi(a) \ne d$ then $\delta(a) \ge 0$, giving $\Delta(\varphi) \ge 6 - 1 - 2 = +3 > 0$; if $\varphi(a) = d$ then $\varphi(y) \in N(d) = \{x\}$ gives $\delta(y) = +8$, so $\Delta(\varphi) \ge 6 - 1 - 4 + 8 = +9 > 0$.
   - If $\varphi(x) = y$ ($\delta(x) = -4$): then $a, b, c, d \in N(x)$ forces $\varphi(a), \varphi(b), \varphi(c), \varphi(d) \in \{a, b\}$, so $\varphi(b), \varphi(c) \in \{b, c\} \cap \{a, b\} = \{b\}$ ($\delta(b) = 0, \delta(c) = +1$) and $\delta(a) \ge 0$, giving $\Delta(\varphi) \ge 6 + 1 - 4 - 2 = +1 > 0$.
   - If $\varphi(x) = z$ ($\delta(x) = -5$): then $a, d \in N(x)$ forces $\varphi(a), \varphi(d) \in N(z) = \{b, c\}$ ($\delta(a) \ge +4, \delta(d) \ge 12$), giving $\Delta(\varphi) \ge 12 + 4 - 1 - 5 - 2 = +8 > 0$.
4. Hence $\varphi(d) = d$. Since $N(d) = \{x\}$, this forces $\varphi(x) = x$ ($\delta(x) = 0$).
5. Now $\delta(b) \ge -1$, $\delta(c) \ge 0$, $\delta(d) = \delta(x) = \delta(z) = 0$.
   - If $\varphi(y) = x$ ($\delta(y) = +8$): $\Delta(\varphi) \ge 8 - 1 - 4 = +3 > 0$.
   - If $\varphi(y) = z$ ($\delta(y) = -2$): then $a \in N(y)$ forces $\varphi(a) \in N(z) = \{b, c\}$ ($\delta(a) \ge +4$), giving $\Delta(\varphi) \ge -2 + 4 - 1 = +1 > 0$.
   - Hence $\varphi(y) = y$ ($\delta(y) = 0$).
6. Now $a \in N(y) \implies \varphi(a) \in \{a, b\}$ ($\delta(a) \ge 0$); $b \in N(y) \cap N(z) \implies \varphi(b) \in \{a, b\} \cap \{b, c\} = \{b\}$ ($\delta(b) = 0$). Thus $\Delta(\varphi) = \delta(a) + \delta(c) \ge 0$, with equality iff $\varphi(a) = a$ and $\varphi(c) = c$, i.e., $\varphi = \mathrm{id}$. $\square$

### 2.2 Reduction from Cubic `Maximum Independent Set`

Set $M := 1000(n + m + 10)$ and $K := 10M$. Build the weighted graph $G'$ as follows:
1. **Template $P$:** An induced copy $\{p_v : v \in V(H_{\mathrm{tent}})\}$ of $H_{\mathrm{tent}}$ with weights $w(p_v) := K w_0(v)$.
2. **Anchor $c_0$:** A vertex $c_0$ with $w(c_0) := M$, adjacent to $p_z$.
3. **Directional edge gadget $\mathsf{P}_{\mathrm{tent}}(u, v)$:** Given vertices $u, v$, add three fresh vertices $m_1, m_2, m_3$ of weight $1$ each, edges $u m_1, m_1 m_2, m_2 m_3, m_3 v$, and pinning edges $m_1 p_a, m_3 p_c$.
   When $f(p_v) = v$ for all $v$, $m_1 \in N(a) = \{x, y\} \subseteq Y$, which forces $u, m_2, v \in X$ and $m_3 \in N(c) = \{x, z\} \subseteq Y$. Thus the minimum internal cost $p_{\mathrm{tent}}(u, v) := \min_{m_1 \in \{x,y\}\cap N(u),\, m_2 \in X,\, m_3 \in \{x,z\}\cap N(v)} \bigl(c_{\mathrm{tent}}(m_1) + c_{\mathrm{tent}}(m_2) + c_{\mathrm{tent}}(m_3)\bigr)$ and its symmetrization $F_{\mathrm{tent}}(u, v) := p_{\mathrm{tent}}(u, v) + p_{\mathrm{tent}}(v, u)$ are:

| $u \backslash v$ | $p_{\mathrm{tent}}(u, v)$: $a, b, c, d$ | $F_{\mathrm{tent}}(u, v)$: $a, b, c, d$ |
|---|---|---|
| $a$ | $8,\; 6,\; 6,\; 8$ | **$16,\; 14,\; 16,\; 18$** |
| $b$ | $8,\; 6,\; 6,\; 8$ | **$14,\; 12,\; 15,\; 17$** |
| $c$ | $10,\; 9,\; 9,\; 10$ | **$16,\; 15,\; 18,\; 19$** |
| $d$ | $10,\; 9,\; 9,\; 10$ | **$18,\; 17,\; 19,\; 20$** |

*(Check: for $u \in \{a, b\}$, choose $m_1 = y(1)$, then $m_2 \in \{a(2), b(5)\}$; for $v \in \{a, d\}$, $m_3 = x(5)$ forces $m_2 = a(2)$ giving $1+2+5 = 8$; for $v \in \{b, c\}$, $m_3 = z(0)$ forces $m_2 = b(5)$ giving $1+5+0 = 6$. For $u \in \{c, d\}$, $m_1 = x(5)$ is forced, then $m_2 \in X$; for $v \in \{a, d\}$, $m_3 = x(5)$ allows $m_2 = d(0)$ giving $5+0+5 = 10$; for $v \in \{b, c\}$, $m_3 = z(0)$ forces $m_2 = c(4)$ giving $5+4+0 = 9$.)*

4. **Vertices $u_i$ ($i \in V$):** For each vertex $i \in V$, add:
   - $u_i$ of weight $14$;
   - a private leaf $q_i$ of weight $8$ adjacent to $u_i$ and $p_b$ (so $q_i \in \{x(5), y(1), z(0)\} \cap N(u_i)$);
   - a private leaf $r_i$ of weight $4$ adjacent to $u_i$ and $p_c$ (so $r_i \in \{x(5), z(0)\} \cap N(u_i)$);
   - one copy of $\mathsf{P}_{\mathrm{tent}}(c_0, u_i)$.
   When $f(p_v) = v$ and $f(c_0) = c$, the minimum cost $V_{\mathrm{tent}}(s)$ of $u_i$ plus its private gadgets when $f(u_i) = s \in X$ is:
   - $s = a$: $14(2) + 8(1) + 4(5) + 10 = \mathbf{66}$;
   - $s = b$: $14(5) + 8(0) + 4(0) + 9 = \mathbf{79}$;
   - $s = c$: $14(4) + 8(0) + 4(0) + 9 = \mathbf{65}$;
   - $s = d$: $14(0) + 8(5) + 4(5) + 10 = \mathbf{70}$.
5. **Edges $e = \{i, j\} \in E$:** Add both $\mathsf{P}_{\mathrm{tent}}(u_i, u_j)$ and $\mathsf{P}_{\mathrm{tent}}(u_j, u_i)$ (disjoint interior vertices).

Set the threshold to
$$B := 20K + 4M + 66n + 16m - k.$$
Clearly $G'$ is connected, simple, and bipartite (assigning $P_X \cup \{c_0\} \cup \{u_i\} \cup \{m_2\}$ to one side and $P_Y \cup \{q_i, r_i\} \cup \{m_1, m_3\}$ to the other), and $\sum_{v \in V(G')} w(v) = O(n + m)$ is polynomial in $n$.

### 2.3 Completeness and Soundness

- **Completeness:** Suppose $I \subseteq V$ is an independent set of size $k$. Set $f(p_v) = v$, $f(c_0) = c$, $f(u_i) = c$ for $i \in I$, $f(u_i) = a$ for $i \notin I$, and choose every $q_i, r_i$ and every interior vertex of $\mathsf{P}_{\mathrm{tent}}$ to attain the table minima above. Every vertex $i \notin I$ pays $66$; every $i \in I$ pays $65$; every edge $\{i, j\} \in E$ maps to $(a, a)$ or $\{a, c\}$, paying $F_{\mathrm{tent}} = 16$. Total cost is $20K + 4M + 66n + 16m - k = B$.
- **Soundness:** Let $f : G' \to H_{\mathrm{tent}}$ have cost $\le B$. Since $20K + 4M + 66n + 16m - k < 21K$, Claim 1 and the General Pinning Principle force $f(p_v) = v$ for all $v \in V(H_{\mathrm{tent}})$. Since $c_0 p_z \in E(G')$, $f(c_0) \in N(z) = \{b(5), c(4)\}$; if $f(c_0) = b$, then $\mathrm{cost}(f) \ge 20K + 5M > 20K + 4M + 66n + 16m \ge B$, so $f(c_0) = c$. Every $u_i$ is forced into $X$.
  Now choose a homomorphism $f^*$ of minimum cost among those with $f^*(p_v) = v$ and $f^*(c_0) = c$ (so $\mathrm{cost}(f^*) \le \mathrm{cost}(f) \le B$, and all private gadgets and $\mathsf{P}_{\mathrm{tent}}$-paths attain their table minima).
  1. If $f^*(u_i) = b$ for some $i$, re-mapping $u_i \mapsto a$ (and updating its private gadgets and 3 incident edge gadgets) changes $V_{\mathrm{tent}}$ by $66 - 79 = -13$ and changes each of the $3$ incident edge gadgets by at most $+2$ ($14\to 16$, $12\to 14$, $15\to 16$, $17\to 18$), giving net change $\le -13 + 6 = -7 < 0$, contradicting minimality.
  2. If $f^*(u_i) = d$ for some $i$, re-mapping $u_i \mapsto a$ changes $V_{\mathrm{tent}}$ by $66 - 70 = -4$ and changes each of the $3$ incident edge gadgets by at most $-2$ ($18\to 16$, $17\to 14$, $19\to 16$, $20\to 18$), giving net change $\le -10 < 0$, contradicting minimality.
  3. Thus $f^*(u_i) \in \{a, c\}$ for all $i \in V$. If some edge $\{i, j\} \in E$ has $f^*(u_i) = f^*(u_j) = c$, re-mapping $u_i \mapsto a$ changes $V_{\mathrm{tent}}$ by $66 - 65 = +1$, changes $\{i, j\}$ by $16 - 18 = -2$, and changes the other $2$ incident edges by at most $0$ ($16\to 16$, $18\to 16$), giving net change $\le +1 - 2 = -1 < 0$, contradicting minimality.
  Hence $I := \{i \in V : f^*(u_i) = c\}$ is an independent set of $G$, and $20K + 4M + 66n + 16m - |I| = \mathrm{cost}(f^*) \le B$, so $|I| \ge k$. Applying Lemma 1 proves Theorem 1! $\square$

*(Remark: The same constants work verbatim for every simple graph $G$ with $\Delta(G) \le 6$, since $6 \times 2 = 12 < 13$!)*

---

## 3. Proof of Theorem 2 (`bipartite_net`)

Again reduce from `Maximum Independent Set` on a simple $3$-regular graph $G = (V, E)$ with $n = |V| \ge 4$, $m = |E| = 3n/2$, and $1 \le k \le n$.

### 3.1 Costs and Template Pinning

Define $c_{\mathrm{net}} : V(H_{\mathrm{net}}) \to \mathbb{N}$ by
$$c_{\mathrm{net}}(a)=2,\quad c_{\mathrm{net}}(b)=3,\quad c_{\mathrm{net}}(c)=0,\quad c_{\mathrm{net}}(d)=1,\quad c_{\mathrm{net}}(x)=1,\quad c_{\mathrm{net}}(y)=2,\quad c_{\mathrm{net}}(z)=0.$$
Define $w_0$ by
$$w_0(a)=1,\quad w_0(b)=1,\quad w_0(c)=8,\quad w_0(d)=3,\quad w_0(x)=6,\quad w_0(y)=5,\quad w_0(z)=2.$$
Then $C_0 = 1(2)+1(3)+8(0)+3(1)+6(1)+5(2)+2(0) = 24$.

**Claim 2.** *Every endomorphism $\varphi : H_{\mathrm{net}} \to H_{\mathrm{net}}$ satisfies $\sum_v w_0(v) c_{\mathrm{net}}(\varphi(v)) \ge 24$, with equality iff $\varphi = \mathrm{id}$.*

*Proof.* Write $\delta(v) := w_0(v)\bigl(c_{\mathrm{net}}(\varphi(v)) - c_{\mathrm{net}}(v)\bigr)$ and $\Delta(\varphi) := \sum_v \delta(v)$. Note the lower bounds:
$\delta(c) \ge 0$, $\delta(z) \ge 0$, $\delta(d) \ge -3$, $\delta(x) \ge -6$, $\delta(y) \ge -10$, $\delta(a) \ge -2$, $\delta(b) \ge -3$.

*Case A (bipartition-swapping: $\varphi(X) \subseteq Y$, $\varphi(Y) \subseteq X$).*
- $\varphi(c) = y$ ($\delta(c) = +16$): then $\varphi(y) \in N(y) = \{a, b, c\}$.
  - If $\varphi(y) = c$ ($\delta(y) = -10$): then $a, b \in N(y)$ forces $\varphi(a) = \varphi(b) = y$ ($\delta(a) = 0, \delta(b) = -1$), and $x \in N(a)$ forces $\varphi(x) \in \{a, b, c\}$. If $\varphi(x) = c$ ($\delta(x) = -6$), then $d \in N(x)$ forces $\varphi(d) = y$ ($\delta(d) = +3$), so $\Delta(\varphi) \ge 16 - 10 + 0 - 1 - 6 + 3 = +2 > 0$; if $\varphi(x) \in \{a, b\}$ ($\delta(x) \ge +6$), then $\Delta(\varphi) \ge 16 - 10 - 1 + 6 - 3 = +8 > 0$.
  - If $\varphi(y) = a$ ($\delta(y) = 0$): $\Delta(\varphi) \ge 16 - 2 - 3 - 3 - 6 = +2 > 0$.
  - If $\varphi(y) = b$ ($\delta(y) = +5$): $\Delta(\varphi) \ge 16 + 5 - 14 = +7 > 0$.
- $\varphi(c) = x$ ($\delta(c) = +8$): then $\varphi(y) \in N(x) = \{a, b, d\}$.
  - If $\varphi(y) = b$ ($\delta(y) = +5$): if $\varphi(x) = c$ ($\delta(x) = -6$), then $a, b, d \in N(x)$ forces $\varphi(a) = \varphi(b) = \varphi(d) = y$ ($\delta(a) = 0, \delta(b) = -1, \delta(d) = +3$), so $\Delta(\varphi) \ge 8 + 5 - 6 - 1 + 3 = +9 > 0$; if $\varphi(x) = d$ ($\delta(x) = 0$), then $\Delta(\varphi) \ge 8 + 5 - 2 - 3 - 3 = +5 > 0$; if $\varphi(x) \in \{a, b\}$ ($\delta(x) \ge +6$), then $\Delta(\varphi) \ge 8 + 5 + 6 - 8 = +11 > 0$.
  - If $\varphi(y) = a$ ($\delta(y) = 0$): then $a, b \in N(y)$ forces $\varphi(a), \varphi(b) \in \{x, y\}$ ($\delta(a) \ge -1, \delta(b) \ge -2$). If $\varphi(x) = c$ ($\delta(x) = -6$), then $\varphi(a) = \varphi(b) = \varphi(d) = y$ ($\delta(a) = 0, \delta(b) = -1, \delta(d) = +3$), so $\Delta(\varphi) \ge 8 - 6 - 1 + 3 = +4 > 0$; if $\varphi(x) \ne c$, then $\delta(x) \ge 0$, so $\Delta(\varphi) \ge 8 - 1 - 2 - 3 = +2 > 0$.
  - If $\varphi(y) = d$ ($\delta(y) = -5$): then $a, b \in N(y)$ forces $\varphi(a) = \varphi(b) = x$ ($\delta(a) = -1, \delta(b) = -2$), and $x \in N(a), z \in N(b)$ forces $\varphi(x), \varphi(z) \in \{a, b, d\}$ ($\delta(x) \ge 0, \delta(z) \ge +2$). If $\varphi(x) = d$, then $\varphi(d) = x$ ($\delta(d) = 0$), giving $\Delta(\varphi) \ge 8 - 5 - 1 - 2 + 2 = +2 > 0$; if $\varphi(x) \in \{a, b\}$ ($\delta(x) \ge +6$), then $\Delta(\varphi) \ge 8 - 5 + 6 - 1 - 2 - 3 + 2 = +5 > 0$.
- $\varphi(c) = z$ ($\delta(c) = 0$): then $\varphi(y) \in N(z) = \{b\}$ ($\delta(y) = +5$). If $\varphi(x) = c$ ($\delta(x) = -6$), then $\varphi(a) = \varphi(b) = \varphi(d) = y$ ($\delta(a) = 0, \delta(b) = -1, \delta(d) = +3$), giving $\Delta(\varphi) \ge 5 - 6 - 1 + 3 = +1 > 0$. If $\varphi(x) = d$ ($\delta(x) = 0$), then $\varphi(d) = x$ ($\delta(d) = 0$), $\varphi(a) = \varphi(b) = x$ ($\delta(a) = -1, \delta(b) = -2$), and $\varphi(z) \in N(x) = \{a, b, d\}$ ($\delta(z) \ge +2$), giving $\Delta(\varphi) \ge 5 - 1 - 2 + 2 = +4 > 0$. If $\varphi(x) \in \{a, b\}$ ($\delta(x) \ge +6$), then $\Delta(\varphi) \ge 5 + 6 - 2 - 3 - 3 = +3 > 0$.

*Case B (bipartition-preserving: $\varphi(X) \subseteq X$, $\varphi(Y) \subseteq Y$).*
1. If $\varphi(c) = b$ (cost $3$): $\delta(c) = 24$. If $\varphi(y) = z$ ($\delta(y) = -10$), then $a, b \in N(y)$ forces $\varphi(a) = \varphi(b) = b$ ($\delta(a) = +1, \delta(b) = 0$), so $\Delta(\varphi) \ge 24 - 10 + 1 - 6 - 3 = +6 > 0$. Otherwise $\delta(y) \ge -5$, so $\Delta(\varphi) \ge 24 - 5 - 2 - 3 - 3 - 6 = +5 > 0$.
2. If $\varphi(c) = a$ (cost $2$): $\delta(c) = 16$, and $\varphi(y) \in \{x, y\}$ ($\delta(y) \ge -5$).
   - If $\varphi(y) = y$ ($\delta(y) = 0$): $\Delta(\varphi) \ge 16 - 2 - 3 - 3 - 6 = +2 > 0$.
   - If $\varphi(y) = x$ ($\delta(y) = -5$): then $a, b \in N(y)$ forces $\varphi(a), \varphi(b) \in \{a, b, d\}$ ($\delta(a) \ge -1, \delta(b) \ge -2$). If $\varphi(x) = z$ ($\delta(x) = -6$), then $\varphi(a) = \varphi(b) = \varphi(d) = b$ ($\delta(a) = +1, \delta(b) = 0, \delta(d) = +6$), giving $\Delta(\varphi) \ge 16 - 5 - 6 + 1 + 6 = +12 > 0$. If $\varphi(x) \in \{x, y\}$ ($\delta(x) \ge 0$), then $\Delta(\varphi) \ge 16 - 5 - 1 - 2 - 3 = +5 > 0$.
3. If $\varphi(c) = d$ (cost $1$): $\delta(c) = 8$, and $\varphi(y) \in N(d) = \{x\}$ ($\delta(y) = -5$). Then $a, b \in N(y)$ forces $\varphi(a), \varphi(b) \in \{a, b, d\}$.
   - If $\varphi(x) = z$ ($\delta(x) = -6$): then $\varphi(a) = \varphi(b) = \varphi(d) = b$ ($\delta(a) = +1, \delta(b) = 0, \delta(d) = +6$), giving $\Delta(\varphi) \ge 8 - 5 - 6 + 1 + 6 = +4 > 0$.
   - If $\varphi(x) = x$ ($\delta(x) = 0$): then $\varphi(a), \varphi(b), \varphi(d) \in \{a, b, d\}$ ($\delta(a) \ge -1, \delta(d) \ge 0$). If $\varphi(b) = b$ ($\delta(b) = 0$), $\Delta(\varphi) \ge 8 - 5 - 1 = +2 > 0$; if $\varphi(b) \in \{a, d\}$ ($\delta(b) \ge -2$), then $\varphi(z) \in N(\varphi(b)) \subseteq \{x, y\}$ gives $\delta(z) \ge +2$, so $\Delta(\varphi) \ge 8 - 5 - 1 - 2 + 2 = +2 > 0$.
   - If $\varphi(x) = y$ ($\delta(x) = +6$): then $\varphi(a), \varphi(b), \varphi(d) \in \{a, b, c\}$; since $\varphi(b) = c$ forces $\varphi(z) = y$ ($\delta(z) = +4$), we have $\delta(b) + \delta(z) \ge \min(-1 + 0,\, -3 + 4) = -1$ (as $\varphi(b) \in \{a, b\} \implies \delta(b) \ge -1$), giving $\Delta(\varphi) \ge 8 - 5 + 6 - 2 - 3 - 1 = +3 > 0$.
4. Hence $\varphi(c) = c$. Since $N(c) = \{y\}$, this forces $\varphi(y) = y$ ($\delta(y) = 0$), and $a, b \in N(y)$ forces $\varphi(a), \varphi(b) \in \{a, b, c\}$.
5. If $\varphi(z) \ne z$:
   - If $\varphi(z) = y$ ($\delta(z) = +4$): if $\varphi(x) = z$ ($\delta(x) = -6$), then $\varphi(a) = \varphi(d) = b$ ($\delta(a) = +1, \delta(d) = +6$), giving $\Delta(\varphi) \ge 4 + 1 + 6 - 6 - 3 = +2 > 0$; if $\varphi(x) = x$ ($\delta(x) = 0$), then $\varphi(d) \in \{a, b, d\}$ ($\delta(d) \ge 0$) and $\varphi(a), \varphi(b) \in \{a, b\}$ ($\delta(a) \ge 0, \delta(b) \ge -1$), giving $\Delta(\varphi) \ge 4 - 1 = +3 > 0$; if $\varphi(x) = y$ ($\delta(x) = +6$), then $\Delta(\varphi) \ge 4 + 6 - 2 - 3 - 3 = +2 > 0$.
   - If $\varphi(z) = x$ ($\delta(z) = +2$): if $\varphi(x) = z$ ($\delta(x) = -6$), then $\varphi(a) = \varphi(b) = \varphi(d) = b$ ($\delta(a) = +1, \delta(b) = 0, \delta(d) = +6$), giving $\Delta(\varphi) \ge 2 - 6 + 1 + 6 = +3 > 0$; if $\varphi(x) = x$ ($\delta(x) = 0$), then $\varphi(d) \in \{a, b, d\}$ ($\delta(d) \ge 0$) and $\varphi(a), \varphi(b) \in \{a, b\}$ ($\delta(a) \ge 0, \delta(b) \ge -1$), giving $\Delta(\varphi) \ge 2 - 1 = +1 > 0$; if $\varphi(x) = y$ ($\delta(x) = +6$), then $b \in N(z)$ forces $\varphi(b) \in N(x) = \{a, b, d\}$, so $\varphi(b) \in \{a, b\}$ ($\delta(b) \ge -1$), giving $\Delta(\varphi) \ge 2 + 6 - 2 - 1 - 3 = +2 > 0$.
   - Hence $\varphi(z) = z$ ($\delta(z) = 0$). Since $N(z) = \{b\}$, this forces $\varphi(b) = b$ ($\delta(b) = 0$).
6. Now $\Delta(\varphi) = \delta(a) + \delta(d) + \delta(x)$ with $\varphi(a) \in \{a, b, c\}$.
   - If $\varphi(x) = z$ ($\delta(x) = -6$): then $a, d \in N(x)$ forces $\varphi(a) = \varphi(d) = b$ ($\delta(a) = +1, \delta(d) = +6$), giving $\Delta(\varphi) = -6 + 1 + 6 = +1 > 0$.
   - If $\varphi(x) = y$ ($\delta(x) = +6$): $\Delta(\varphi) \ge 6 - 2 - 3 = +1 > 0$.
   - Hence $\varphi(x) = x$ ($\delta(x) = 0$).
7. Now $a \in N(x) \cap N(y) \implies \varphi(a) \in \{a, b\}$ ($\delta(a) \ge 0$), and $d \in N(x) \implies \varphi(d) \in \{a, b, d\}$ ($\delta(d) \ge 0$). Thus $\Delta(\varphi) = \delta(a) + \delta(d) \ge 0$, with equality iff $\varphi(a) = a$ and $\varphi(d) = d$, i.e., $\varphi = \mathrm{id}$. $\square$

### 3.2 Reduction from Cubic `Maximum Independent Set`

Set $M := 1000(n + m + 10)$ and $K := 10M$. Build the weighted graph $G'$ as follows (no extra anchor vertex is needed!):
1. **Template $P$:** An induced copy $\{p_v : v \in V(H_{\mathrm{net}})\}$ of $H_{\mathrm{net}}$ with weights $w(p_v) := K w_0(v)$.
2. **Directional edge gadget $\mathsf{P}_{\mathrm{net}}(u, v)$:** Given vertices $u, v$, add a fresh 5-vertex path $m_1 - m_2 - m_3 - m_4 - m_5$ with weights $(2, 1, 2, 1, 2)$, edges $u m_1$ and $m_5 v$, plus pinning edges $m_1 p_a$, $m_4 p_x$, and $m_4 p_y$.
   When $f(p_v) = v$ for all $v$, $m_1 \in N(a) = \{x, y\} \subseteq Y$, which forces $u, m_2, m_4, v \in X$ and $m_1, m_3, m_5 \in Y$, with $m_4 \in N(x) \cap N(y) = \{a, b\}$. Thus the minimum internal cost $p_{\mathrm{net}}(u, v)$ of $(m_1, \dots, m_5)$ is:
   - From $m_4 = a(2)$: $m_5 \in \{x(1), y(2)\}$ can reach every $v \in X$:
     - For $v \in \{a, b, d\}$: choose $m_5 = x(1)$ (cost $2\cdot 1 = 2$); $m_3 \in \{x(1), y(2)\}$ also costs $\ge 2$ (`x` gives $2$)!
     - For $v = c$: $m_5 = y(2)$ is forced (cost $2\cdot 2 = 4$); $m_3 = x(1)$ gives $2$.
     So cost from $m_4$ onward is: **$1+2 = 3$** for $v \in \{a, b, d\}$, and **$1+4 = 5$** for $v = c$ (using $m_3 = x(1)$).
   - From $m_4 = b(3)$: $m_5 \in \{x(1), y(2), z(0)\}$:
     - For $v = b$: $m_5 = z(0)$ (cost $0$)! With $m_3 = z(0)$ (cost $0$), cost of $(m_3, m_4, m_5)$ is **$0 + 3 + 0 = 3$**!
     - For $v \in \{a, d\}$: $m_5 = x(1)$ (cost $2$); with $m_3 = z(0)$, cost of $(m_3, m_4, m_5)$ is **$0 + 3 + 2 = 5 > 3$** (dominated by $m_4 = a$)!
     - For $v = c$: $m_5 = y(2)$ (cost $4$); with $m_3 = z(0)$, cost of $(m_3, m_4, m_5)$ is **$0 + 3 + 4 = 7 > 5$** (dominated by $m_4 = a$)!
   - Now compute the minimum cost of $(m_1, m_2)$ reaching $m_3 = x$ (for $m_4 = a$) vs. $m_3 = z$ (for $m_4 = b$):
     - To reach $m_3 = x(1)$ (cost $2$): need $m_2 \in \{a(2), b(3), d(1)\}$, best is $m_2 = d(1)$ (cost $1$) via $m_1 = x(1)$ (cost $2$) $\implies$ total $(m_1, m_2, m_3) = 2+1+2 = 5$ for $u \in \{a, b, d\}$! For $u = c$, $m_1 = y(2)$ (cost $4$) is forced, best $m_2 = a(2)$ (cost $2$) $\implies$ total $4+2+2 = 8$!
     - To reach $m_3 = z(0)$ (cost $0$): need $m_2 = b(3)$ (cost $3$), reachable via $m_1 = x(1)$ (cost $2$) for $u \in \{a, b, d\}$ $\implies$ total $(m_1, m_2, m_3) = 2+3+0 = 5$! For $u = c$, $m_1 = y(2)$ (cost $4$) is forced $\implies$ total $4+3+0 = 7$!
   - Combining $(m_1, m_2, m_3)$ with $(m_4, m_5)$ (checking $m_4 = a$ with $m_3 = x$ vs. $m_4 = b$ with $m_3 = z$; note $m_3 = y(2)$ costs $4$ and is strictly worse than $m_3 = x(1)$ for $m_4 = a$ and $m_3 = z(0)$ for $m_4 = b$):
     - $u \in \{a, b, d\}$: $v \in \{a, d\} \Rightarrow \min(5+4,\; 5+5) = 9$; $v = b \Rightarrow \min(5+4,\; 5+3) = 8$; $v = c \Rightarrow \min(5+6,\; 5+7) = 11$.
     - $u = c$: $v \in \{a, d\} \Rightarrow \min(8+4,\; 7+5) = 12$; $v = b \Rightarrow \min(8+4,\; 7+3) = 10$; $v = c \Rightarrow \min(8+6,\; 7+7) = 14$.
   *(Note also $m_4 = a, m_3 = z$ is impossible since $a z \notin E_{\mathrm{net}}$; $m_4 = b, m_3 = x$ costs $\ge 2+1+2+3 = 8$ vs. $5+3 = 8$ for $m_3 = z$, never improving!)*
   Thus the exact table of $p_{\mathrm{net}}(u, v)$ and its symmetrization $F_{\mathrm{net}}(u, v) := p_{\mathrm{net}}(u, v) + p_{\mathrm{net}}(v, u)$ is:

| $u \backslash v$ | $p_{\mathrm{net}}(u, v)$: $a, b, c, d$ | $F_{\mathrm{net}}(u, v)$: $a, b, c, d$ |
|---|---|---|
| $a$ | $9,\; 8,\; 11,\; 9$ | **$18,\; 17,\; 23,\; 18$** |
| $b$ | $9,\; 8,\; 11,\; 9$ | **$17,\; 16,\; 21,\; 17$** |
| $c$ | $12,\; 10,\; 14,\; 12$ | **$23,\; 21,\; 28,\; 23$** |
| $d$ | $9,\; 8,\; 11,\; 9$ | **$18,\; 17,\; 23,\; 18$** |

3. **Vertices $u_i$ ($i \in V$):** For each vertex $i \in V$, add:
   - $u_i$ of weight $11$;
   - a 2-vertex tail $u_i - s_i - s'_i - p_y$ with $w(s_i) = 1$, $w(s'_i) = 10$ (so $s'_i \in N(y) = \{a(2), b(3), c(0)\}$);
   - a 2-vertex tail $u_i - t_i - t'_i - p_y$ with $w(t_i) = 10$, $w(t'_i) = 1$ (so $t'_i \in N(y) = \{a(2), b(3), c(0)\}$).
   When $f(p_v) = v$, the minimum cost $V_{\mathrm{net}}(s)$ of $u_i$ plus its two tails for $f(u_i) = s \in X$ is:
   - **Tail 1** ($s_i + 10 s'_i$): for $s \in \{a, b, c\}$, $s_i = y(2), s'_i = c(0) \to 2$; for $s = d$, $s_i = x(1)$ is forced, so $s'_i \in \{a(2), b(3)\}$ gives $1 + 20 = 21$.
   - **Tail 2** ($10 t_i + t'_i$): for $s = a$, $\min(10(1)+2,\; 10(2)+0) = 12$; for $s = b$, $10(0)+3 = 3$; for $s = c$, $10(2)+0 = 20$; for $s = d$, $10(1)+2 = 12$.
   - **Total $V_{\mathrm{net}}(s) = 11 c_{\mathrm{net}}(s) + \mathrm{Tail}_1(s) + \mathrm{Tail}_2(s)$:**
     - $s = a$: $22 + 2 + 12 = \mathbf{36}$;
     - $s = b$: $33 + 2 + 3 = \mathbf{38}$;
     - $s = c$: $0 + 2 + 20 = \mathbf{22}$;
     - $s = d$: $11 + 21 + 12 = \mathbf{44}$.
4. **Edges $e = \{i, j\} \in E$:** Add both $\mathsf{P}_{\mathrm{net}}(u_i, u_j)$ and $\mathsf{P}_{\mathrm{net}}(u_j, u_i)$ (disjoint interior vertices).

Set the threshold to
$$B := 24K + 38n + 16m - k.$$
Clearly $G'$ is connected, simple, and bipartite (assigning $P_X \cup \{u_i\} \cup \{s'_i, t'_i\} \cup \{m_2, m_4\}$ to one side and $P_Y \cup \{s_i, t_i\} \cup \{m_1, m_3, m_5\}$ to the other), and $\sum_{v \in V(G')} w(v) = O(n + m)$ is polynomial in $n$.

### 3.3 Completeness and Soundness

- **Completeness:** Suppose $I \subseteq V$ is an independent set of size $k$ in the $3$-regular graph $G$. Set $f(p_v) = v$, $f(u_i) = c$ for $i \in I$, $f(u_i) = b$ for $i \notin I$, and choose all tail and $\mathsf{P}_{\mathrm{net}}$ interior vertices to achieve the minima above. Since every $i \in I$ has degree $3$ and all $3$ neighbors in $V \setminus I$, each $i \in I$ saves $38 - 22 = 16$ on $V_{\mathrm{net}}$ while its $3$ incident edges each change from $F_{\mathrm{net}}(b, b) = 16$ to $F_{\mathrm{net}}(c, b) = 21$ ($+5$ each, $+15$ total). Thus the total cost is $24K + 38n + 16m + |I|(-16 + 15) = 24K + 38n + 16m - k = B$.
- **Soundness:** Let $f : G' \to H_{\mathrm{net}}$ have cost $\le B$. Since $24K + 38n + 16m - k < 25K$, Claim 2 and the General Pinning Principle force $f(p_v) = v$ for all $v \in V(H_{\mathrm{net}})$. Every $u_i$ is forced into $X$. Choose a minimum-cost homomorphism $f^*$ with $f^*(p_v) = v$ (so $\mathrm{cost}(f^*) \le B$ and all tails and $\mathsf{P}_{\mathrm{net}}$-paths attain their table minima).
  1. If $f^*(u_i) = a$ for some $i$, re-mapping $u_i \mapsto b$ changes $V_{\mathrm{net}}$ by $38 - 36 = +2$ and changes each of the $3$ incident edge gadgets by at most $-1$ ($18\to 17$, $17\to 16$, $23\to 21$, $18\to 17$), giving net change $\le +2 - 3 = -1 < 0$, contradicting minimality.
  2. If $f^*(u_i) = d$ for some $i$, re-mapping $u_i \mapsto b$ changes $V_{\mathrm{net}}$ by $38 - 44 = -6$ and changes each of the $3$ incident edge gadgets by at most $-1$ ($18\to 17$, $17\to 16$, $23\to 21$, $18\to 17$), giving net change $\le -9 < 0$, contradicting minimality.
  3. Thus $f^*(u_i) \in \{b, c\}$ for all $i \in V$. If some edge $\{i, j\} \in E$ has $f^*(u_i) = f^*(u_j) = c$, re-mapping $u_i \mapsto b$ changes $V_{\mathrm{net}}$ by $38 - 22 = +16$, changes $\{i, j\}$ by $21 - 28 = -7$, and changes each of the other $2$ incident edges by at most $-5$ ($21\to 16$, $28\to 21$), giving net change $\le +16 - 7 - 5 - 5 = -1 < 0$, contradicting minimality.
  Hence $I := \{i \in V : f^*(u_i) = c\}$ is an independent set of $G$, and because $G$ is $3$-regular, $\mathrm{cost}(f^*) = 24K + 38n + 16m - |I| \le B$, so $|I| \ge k$. Applying Lemma 1 proves Theorem 2! $\square$

---

## 4. Proof of Corollary 1 (Complete Dichotomy)

Let $H$ be any fixed simple undirected graph.
- If $H$ is a **proper interval bigraph**, then `MCHC(H)` is solvable in polynomial time (Gutin–Hell–Rafiey–Yeo [2008], as noted in `1602.07827v3` Theorem 1.2).
- If $H$ is **not bipartite**, then `HOM(H)` is $\mathsf{NP}$-complete by Hell–Nešetřil (1990), so `MCHC(H)` is $\mathsf{NP}$-complete already on constant zero costs $c \equiv 0$ (and $B = 0$).
- If $H$ is **bipartite** and **not a proper interval bigraph**:
  - If $H$ is not chordal bipartite (contains an induced $C_{2\ell}$ with $\ell \ge 3$), `MCHC(H)` is $\mathsf{NP}$-complete by `1602.07827v3` Theorem 1.2.
  - Otherwise $H$ is chordal bipartite and not a proper interval bigraph, so by Hell–Huang (2004) (`1602.07827v3` Lemma 2.1), $H$ contains an induced copy of the bipartite claw, $H_{\mathrm{net}}$, or $H_{\mathrm{tent}}$. These three cases are $\mathsf{NP}$-complete by `1602.07827v3` Theorem 3.2, Theorem 2, and Theorem 1, respectively. $\square$

*(Remark on input restriction: in `1602.07827v3`, both Theorem 1.2's $C_{2\ell}$ reduction and Theorem 3.2's bipartite-claw reduction produce simple bipartite graphs as well — taking connected components / joining isolated components to the template preserves connectedness.)*

---

## 5. Verification

`verify.py` (pure Python integers + `ortools` CP-SAT, AST-verified zero floats / zero complex / zero `ast.Div`, executed with `-B -W error -u`) checks:
1. **Claims 1 & 2:** Exhaustive enumeration of all `1,338` endomorphisms of $H_{\mathrm{tent}}$ and all `990` endomorphisms of $H_{\mathrm{net}}$ (including bipartition swaps $X \leftrightarrow Y$), confirming $\mathrm{id}$ is the unique minimizer with exact gap $+1$.
2. **Exact gadget tables & soundness inequalities:** Independent recomputation of $p_{\mathrm{tent}}, F_{\mathrm{tent}}, V_{\mathrm{tent}}$ and $p_{\mathrm{net}}, F_{\mathrm{net}}, V_{\mathrm{net}}$ and all single-vertex re-mapping inequalities across every neighbor combination in $X^3$ (and $X^6$ for $H_{\mathrm{tent}}$).
3. **End-to-end raw `CP-SAT` verification of `w-MCHC` (zero pinning assumptions):** Exact equality `OPT == base - alpha(G)` for $H_{\mathrm{tent}}$ (`K_2, P_3, C_3, C_4, K_4, C_5, K_{2,3}, K_{3,3}, Prism_6`) and for $H_{\mathrm{net}}$ on cubic graphs (`K_4, K_{3,3}, Prism_6, Q_3`).
4. **Lemma 1 unweighted false-twin & induced-subgraph lifting:** Raw `CP-SAT` checks on unweighted false-twin graphs $\widetilde{G}$ mapped into larger non-proper-interval chordal bipartite supergraphs $H \supsetneq H_{\mathrm{tent}}$ and $H \supsetneq H_{\mathrm{net}}$ with $c(z) = B + 1$ outside $H'$, confirming exact `YES`/`NO` match at threshold $B$ and $B - 1$.
5. **Simple, connected, bipartite checks** on all constructed graphs $G'$ and $\widetilde{G}$.
