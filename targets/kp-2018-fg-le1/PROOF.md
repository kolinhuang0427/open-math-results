# Linear-Time Exact Characterization and Polynomial-Time Solution for Degree-Constrained Acyclic Orientations with $f(v)g(v) \le 1$ and $f(v)+g(v) \le 2$ (EGRES TR-18-07 Open Problems 4 & 2)

**Target:** `targets/kp-2018-fg-le1/`  
**Primary Source:** Zoltán Király and Dömötör Pálvölgyi, *"Acyclic orientations with degree constraints"*, `arXiv:1806.03426v1` / `EGRES TR-18-07` (June 2018), `acyclic_degree-bounded-arxiv.tex`, p. 2 (Problem 2) and p. 7 (**Open Problem 2** and **Open Problem 4**):
> **Problem 2:** *"We are given $G=(V,E)$ and two functions $f: V\to \mathbb{N}$ and $g: V\to \mathbb{N}$ with $f(v)+g(v)\le d(v)$ for each $v\in V$. An orientation of $G$ is called $(f,g)$-bounded if $f(v)\le\varrho(v)\le d(v)-g(v)$ for each $v\in V$. Given $G,f,g$, decide whether $G$ has an acyclic $(f,g)$-bounded orientation."*
>
> **Open Problem 2:** *"Is Problem 2 in P for the special case $f(v)+g(v)\le 2$ for all $v\in V$?"*
>
> **Open Problem 4:** *"Is Problem 2 in P for the special case $f(v)g(v)\le 1$ for all $v\in V$?"*

*(Throughout `arXiv:1806.03426v1`, $G=(V,E)$ is a finite loopless undirected multigraph — parallel edges allowed, loops forbidden — and $\mathbb{N}=\{0,1,2,\dots\}$ as in lines 81, 93, and 155 of the source. Note that our Theorem 1 does not even require $G$ to be connected.)*

---

## 1. Notation and Recall of Condition 1 / Theorem 2

For a finite loopless multigraph $G=(V,E)$ and distinct vertices $u,v\in V$, let $d_G(u,v)\in\mathbb{Z}_{\ge 0}$ denote the number of parallel edges between $u$ and $v$. For $x\in V$ and $Y\subseteq V\setminus\{x\}$, let $d_G(x,Y):=\sum_{y\in Y} d_G(x,y)$, and let $d_G(x):=d_G(x,V\setminus\{x\})$. For $K\subseteq V$, define the set of **distinct** external neighbors of $K$ by
$$N_G(K) := \{u\in V\setminus K : d_G(u,K) \ge 1\}.$$

An orientation of $G$ is acyclic if and only if it is induced by a strict total ordering $\sigma=(v_1,\dots,v_n)$ of $V$ (orienting every edge $v_iv_j$ with $i<j$ from $v_i$ to $v_j$). For any ordering $\sigma$ and $v\in V$, let $\operatorname{left}_\sigma(v):=\sum_{u<_\sigma v} d_G(u,v)$ and $\operatorname{right}_\sigma(v):=\sum_{w>_\sigma v} d_G(v,w)$. Thus $G$ has an acyclic $(f,g)$-bounded orientation iff there exists a vertex ordering $\sigma$ with
$$\operatorname{left}_\sigma(v)\ge f(v) \quad\text{and}\quad \operatorname{right}_\sigma(v)\ge g(v) \qquad \forall v\in V.$$

Recall from Section 2 of `arXiv:1806.03426v1`:
- **Condition 1 for $(G,h)$** (where $h:V\to\mathbb{Z}_{\ge 0}$): for every nonempty $X\subseteq V$, there exists $x\in X$ such that $h(x)\le d_G(x,V\setminus X)$.
- **Theorem 2 (Folklore, `arXiv:1806.03426v1`):** There exists an ordering $\alpha$ of $V$ with $\operatorname{left}_\alpha(v)\ge h(v)$ for all $v\in V$ if and only if Condition 1 holds for $(G,h)$. Moreover, Condition 1 can be checked (and such an ordering $\alpha$ produced) by the greedy algorithm that repeatedly selects a vertex $v$ with current residual bound $h_{\mathrm{rem}}(v)=0$, places it next from the left, deletes it, and updates $h_{\mathrm{rem}}(u)\leftarrow \max(0, h_{\mathrm{rem}}(u)-d_G(u,v))$ for remaining $u$. *(Running this in $O(|V|+|E|)$ time using a queue of zero-bound vertices is standard.)*

