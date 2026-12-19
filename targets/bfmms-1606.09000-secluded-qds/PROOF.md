# $\mathsf{W}[1]$-Hardness of `Small p-Secluded q-Dominating Set` Parameterized by $\ell$

**Resolves:** René van Bevern, Till Fluschnik, George B. Mertzios, Hendrik Molter, Manuel Sorge, and Ondřej Suchý, *"The parameterized complexity of finding secluded solutions to some classical optimization problems on graphs"*, `arXiv:1606.09000v5` [`cs.DS`] (Jun 2016) / *IPEC 2016* / *Discrete Optimization* **30**:20–40 (2018, `doi:10.1016/j.disopt.2018.05.002`), Table 1 (`L317`, literal `?`) & §Summary (`sec:summary`).

*(Note: Reduction blueprint originated in `notes/triage-brief.md` §2 by `triage-2`; tightened here to $M = \ell + 1$, generalized cleanly to all fixed integers $1 \le p < q$, and checked line-by-line.)*

---

## 1. Problem Definition (Matching `1606.09000v5` `L1144–1152` Verbatim)

Fix two integer constants $p, q \in \mathbb{N}$ with $1 \le p < q$ (in particular, all pairs satisfying $2p > q$, whose minimal case is $p = 2, q = 3$). For a simple undirected graph $G = (V, E)$ and $S \subseteq V$, denote by $d_G(u, v)$ the shortest-path distance in $G$ (with $\infty$ if disconnected), by $N^d_G[S] := \{v \in V : \exists s \in S,\; d_G(v, s) \le d\}$ the closed distance-$d$ neighborhood, and by $N^d_G(S) := N^d_G[S] \setminus S$ the open distance-$d$ neighborhood.

> **`Small p-Secluded q-Dominating Set` (parameterized by $\ell$):**
> - **Input:** A simple undirected graph $G = (V, E)$ and integers $k, \ell \ge 0$.
> - **Question:** Does there exist a subset $S \subseteq V$ such that $V = N^q_G[S]$, $|S| \le k$, and $|N^p_G(S)| \le \ell$?

---

## 2. Main Theorem and Construction

**Theorem 1.** *For every pair of fixed integers $1 \le p < q$ (in particular, for every pair with $2p > q$), `Small p-Secluded q-Dominating Set` parameterized by $\ell$ is $\mathsf{W}[1]$-hard, even on connected graphs. Moreover, assuming the Exponential Time Hypothesis ($\mathsf{ETH}$), there is no $f(\ell)\,|V(G)|^{o(\sqrt{\ell})}$-time algorithm for any $p \ge 2$ (and no $f(\ell)\,|V(G)|^{o(\ell)}$-time algorithm for $p = 1$).*

*Proof.* We give a polynomial-time parameterized reduction from **`Clique`** (given a simple undirected graph $H = (U, E_H)$ and an integer $r \ge 2$, decide whether $H$ contains a clique of size $r$), which is $\mathsf{W}[1]$-complete parameterized by $r$ and admits no $f(r)\,|U|^{o(r)}$-time algorithm under $\mathsf{ETH}$ (Chen–Huang–Kanj–Xia 2006; Cygan et al. 2015, Thm. 14.21). *(If $|E_H| < \binom{r}{2}$ or $|U| < r$, output a trivial fixed no-instance, such as $(K_2, k=0, \ell=0)$.)*

Assume $|U| \ge r \ge 2$ and $|E_H| \ge \binom{r}{2}$. Set:
$$\ell \;:=\; r + (p - 1)\binom{r}{2}, \qquad M \;:=\; \ell + 1.$$
Note that $\ell$ depends only on $r$ and the fixed constant $p$, with $\ell = \Theta(r^2)$ for $p \ge 2$ (and $\ell = r$ for $p = 1$).