We call an ordering $\alpha$ satisfying $\operatorname{left}_\alpha(v)\ge f(v)$ for all $v\in V$ an **$f$-valid ordering** of $(G,f)$.

---

## 2. Main Characterization Theorem (Open Problem 4)

**Theorem 1.** *Let $G=(V,E)$ be a finite loopless undirected multigraph, and let $f,g:V\to\mathbb{Z}_{\ge 0}$ satisfy $f(v)g(v)\le 1$ and $f(v)+g(v)\le d_G(v)$ for all $v\in V$. Set*
$$D := \{v\in V : f(v)=g(v)=1\}.$$
*Then $G$ admits an acyclic $(f,g)$-bounded orientation if and only if all three of the following hold:*
1. *Condition 1 holds for $(G,f)$;*
2. *Condition 1 holds for $(G,g)$;*
3. *For every nonempty subset $K\subseteq D$, we have $|N_G(K)|\ge 2$.*

*(Remark: Note that since $f(v),g(v)\in\mathbb{Z}_{\ge 0}$ and $f(v)g(v)\le 1$, every vertex $v\in V$ has either $f(v)=0$, or $g(v)=0$, or $(f(v),g(v))=(1,1)$.)*

### Proof of Theorem 1

#### ($\Rightarrow$) Necessity
Suppose $\sigma$ is a vertex ordering of $V$ such that $\operatorname{left}_\sigma(v)\ge f(v)$ and $\operatorname{right}_\sigma(v)\ge g(v)$ for all $v\in V$.

1. For any nonempty $X\subseteq V$, let $x$ be the $\sigma$-minimum vertex in $X$. Every neighbor of $x$ preceding $x$ in $\sigma$ lies in $V\setminus X$, so $f(x)\le\operatorname{left}_\sigma(x)\le d_G(x,V\setminus X)$. Thus Condition 1 holds for $(G,f)$.
2. For any nonempty $X\subseteq V$, let $x$ be the $\sigma$-maximum vertex in $X$. Every neighbor of $x$ succeeding $x$ in $\sigma$ lies in $V\setminus X$, so $g(x)\le\operatorname{right}_\sigma(x)\le d_G(x,V\setminus X)$. Thus Condition 1 holds for $(G,g)$.
3. For any nonempty $K\subseteq D$, let $x_1$ be the $\sigma$-minimum vertex in $K$ and $x_2$ be the $\sigma$-maximum vertex in $K$ (possibly $x_1=x_2$). Since $x_1\in D$, we have $\operatorname{left}_\sigma(x_1)\ge f(x_1)=1$, so there exists $u_1\in V$ with $u_1<_\sigma x_1$ and $d_G(u_1,x_1)\ge 1$; by minimality of $x_1$, $u_1\notin K$, hence $u_1\in N_G(K)$. Similarly, $\operatorname{right}_\sigma(x_2)\ge g(x_2)=1$, so there exists $u_2\in V$ with $x_2<_\sigma u_2$ and $d_G(x_2,u_2)\ge 1$; by maximality of $x_2$, $u_2\notin K$, hence $u_2\in N_G(K)$. Because $u_1<_\sigma x_1\le_\sigma x_2<_\sigma u_2$, we have $u_1\neq u_2$. Therefore $|N_G(K)|\ge |\{u_1,u_2\}|=2$.

#### ($\Leftarrow$) Sufficiency
We proceed by strong induction on $n:=|V|$.

- **Base case $n=0$:** The empty ordering is vacuously valid.
- **Base case $n=1$ ($V=\{v\}$):** Condition (1) with $X=\{v\}$ gives $f(v)\le d_G(v,\emptyset)=0$, and Condition (2) with $X=\{v\}$ gives $g(v)\le d_G(v,\emptyset)=0$. The unique ordering $(v)$ satisfies $\operatorname{left}(v)=0=f(v)$ and $\operatorname{right}(v)=0=g(v)$.
- **Inductive step ($n\ge 2$):** Assume $(G,f,g)$ satisfies $f(v)g(v)\le 1$, $f(v)+g(v)\le d_G(v)$, and Conditions (1), (2), and (3).

Let $S_R := \{v\in V : g(v)=0\}$. By Condition (2) applied to $X=V$, there exists $w\in V$ with $g(w)\le d_G(w,\emptyset)=0$, so $S_R\neq\emptyset$.

By Condition (1) and Theorem 2, the set of $f$-valid orderings of $(G,f)$ is nonempty (and finite). For any $f$-valid ordering $\alpha=(v_1,\dots,v_n)$ of $(G,f)$, define
$$p(\alpha) := \max\{i\in\{1,\dots,n\} : v_i\in S_R\}.$$
Choose an $f$-valid ordering $\alpha=(v_1,\dots,v_n)$ that **maximizes** $p(\alpha)$.

**Claim.** $p(\alpha) = n$.

*Proof of Claim.* Suppose for a contradiction that $p:=p(\alpha) < n$. Set
$$s := v_p\in S_R, \qquad P := \{v_1,\dots,v_{p-1}\}, \qquad T := \{v_{p+1},\dots,v_n\}.$$
(Here $P$ may be empty if $p=1$, while $T$ is nonempty since $p<n$.) By maximality of $p$, we have $T\cap S_R=\emptyset$, so $g(t)\ge 1$ for every $t\in T$.

We first observe that for every $t\in T$, we must have $f(t) > d_G(t,P)$. Indeed, suppose to the contrary that some $t=v_j\in T$ ($p<j\le n$) satisfies $f(t)\le d_G(t,P)$. Consider the modified ordering obtained by moving $t$ immediately before $s$:
$$\alpha' := (v_1,\dots,v_{p-1},\ t,\ s,\ v_{p+1},\dots,v_{j-1},\ v_{j+1},\dots,v_n).$$
We verify that $\alpha'$ is still an $f$-valid ordering of $(G,f)$:
- For every $w\in P$, the set of vertices preceding $w$ in $\alpha'$ is identical to that in $\alpha$, so $\operatorname{left}_{\alpha'}(w)=\operatorname{left}_\alpha(w)\ge f(w)$.
- For $w=t$, the set of vertices preceding $t$ in $\alpha'$ is exactly $P$, so $\operatorname{left}_{\alpha'}(t)=d_G(t,P)\ge f(t)$.
- For $w=s$, the set of vertices preceding $s$ in $\alpha'$ is $P\cup\{t\}$, so $\operatorname{left}_{\alpha'}(s)=d_G(s,P)+d_G(s,t)=\operatorname{left}_\alpha(s)+d_G(s,t)\ge f(s)$.
- For every $w=v_i$ with $p<i<j$, the set of vertices preceding $w$ in $\alpha'$ is $\{v_1,\dots,v_{i-1}\}\cup\{t\}$, so $\operatorname{left}_{\alpha'}(w)=\operatorname{left}_\alpha(w)+d_G(w,t)\ge f(w)$.
- For every $w=v_i$ with $j<i\le n$, the set of vertices preceding $w$ in $\alpha'$ is identical to that in $\alpha$ (merely reordered), so $\operatorname{left}_{\alpha'}(w)=\operatorname{left}_\alpha(w)\ge f(w)$.