Construct a simple undirected graph $G = (V, E)$ as follows:
1. **Anchor chain $C$:** Create $q + 2$ pairwise disjoint cliques $A_0, A_1, \dots, A_{q+1}$, each of size $\ell + 1$. For each $j \in \{0, 1, \dots, q\}$, add all edges between $A_j$ and $A_{j+1}$. Write $C := \bigcup_{j=0}^{q+1} A_j$.
2. **Vertex layer $U$:** Add a copy of the vertex set $U$ (an independent set in $G[U]$), and add all edges between $A_0$ and $U$.
3. **Edge gadgets:** For each edge $e = \{u, w\} \in E_H$:
   - Create a fresh clique $Z_e$ of size $M = \ell + 1$.
   - If $p = 1$: add all edges between $Z_e$ and $\{u, w\}$. (Set $P_e := \emptyset$.)
   - If $p \ge 2$: create a fresh path $P_e = (z_{e,2}, z_{e,3}, \dots, z_{e,p})$ of $p - 1$ vertices with edges $\{z_{e,j}, z_{e,j+1}\}$ for $2 \le j \le p - 1$; add the two edges $\{u, z_{e,2}\}$ and $\{w, z_{e,2}\}$; and add all edges between $z_{e,p}$ and $Z_e$.
4. **Size budget $k$:** Set
   $$k \;:=\; |V| - M\binom{r}{2} - \ell.$$
   Notice that $|V| = (q + 2)(\ell + 1) + |U| + (p - 1 + M)|E_H|$, so $k \ge 0$ (since $|E_H| \ge \binom{r}{2}$ and $p - 1 + M > M$, even $(p - 1 + M)|E_H| \ge M\binom{r}{2}$ and $|U| \ge r$ with $(q+2)(\ell+1) > \ell$). Clearly $G$ is simple, connected, and constructed in time polynomial in $|U| + |E_H| + r$ (as $p, q$ are constants).

---

## 3. Completeness ($H$ has an $r$-clique $\implies$ $(G, k, \ell)$ is a YES-instance)

Suppose $X \subseteq U$ is an $r$-clique in $H$, and let $E(X) := \{e \in E_H : e \subseteq X\}$, so $|X| = r$ and $|E(X)| = \binom{r}{2}$. Define
$$D \;:=\; X \;\cup\; \bigcup_{e \in E(X)} P_e \;\cup\; \bigcup_{e \in E(X)} Z_e, \qquad S \;:=\; V \setminus D.$$
We check all three conditions:
1. **Size of $S$:** The sets $X$, $\{P_e\}_{e \in E(X)}$, and $\{Z_e\}_{e \in E(X)}$ are pairwise disjoint, with $|P_e| = p - 1$ and $|Z_e| = M$. Therefore
   $$|D| \;=\; r + (p - 1)\binom{r}{2} + M\binom{r}{2} \;=\; \ell + M\binom{r}{2},$$
   so $|S| = |V| - |D| = k$.
2. **Open $p$-neighborhood $N^p_G(S)$:** Notice $C \subseteq S$ (in particular $A_0 \subseteq S$).
   - Every $u \in X$ is adjacent to $A_0 \subseteq S$, so $d_G(u, S) = 1 \le p$.
   - For every $e = \{u, w\} \in E(X)$ and every $j \in \{2, \dots, p\}$ (when $p \ge 2$), the path $z_{e,j} - \dots - z_{e,2} - u - a_0$ (for any $a_0 \in A_0$) has length $j \le p$, so $d_G(z_{e,j}, S) \le j \le p$.
   - For every $e = \{u, w\} \in E(X)$ and every $z \in Z_e$: let $Q$ be any path from $z$ to $S$. Because $Z_e \cap S = \emptyset$, $Q$ must leave $Z_e$.
     - If $p = 1$, every neighbor of $Z_e$ outside $Z_e$ lies in $\{u, w\} \subseteq X$, which is disjoint from $S$; thus $|Q| \ge 2 = p + 1$.
     - If $p \ge 2$, the unique neighbor of $Z_e$ outside $Z_e$ is $z_{e,p}$, and the induced subgraph on $Z_e \cup P_e$ connects to $V \setminus (Z_e \cup P_e)$ solely via edges from $z_{e,2}$ to $\{u, w\} \subseteq X$. Since $P_e \cap S = \emptyset$ and $X \cap S = \emptyset$, $Q$ must traverse at least $z \to z_{e,p} \to \dots \to z_{e,2} \to \{u, w\} \to (\text{vertex in } S)$, giving $|Q| \ge p + 1$.
     In both cases, $d_G(z, S) \ge p + 1$, so $Z_e \cap N^p_G(S) = \emptyset$.

   Hence $N^p_G(S) = X \cup \bigcup_{e \in E(X)} P_e$, so $|N^p_G(S)| = r + (p - 1)\binom{r}{2} = \ell$.
3. **$q$-domination ($V = N^q_G[S]$):** Every vertex of $S \cup N^p_G(S)$ has distance $\le p < q$ from $S$. Every remaining vertex lies in $Z_e$ for some $e = \{u, w\} \in E(X)$, and has distance $p + 1 \le q$ to any vertex $a_0 \in A_0 \subseteq S$ (via $z - u - a_0$ if $p = 1$, or $z - z_{e,p} - \dots - z_{e,2} - u - a_0$ if $p \ge 2$). Thus $V = N^q_G[S]$.

---

## 4. Soundness ($(G, k, \ell)$ is a YES-instance $\implies$ $H$ has an $r$-clique)

Let $S \subseteq V$ satisfy $V = N^q_G[S]$, $|S| \le k$, and $|N^p_G(S)| \le \ell$.

**Claim 1 (Anchor property).** *For every $j \in \{0, 1, \dots, q + 1\}$, we have $A_j \cap S \neq \emptyset$. Consequently, $C \setminus S \subseteq N^1_G(S) \subseteq N^p_G(S)$.*

*Proof.* First, we show $C \cap S \neq \emptyset$. Every vertex of $A_{q+1}$ is separated from $V \setminus C$ by the layers $A_q, A_{q-1}, \dots, A_0$ (and $A_0$ has no edges to any $P_e$ or $Z_e$), so for every $a \in A_{q+1}$ and every $v \in V \setminus C$, we have $d_G(a, v) \ge q + 2 > q$. Because $V = N^q_G[S]$, we must have $C \cap S \neq \emptyset$.

Next, suppose for contradiction that $A_0 \cap S = \emptyset$. Let $j \in \{1, \dots, q + 1\}$ be the smallest index such that $A_j \cap S \neq \emptyset$, and fix $s \in A_j \cap S$.
- If $j \le p$, then every vertex $a \in A_0$ has distance $j \le p$ to $s$ (via a chain of length $j$ through $A_0, A_1, \dots, A_j$). Since $A_0 \cap S = \emptyset$, this gives $A_0 \subseteq N^p_G(S)$, contradicting $|N^p_G(S)| \le \ell < \ell + 1 = |A_0|$.
- If $j \ge p + 1$, then by minimality of $j$ we have $A_{j-1} \cap S = \emptyset$, while every vertex of $A_{j-1}$ is adjacent to $s \in A_j \cap S$. Hence $A_{j-1} \subseteq N^1_G(S) \subseteq N^p_G(S)$, contradicting $|N^p_G(S)| \le \ell < \ell + 1 = |A_{j-1}|$.

Thus $A_0 \cap S \neq \emptyset$. Finally, if some $A_j$ ($1 \le j \le q + 1$) satisfied $A_j \cap S = \emptyset$, taking the smallest such $j$ yields $A_{j-1} \cap S \neq \emptyset$, so $A_j \subseteq N^1_G(S) \subseteq N^p_G(S)$, again contradicting $|A_j| = \ell + 1 > \ell$. Hence $A_j \cap S \neq \emptyset$ for all $j \in \{0, \dots, q + 1\}$. Since each $A_j$ is a clique, every vertex of $A_j \setminus S$ is adjacent to a vertex of $A_j \cap S$ and therefore lies in $N^1_G(S) \subseteq N^p_G(S)$. $\square$