Hence $\alpha'$ is an $f$-valid ordering of $(G,f)$. However, $s\in S_R$ occupies position $p+1$ in $\alpha'$, so $p(\alpha')\ge p+1 > p = p(\alpha)$, contradicting the choice of $\alpha$.

Thus $f(t) > d_G(t,P)\ge 0$ for every $t\in T$. In particular, for every $t\in T$:
- $f(t)\ge 1$ and $g(t)\ge 1$; combined with $f(t)g(t)\le 1$, this yields $f(t)=g(t)=1$, so $t\in D$. Hence $\emptyset\neq T\subseteq D$.
- Since $f(t)=1$ and $d_G(t,P)$ is a nonnegative integer strictly less than $f(t)$, we have $d_G(t,P)=0$.

Because $V\setminus T = P\cup\{s\}$, it follows that $N_G(T)\subseteq\{s\}$, and hence $|N_G(T)|\le 1$, contradicting Condition (3) for $K=T$. This proves the Claim. $\square$

Now set $v:=v_n\in S_R$ (so $g(v)=0$). Define the reduced instance $(G',f',g')$ on $V':=V\setminus\{v\}$ (with $|V'|=n-1$) by
$$G' := G - v, \qquad f'(u) := f(u), \qquad g'(u) := \max(0,\, g(u)-d_G(u,v)) \quad (u\in V').$$
We verify every hypothesis of Theorem 1 for $(G',f',g')$:
- **$G'$ is a finite loopless multigraph** (an induced sub-multigraph of $G$).
- **$f',g':V'\to\mathbb{Z}_{\ge 0}$ satisfy $f'(u)g'(u)\le 1$:** since $0\le f'(u)=f(u)$ and $0\le g'(u)\le g(u)$, we have $f'(u)g'(u)\le f(u)g(u)\le 1$.
- **Condition (1) for $(G',f')$:** deleting $v=v_n$ from $\alpha$ yields $\alpha'=(v_1,\dots,v_{n-1})$, in which every $u\in V'$ has the exact same set of preceding vertices as in $\alpha$, so $\operatorname{left}_{\alpha'}(u)=\operatorname{left}_\alpha(u)\ge f(u)=f'(u)$. By Theorem 2, Condition 1 holds for $(G',f')$.
- **Condition (2) for $(G',g')$:** for any nonempty $X\subseteq V'$, Condition (2) on $(G,g)$ gives some $x\in X$ with $g(x)\le d_G(x,V\setminus X)=d_{G'}(x,V'\setminus X)+d_G(x,v)$, so $g(x)-d_G(x,v)\le d_{G'}(x,V'\setminus X)$. Since also $0\le d_{G'}(x,V'\setminus X)$, we obtain $g'(x)=\max(0,g(x)-d_G(x,v))\le d_{G'}(x,V'\setminus X)$.
- **Condition (3) for $(G',f',g')$:** let $D':=\{u\in V' : f'(u)=g'(u)=1\}$, and let $K\subseteq D'$ be any nonempty subset. For each $u\in K$, we have $f(u)=f'(u)=1$ and $g(u)\ge g'(u)=1$; since $f(u)g(u)\le 1$, we have $u\in D$ (so $K\subseteq D$). Moreover, $\max(0,1-d_G(u,v))=g'(u)=1$ forces $d_G(u,v)=0$ for every $u\in K$. Thus $v\notin N_G(K)$, which implies $N_{G'}(K)=N_G(K)$. By Condition (3) on $(G,f,g)$, $|N_{G'}(K)|=|N_G(K)|\ge 2$.
- **Degree feasibility $f'(u)+g'(u)\le d_{G'}(u)$ for all $u\in V'$:**
  - If $f'(u)=0$, Condition (2) for $(G',g')$ on $X=\{u\}$ gives $f'(u)+g'(u)=g'(u)\le d_{G'}(u,V'\setminus\{u\})=d_{G'}(u)$.
  - If $g'(u)=0$, Condition (1) for $(G',f')$ on $X=\{u\}$ gives $f'(u)+g'(u)=f'(u)\le d_{G'}(u,V'\setminus\{u\})=d_{G'}(u)$.
  - Otherwise $u\in D'$, so $f'(u)+g'(u)=2\le |N_{G'}(\{u\})|\le d_{G'}(u)$ by Condition (3) for $K=\{u\}$.

By the induction hypothesis, $(G',f',g')$ admits a valid ordering $\sigma'=(w_1,\dots,w_{n-1})$ of $V'$. Define $\sigma:=(w_1,\dots,w_{n-1},v)$ on $V$. Then:
- For $v$: $\operatorname{left}_\sigma(v)=d_G(v)=\operatorname{left}_\alpha(v)\ge f(v)$ and $\operatorname{right}_\sigma(v)=0=g(v)$.
- For every $u\in V'$: $\operatorname{left}_\sigma(u)=\operatorname{left}_{\sigma'}(u)\ge f'(u)=f(u)$ and
  $$\operatorname{right}_\sigma(u)=\operatorname{right}_{\sigma'}(u)+d_G(u,v)\ge g'(u)+d_G(u,v)\ge (g(u)-d_G(u,v))+d_G(u,v)=g(u).$$
Thus $\sigma$ defines an acyclic $(f,g)$-bounded orientation of $G$. $\blacksquare$

---

## 3. Linear-Time Decision Algorithm and Constructive Polynomial-Time Algorithm

**Lemma 1 (Block-cut reformulation of Condition (3)).** *Let $G=(V,E)$ be a connected finite loopless multigraph with $|V|\ge 2$, let $D\subseteq V$ satisfy $D\neq V$, and let $\widetilde{G}$ be the underlying simple graph of $G$. The following are equivalent:*
- **(3)** *For every nonempty $K\subseteq D$, $|N_G(K)|\ge 2$.*
- **(3')** *For every vertex $x\in V$, no connected component $K$ of $G-x$ satisfies $K\subseteq D$.*
- **(3'')** *If $\widetilde{G}$ has no cut-vertices, then $|V\setminus D|\ge 2$; otherwise, every end-block $B$ of $\widetilde{G}$ (i.e., block containing exactly one cut-vertex $c_B$ of $\widetilde{G}$) satisfies $V(B)\setminus\{c_B\}\not\subseteq D$.*

*Proof.* Note that $N_G(K)=N_{\widetilde{G}}(K)$ and connectivity of induced subgraphs is identical in $G$ and $\widetilde{G}$.

- **(3) $\Rightarrow$ (3'):** For any $x\in V$ and any connected component $K$ of $G-x$, connectivity of $G$ gives $N_G(K)=\{x\}$, so $|N_G(K)|=1<2$, hence $K\not\subseteq D$.
- **(3') $\Rightarrow$ (3):** Let $\emptyset\neq K\subseteq D$. Since $D\neq V$ and $G$ is connected, $N_G(K)\neq\emptyset$. If $|N_G(K)|=1$, say $N_G(K)=\{x\}$, pick $w\in K$ and let $C$ be the connected component of $G-x$ containing $w$. Since no edge leaves $K$ except to $x$, we have $C\subseteq K\subseteq D$, contradicting (3') at $x$. Thus $|N_G(K)|\ge 2$.
- **(3') $\Leftrightarrow$ (3''):** If $\widetilde{G}$ has no cut-vertices, then for every $x\in V$, $G-x$ is connected with vertex set $V\setminus\{x\}$; thus $V\setminus\{x\}\not\subseteq D$ for all $x\in V$ holds iff $|V\setminus D|\ge 2$. Otherwise, $\widetilde{G}$ has at least one cut-vertex, so the block-cut tree $T$ of $\widetilde{G}$ has at least two leaves, all of which are end-blocks $B$ with unique cut-vertex $c_B$ and nonempty non-cut set $V(B)\setminus\{c_B\}$.
  - If (3') holds, then for each end-block $B$, $V(B)\setminus\{c_B\}$ is a connected component of $G-c_B$, so $V(B)\setminus\{c_B\}\not\subseteq D$.
  - Conversely, assume (3''), and let $x\in V$ and $K$ be a connected component of $G-x$. If $x$ is not a cut-vertex, pick two distinct end-blocks $B_1,B_2$; since $V(B_1)\setminus\{c_{B_1}\}$ and $V(B_2)\setminus\{c_{B_2}\}$ are disjoint, at least one avoids $x$ and hence lies in $V\setminus\{x\}=K$, giving $K\not\subseteq D$. If $x$ is a cut-vertex, root $T$ at $x$ and consider the subtree $T_K$ corresponding to $K$ (rooted at the unique block $B_0$ of $T_K$ adjacent to $x$). Any leaf $B$ of $T$ contained in $T_K$ (possibly $B=B_0$) is an end-block whose unique cut-vertex $c_B$ lies in $K\cup\{x\}$ and whose non-cut vertices satisfy $V(B)\setminus\{c_B\}\subseteq K$; by (3''), $V(B)\setminus\{c_B\}\not\subseteq D$, hence $K\not\subseteq D$. $\square$

**Theorem 2 (Algorithmic complexity — settles Open Problem 4).** *For instances $(G,f,g)$ of Problem 2 with $f(v)g(v)\le 1$ for all $v\in V$:*
1. *The decision problem is solvable in **linear time** $O(|V|+|E|)$ (and trivially in $O(|V|(|V|+|E|))$ without Tarjan's algorithm).*
2. *If the answer is YES, an explicit acyclic $(f,g)$-bounded orientation can be constructed in polynomial time $O(|V|^2(|V|+|E|))$.*

*Proof.*
1. Handle $|V|\le 1$ trivially. For connected $G$ with $|V|\ge 2$, check Conditions (1) and (2) by running the queue-based greedy algorithm of Theorem 2 (`arXiv:1806.03426v1`) on $(G,f)$ and $(G,g)$ in $O(|V|+|E|)$ time. If (1) holds, then some $v$ has $f(v)=0$, so $D\neq V$. Check Condition (3'') by finding the cut-vertices and blocks of the underlying simple graph $\widetilde{G}$ (deduplicating parallel edges in $O(|V|+|E|)$ time via bucket/radix pass or in $O(|V|+|E|\log |V|)$) via Tarjan's $O(|V|+|E|)$ DFS algorithm, and checking $|V\setminus D|\ge 2$ (if no cut-vertices) or $V(B)\setminus\{c_B\}\not\subseteq D$ for every end-block $B$ (if cut-vertices exist). By Theorem 1 and Lemma 1, this decides the instance exactly. *(If $G$ is disconnected, apply the same check to each connected component, which is equivalent to Conditions (1)–(3) on $G$.)*
2. To construct an ordering $\sigma$ when Conditions (1)–(3) hold: by the Claim in Theorem 1, whenever $|V|\ge 2$, there exists at least one vertex $v\in S_R=\{u\in V : g(u)=0\}$ such that Condition 1 holds for $(G-v, f|_{V\setminus\{v\}})$. Test each $v\in S_R$ in turn using Theorem 2's greedy algorithm ($O(|V|+|E|)$ per candidate, at most $|V|$ candidates), pick the first $v$ that passes, place $v$ at the rightmost remaining position of $\sigma$, delete $v$, update $g(u)\leftarrow\max(0,g(u)-d_G(u,v))$ for $u\in V\setminus\{v\}$, and recurse. As proved in Theorem 1, Conditions (1)–(3), $f(u)g(u)\le 1$, and $f(u)+g(u)\le d_{G'}(u)$ remain valid at every step, so the recursion terminates with a valid ordering $\sigma$ in $O(|V|^2(|V|+|E|))$ total time. $\square$

---

## 4. Corollary: Resolution of Open Problem 2

**Corollary 1 (Open Problem 2).** *Problem 2 is solvable in linear time $O(|V|+|E|)$ (and constructively in polynomial time $O(|V|^2(|V|+|E|))$) for all instances satisfying $f(v)+g(v)\le 2$ for all $v\in V$.*

*Proof.* For any $f(v),g(v)\in\mathbb{Z}_{\ge 0}$ with $f(v)+g(v)\le 2$, we have
$$f(v)g(v) \le \left(\frac{f(v)+g(v)}{2}\right)^2 \le 1$$
(explicitly, $(f(v),g(v))\in\{(0,0),(1,0),(0,1),(2,0),(0,2),(1,1)\}$, so $f(v)g(v)\in\{0,1\}$). Thus every instance of Open Problem 2 is an instance of Open Problem 4, and Theorem 2 applies directly. $\square$

---

## 5. Honest Scope Exclusions

- Completes the complexity classification of **all four** open problems in `EGRES TR-18-07` / `arXiv:1806.03426v1` together with companion targets `targets/kiraly-2009-12-acyclic-orient/` (OP1: $k=2,\ell=1$, `NP`-complete) and `targets/kp-2018-fplusg-le3/` (OP3: $f+g\le 3$, `NP`-complete).
- Does **not** address directed-graph generalizations (e.g., `arXiv:2509.05245`) or $f(v)g(v)\le 2$ (which is `NP`-complete by `kp-2018-fplusg-le3`).
- Note on the proof of Theorem 1: Condition (3) is strictly necessary beyond Conditions (1) and (2) alone (for example, $K_3$ with bounds $(0,0),(1,1),(1,1)$ satisfies Conditions (1) and (2) and $|N(\{d\})|=2$ for each $d\in D$, yet violates Condition (3) for $K=D$ since $|N(D)|=1$, and has no valid ordering).