**Claim 2 (Escaping edge cliques).** *Define*
$$E' \;:=\; \bigl\{\, e = \{u, w\} \in E_H \;:\; (\{u, w\} \cup P_e \cup Z_e) \cap S = \emptyset \,\bigr\}.$$
*Then $V \setminus (S \cup N^p_G(S)) \subseteq \bigcup_{e \in E'} Z_e$, and consequently $|E'| \ge \binom{r}{2}$.*

*Proof.* Let $v \in V \setminus S$ be arbitrary:
- If $v \in C$, then $v \in N^p_G(S)$ by Claim 1.
- If $v \in U$, then $v$ is adjacent to every vertex of $A_0 \cap S \neq \emptyset$, so $d_G(v, S) = 1 \le p$ and $v \in N^p_G(S)$.
- If $v = z_{e,j} \in P_e$ for some $e = \{u, w\} \in E_H$ and $j \in \{2, \dots, p\}$ (when $p \ge 2$), then $v$ reaches $A_0 \cap S \neq \emptyset$ in $j$ steps via $z_{e,j} - \dots - z_{e,2} - u - A_0$, so $d_G(v, S) \le j \le p$ and $v \in N^p_G(S)$.
- If $v \in Z_e$ for some $e = \{u, w\} \in E_H \setminus E'$, then $(\{u, w\} \cup P_e \cup Z_e) \cap S \neq \emptyset$:
  - If $Z_e \cap S \neq \emptyset$, then since $Z_e$ is a clique, $d_G(v, S) = 1 \le p$, so $v \in N^p_G(S)$.
  - If $Z_e \cap S = \emptyset$ and $(\{u, w\} \cup P_e) \cap S \neq \emptyset$, then every vertex $z \in Z_e$ has distance at most $p$ to any vertex $s \in (\{u, w\} \cup P_e) \cap S$ (at most $1 = p$ if $p = 1$; at most $1 + (p - 2) + 1 = p$ if $p \ge 2$, via $z - z_{e,p} - \dots - z_{e,2} - \{u, w\}$). Hence $Z_e \subseteq N^p_G(S)$, giving $|N^p_G(S)| \ge |Z_e| = M = \ell + 1 > \ell$, a contradiction.

Thus every vertex in $V \setminus (S \cup N^p_G(S))$ belongs to $Z_e$ for some $e \in E'$. Since $S$ and $N^p_G(S)$ are disjoint,
$$M\,|E'| \;\ge\; \bigl|V \setminus (S \cup N^p_G(S))\bigr| \;=\; |V| - |S| - |N^p_G(S)| \;\ge\; |V| - k - \ell \;=\; M\binom{r}{2}.$$
Dividing by $M = \ell + 1 > 0$ yields $|E'| \ge \binom{r}{2}$. $\square$

**Extracting the $r$-clique.** Set $X := U \setminus S$. By definition of $E'$, every edge $e = \{u, w\} \in E'$ has $u, w \in X$ (so $E' \subseteq E(H[X])$) and $P_e \cap S = \emptyset$. By the proof of Claim 2, $X$ and all sets $P_e$ ($e \in E'$) are pairwise disjoint subsets of $N^p_G(S)$. Hence
$$|X| + (p - 1)|E'| \;\le\; |N^p_G(S)| \;\le\; \ell \;=\; r + (p - 1)\binom{r}{2}.$$
Since $|E'| \ge \binom{r}{2}$ (Claim 2) and $p - 1 \ge 0$, it follows that $|X| \le r$. On the other hand, since $H$ is a simple graph and $E' \subseteq E(H[X])$, we have $\binom{|X|}{2} \ge |E'| \ge \binom{r}{2}$; because $r \ge 2$, this forces $|X| \ge r$. Therefore $|X| = r$ and $|E'| = \binom{r}{2}$, so $X$ is an $r$-clique in $H$.

Finally, since $\ell = r + (p - 1)\binom{r}{2} = O(r^2)$ for fixed $p \ge 2$ (and $\ell = r$ for $p = 1$) and $|V| = O(r^2 |E_H| + |U|)$, this is a valid polynomial-time parameterized reduction from `Clique` to `Small p-Secluded q-Dominating Set` parameterized by $\ell$. Hence the problem is $\mathsf{W}[1]$-hard for every fixed $1 \le p < q$ (in particular all $2p > q$), and an $f(\ell)\,|V|^{o(\sqrt{\ell})}$-time algorithm for any $p \ge 2$ (or $f(\ell)\,|V|^{o(\ell)}$ for $p = 1$) would yield an $f'(r)\,|U|^{o(r)}$-time algorithm for `Clique`, refuting $\mathsf{ETH}$. $\square$

---

## 5. Remarks on Scope
- This resolves the exact open cell in `arXiv:1606.09000v5` Table 1 (`L317`, literal `?`) and §Summary: `Small p-Secluded q-Dominating Set` with $2p > q$ parameterized by $\ell$ is **not** $\mathsf{FPT}$ unless $\mathsf{FPT} = \mathsf{W}[1]$ (in fact, the proof holds for all fixed integers $1 \le p < q$, with $p = 1$ already known to be $\mathsf{W}[2]$-hard).
- It does **not** establish exact completeness ($\mathsf{W}[1]$-complete vs. $\mathsf{W}[2]$-hard) or $\mathsf{XP}$ membership when parameterized by $\ell$ alone, nor does it touch the unrelated `?` cells for `Secluded F-free Vertex Deletion` or `Secluded Feedback Vertex Set`.
