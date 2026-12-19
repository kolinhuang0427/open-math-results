# Proof: $k$-List-Colour-Mixing Is $\mathsf{PSPACE}$-Complete for Every $k \ge 3$

## 1. Theorem Statement

**Theorem.** For every fixed integer $k \ge 3$, the decision problem **$k$-List-Colour-Mixing** (given a finite simple graph $G = (V, E)$ and a list assignment $L : V \to 2^{\mathcal{U}}$ with $|L(v)| \le k$ for all $v \in V$, decide whether the $L$-colouring reconfiguration graph $\mathcal{C}_L(G)$ is connected) is **$\mathsf{PSPACE}$-complete**. Moreover, $\mathsf{PSPACE}$-hardness already holds for **$k = 3$** when restricted to **bipartite** graphs with total colour palette $\bigcup_{v \in V} L(v) = \{0, 1, 2, 3, 4\}$ of size $5$.

*(Remark on the empty-space convention: Our polynomial-time reduction maps any $3$-CNF formula $\varphi$ to $(G_\varphi, L)$ such that the set of valid $L$-colourings of $G_\varphi$ is non-empty if and only if $\varphi$ is satisfiable, and $\mathcal{C}_L(G_\varphi)$ is connected if and only if the SAT solution graph $G(\varphi)$ is connected. Since Gopalan–Kolaitis–Maneva–Papadimitriou [GKMP09, Lemma 3.6] prove $\mathsf{PSPACE}$-completeness of $\mathrm{Conn}(\mathcal{S}_3)$ via a reduction that always outputs a **satisfiable** $3$-CNF formula $\varphi$ with at least two solutions, $\mathcal{C}_L(G_\varphi)$ is guaranteed non-empty on all reduced instances, so the hardness result holds identically whether an empty reconfiguration graph is treated as vacuously connected or not.)*

---

## 2. Membership in $\mathsf{PSPACE}$

Let $(G, L)$ be an instance of $k$-List-Colour-Mixing with $n = |V(G)|$ vertices and lists $L(v)$ of size $|L(v)| \le k$ over a finite palette $\mathcal{U}$ encoded in $\operatorname{poly}(n, \max_v \log |L(v)|)$ bits. Every proper $L$-colouring $\alpha \in \prod_{v \in V} L(v)$ is encoded in $O(n \log k)$ bits by indexing each vertex's colour inside $L(v)$ in $\{0, \dots, |L(v)|-1\}$.

To decide whether $\mathcal{C}_L(G)$ is connected:
1. Enumerate all ordered pairs $(\alpha, \beta) \in \prod_{v \in V} L(v) \times \prod_{v \in V} L(v)$ lexicographically using $O(n \log k)$ workspace.
2. For each pair $(\alpha, \beta)$, check in polynomial time whether both $\alpha$ and $\beta$ are proper $L$-colourings of $G$ (i.e., $\alpha(u) \ne \alpha(v)$ and $\beta(u) \ne \beta(v)$ for every $uv \in E$).
3. If both are proper $L$-colourings, invoke Savitch's deterministic $\mathsf{PSPACE}$ reachability algorithm (using an $\mathsf{NPSPACE}$ subroutine that guesses one vertex $v$ and one colour $c \in L(v)$ per step, checks properness in polynomial time, and maintains a step counter up to $\prod_{v \in V} |L(v)| \le k^n$ in $O(n \log k)$ bits) to test whether $\alpha$ and $\beta$ are connected by a path in $\mathcal{C}_L(G)$.
4. If any proper pair $(\alpha, \beta)$ is disconnected, reject (`NO`); if all proper pairs are connected (including if fewer than two proper $L$-colourings exist), accept (`YES`).

Because Savitch's theorem simulates $\mathsf{NPSPACE}$ in $\operatorname{poly}(n, \text{input length})$ space and enumerating $(\alpha, \beta)$ reuses space, $k$-List-Colour-Mixing $\in \mathsf{PSPACE}$ for every fixed $k \ge 3$ (indeed even when $k$ is part of the input).

---

## 3. $\mathsf{PSPACE}$-Hardness for $k = 3$ (and Hence All $k \ge 3$)

Note first that any instance $(G, L)$ with $|L(v)| \le 3$ for all $v \in V$ automatically satisfies $|L(v)| \le k$ for every $k \ge 3$, so $\mathsf{PSPACE}$-hardness for $k = 3$ immediately implies $\mathsf{PSPACE}$-hardness for every fixed $k \ge 3$.

We give a polynomial-time many-one reduction from **$\mathrm{Conn}(\mathcal{S}_3)$** (connectivity of the satisfying-assignment hypercube $G(\varphi)$ of a $3$-CNF formula $\varphi$), which is $\mathsf{PSPACE}$-complete by Gopalan, Kolaitis, Maneva, and Papadimitriou (*SIAM J. Comput.* 38(6), 2009, Lemma 3.6; `arXiv:cs/0609072v2`, Lemma 9).

### 3.1 Input Normalization

Let $\varphi = \bigwedge_{j=1}^m C_j$ be a $3$-CNF formula over Boolean variables $x_1, \dots, x_n$.
- Any clause containing both $x_i$ and $\overline{x_i}$ is a tautology and may be deleted without changing the set of satisfying assignments or $G(\varphi)$.
- Duplicate occurrences of the same literal within a clause may be collapsed without changing $\varphi$.
- If no clauses remain ($m = 0$), $\varphi \equiv \mathrm{TRUE}$ has $G(\varphi) \cong Q_n$ (connected), and taking $n$ isolated vertices $v_1, \dots, v_n$ with $L(v_i) = \{0, 1\}$ gives $\mathcal{C}_L(G_\varphi) \cong Q_n$ (connected).

Thus we assume $m \ge 1$ and each clause $C_j$ ($1 \le j \le m$) has the form
$$C_j = \bigvee_{r=1}^{k_j} \ell_{j,r}, \qquad k_j \in \{1, 2, 3\},$$
where $\ell_{j,1}, \dots, \ell_{j,k_j}$ are literals on **distinct** variables $x_{i(j,1)}, \dots, x_{i(j,k_j)}$. Define the **forbidden polarity** $s_{j,r} \in \{0, 1\}$ of $\ell_{j,r}$ by
$$s_{j,r} := \begin{cases} 0 & \text{if } \ell_{j,r} = x_{i(j,r)}, \\ 1 & \text{if } \ell_{j,r} = \overline{x_{i(j,r)}}, \end{cases}$$
so that $\ell_{j,r}$ evaluates to $\mathrm{TRUE}$ under assignment $\sigma : \{x_1,\dots,x_n\} \to \{0,1\}$ if and only if $\sigma(x_{i(j,r)}) \ne s_{j,r}$.

### 3.2 Gadget Construction

Construct a finite simple graph $G_\varphi = (V_\varphi, E_\varphi)$ and list assignment $L : V_\varphi \to 2^{\{0,1,2,3,4\}}$ as follows:

1. **Variable vertices:** For each $i \in \{1, \dots, n\}$, create a vertex $v_i$ with list
   $$L(v_i) := \{0, 1\}.$$

2. **Clause gadgets:** For each clause $C_j$ ($1 \le j \le m$), create a private set $W_j$ of auxiliary vertices (disjoint across distinct $j$ and disjoint from $\{v_1,\dots,v_n\}$):
   - **Case $k_j = 1$ (unit clause):** Create one vertex $u_{j,1}$ with list $L(u_{j,1}) := \{s_{j,1}\}$ and edge $v_{i(j,1)} u_{j,1}$.
   - **Case $k_j \in \{2, 3\}$ (binary or ternary clause):** Create $k_j$ leaf vertices $u_{j,1}, \dots, u_{j,k_j}$ and one center vertex $c_j$, with lists
     $$L(u_{j,r}) := \{s_{j,r},\; r + 1\} \quad (1 \le r \le k_j), \qquad L(c_j) := \{2, \dots, k_j + 1\},$$
     and edges $v_{i(j,r)} u_{j,r}$ and $u_{j,r} c_j$ for each $1 \le r \le k_j$.

**Size, list-bound, and bipartiteness check:**
- $|V_\varphi| \le n + 4m$ and $|E_\varphi| \le 6m$, computable in polynomial time.
- Every vertex $w \in V_\varphi$ satisfies $|L(w)| \in \{1, 2, 3\}$ and $L(w) \subseteq \{0, 1, 2, 3, 4\}$.
- $G_\varphi$ is bipartite with bipartition
  $$A = \{v_1, \dots, v_n\} \cup \{c_j : 1 \le j \le m,\, k_j \in \{2, 3\}\}, \qquad B = \{u_{j,r} : 1 \le j \le m,\, 1 \le r \le k_j\},$$
  because every edge connects a vertex $u_{j,r} \in B$ to either a variable vertex $v_{i(j,r)} \in A$ or a center vertex $c_j \in A$.

### 3.3 Correctness Proof

For any Boolean assignment $\sigma : \{x_1, \dots, x_n\} \to \{0, 1\}$, define its **fiber** in $\mathcal{C}_L(G_\varphi)$ to be
$$\mathcal{F}(\sigma) := \bigl\{\alpha \in V(\mathcal{C}_L(G_\varphi)) : \alpha(v_i) = \sigma(x_i) \text{ for all } 1 \le i \le n\bigr\}.$$
Because $L(v_i) = \{0, 1\}$ for every $i$, the fibers $\{\mathcal{F}(\sigma)\}_{\sigma \in \{0,1\}^n}$ partition the vertex set $V(\mathcal{C}_L(G_\varphi))$. Moreover, because the internal vertex sets $W_1, \dots, W_m$ are pairwise disjoint and have no edges between $W_j$ and $W_{j'}$ for $j \ne j'$, for each fixed $\sigma$ an extension $\alpha|_{W}$ is a valid $L$-colouring of $G_\varphi$ if and only if for each $j \in \{1, \dots, m\}$, $\alpha|_{W_j}$ is a valid $L$-colouring of $G_\varphi[\{v_{i(j,1)}, \dots, v_{i(j,k_j)}\} \cup W_j]$ compatible with $\sigma$. Denote this set of valid local extensions on $W_j$ by $\mathcal{F}_j(\sigma)$, so $\mathcal{F}(\sigma) \cong \prod_{j=1}^m \mathcal{F}_j(\sigma)$.

#### Lemma 1 (Exact Support)
For every $\sigma \in \{0, 1\}^n$, $\mathcal{F}(\sigma) \ne \emptyset$ if and only if $\sigma \models \varphi$.

*Proof.* It suffices to prove that for each $j \in \{1, \dots, m\}$, $\mathcal{F}_j(\sigma) \ne \emptyset$ if and only if $\sigma \models C_j$.
- If $k_j = 1$: $L(u_{j,1}) = \{s_{j,1}\}$ and $v_{i(j,1)} u_{j,1} \in E_\varphi$, so $\alpha(u_{j,1}) = s_{j,1}$ is valid iff $\sigma(x_{i(j,1)}) \ne s_{j,1}$, i.e., iff $\sigma \models C_j$.
- If $k_j \in \{2, 3\}$: Let $T_j(\sigma) := \{r \in \{1, \dots, k_j\} : \sigma(x_{i(j,r)}) \ne s_{j,r}\}$ be the set of indices of literals in $C_j$ satisfied by $\sigma$.
  - If $\sigma \not\models C_j$, then $T_j(\sigma) = \emptyset$, so $\sigma(x_{i(j,r)}) = s_{j,r}$ for all $r \in \{1, \dots, k_j\}$. Since $v_{i(j,r)} u_{j,r} \in E_\varphi$ and $L(u_{j,r}) = \{s_{j,r}, r+1\}$, every valid extension must set $\alpha(u_{j,r}) = r+1$ for all $1 \le r \le k_j$. Since $u_{j,r} c_j \in E_\varphi$ for all $r$, no colour in $L(c_j) = \{2, \dots, k_j + 1\}$ remains available for $c_j$. Thus $\mathcal{F}_j(\sigma) = \emptyset$.
  - If $\sigma \models C_j$, then $T_j(\sigma) \ne \emptyset$. Pick any $r_0 \in T_j(\sigma)$, and define $\alpha|_{W_j}$ by
    $$\alpha(c_j) := r_0 + 1, \qquad \alpha(u_{j,r_0}) := s_{j,r_0}, \qquad \alpha(u_{j,r}) := r + 1 \;\; (\text{for all } r \ne r_0).$$
    Since $\sigma(x_{i(j,r_0)}) \ne s_{j,r_0}$, the edge $v_{i(j,r_0)} u_{j,r_0}$ is properly coloured; for $r \ne r_0$, $\alpha(u_{j,r}) = r+1 \notin \{0, 1\} = L(v_{i(j,r)})$, so $v_{i(j,r)} u_{j,r}$ is properly coloured; and on $u_{j,r} c_j$, $\alpha(c_j) = r_0 + 1 \ne \alpha(u_{j,r})$ for all $r$ (since $s_{j,r_0} \in \{0,1\}$ and $r + 1 \ne r_0 + 1$ for $r \ne r_0$). Hence $\alpha|_{W_j} \in \mathcal{F}_j(\sigma) \ne \emptyset$. $\square$

#### Lemma 2 (Fiber Connectivity)
For every $\sigma \models \varphi$, the induced subgraph $\mathcal{C}_L(G_\varphi)[\mathcal{F}(\sigma)]$ is connected.

*Proof.* Under single-vertex recolouring of $W = \bigsqcup_{j=1}^m W_j$ (with all $v_i$ fixed to $\sigma(x_i)$), $\mathcal{C}_L(G_\varphi)[\mathcal{F}(\sigma)]$ is the Cartesian product $\square_{j=1}^m \mathcal{G}_j(\sigma)$, where $\mathcal{G}_j(\sigma)$ is the reconfiguration graph on $\mathcal{F}_j(\sigma)$. Since a Cartesian product of non-empty connected graphs is connected, it suffices to show each $\mathcal{G}_j(\sigma)$ is connected.
- If $k_j = 1$: $|\mathcal{F}_j(\sigma)| = 1$, which is trivially connected.
- If $k_j \in \{2, 3\}$: Fix a canonical index $r_0 \in T_j(\sigma) \ne \emptyset$ and let $\alpha^* \in \mathcal{F}_j(\sigma)$ be the colouring defined in Lemma 1: $\alpha^*(c_j) = r_0 + 1$, $\alpha^*(u_{j,r_0}) = s_{j,r_0}$, and $\alpha^*(u_{j,r}) = r + 1$ for all $r \ne r_0$. Let $\alpha \in \mathcal{F}_j(\sigma)$ be arbitrary.
  1. For any $r \notin T_j(\sigma)$, $\alpha(u_{j,r}) = r + 1 = \alpha^*(u_{j,r})$ is already forced by $v_{i(j,r)}$.
  2. Note that $\alpha(c_j) = r_1 + 1$ for some $r_1 \in T_j(\sigma)$ (because if $r_1 \notin T_j(\sigma)$, then $\alpha(u_{j,r_1}) = r_1 + 1$ blocks $c_j$ from taking $r_1 + 1$). Consequently, $\alpha(u_{j,r_1}) = s_{j,r_1}$ (since $u_{j,r_1} c_j \in E_\varphi$).
  3. If $r_1 \ne r_0$: since $r_0 \in T_j(\sigma)$ and $\alpha(c_j) = r_1 + 1 \ne r_0 + 1$, recolouring $u_{j,r_0}$ to $s_{j,r_0}$ (if $\alpha(u_{j,r_0}) \ne s_{j,r_0}$) is valid (neighbour $v_{i(j,r_0)}$ has colour $\sigma(x_{i(j,r_0)}) \ne s_{j,r_0}$, and neighbour $c_j$ has colour $r_1 + 1 \notin \{0,1\}$). Then $c_j$ has no neighbour coloured $r_0 + 1$ (since $\alpha(u_{j,r_0}) = s_{j,r_0} \in \{0,1\}$ and all other $u_{j,r}$ have lists $\{s_{j,r}, r+1\}$ not containing $r_0+1$), so we may recolour $c_j$ from $r_1 + 1$ to $r_0 + 1$.
  4. Now $\alpha(c_j) = r_0 + 1$, which forces $\alpha(u_{j,r_0}) = s_{j,r_0} = \alpha^*(u_{j,r_0})$. For each $r \in T_j(\sigma) \setminus \{r_0\}$, if $\alpha(u_{j,r}) \ne r + 1$, recolour $u_{j,r}$ from $s_{j,r}$ to $r + 1$; this is valid because $v_{i(j,r)}$ has colour in $\{0, 1\}$ and $c_j$ has colour $r_0 + 1 \ne r + 1$. We arrive at $\alpha^*$.

Hence every $\alpha \in \mathcal{F}_j(\sigma)$ has a path to $\alpha^*$ in $\mathcal{G}_j(\sigma)$ (of length at most $k_j + 1 \le 4$), so $\mathcal{G}_j(\sigma)$ is connected. $\square$

#### Lemma 3 (Transition Compatibility)
If $\sigma, \sigma' \models \varphi$ differ on exactly one variable $x_i$ (so $\sigma'(x_i) = 1 - \sigma(x_i)$ and $\sigma'(x_{i'}) = \sigma(x_{i'})$ for all $i' \ne i$), then there exist $\alpha \in \mathcal{F}(\sigma)$ and $\alpha' \in \mathcal{F}(\sigma')$ that are adjacent in $\mathcal{C}_L(G_\varphi)$ (differing solely on $v_i$).

*Proof.* Define $\alpha \in \mathcal{F}(\sigma)$ clause-by-clause on each $W_j$ ($1 \le j \le m$) as follows:
- If $C_j$ does not contain variable $x_i$, pick any extension $\alpha|_{W_j} \in \mathcal{F}_j(\sigma) = \mathcal{F}_j(\sigma')$ (which exists by Lemma 1).
- If $C_j$ contains $x_i$, say at literal position $r \in \{1, \dots, k_j\}$ ($i(j,r) = i$):
  - $k_j = 1$ is impossible because $\sigma$ and $\sigma'$ cannot both satisfy $x_i \ne s_{j,1}$.
  - Thus $k_j \in \{2, 3\}$. Since both $\sigma \models C_j$ and $\sigma' \models C_j$, at least one of the two assignments has $\ell_{j,r} = \mathrm{FALSE}$, so that assignment must satisfy some other literal $\ell_{j,r'}$ ($r' \ne r$) of $C_j$. Because $x_{i(j,r')} \ne x_i$, both $\sigma$ and $\sigma'$ satisfy $\ell_{j,r'}$, i.e., $r' \in T_j(\sigma) \cap T_j(\sigma')$. Set
    $$\alpha(c_j) := r' + 1, \qquad \alpha(u_{j,r'}) := s_{j,r'}, \qquad \alpha(u_{j,q}) := q + 1 \;\; (\text{for all } q \ne r').$$
    As shown in Lemma 1, this is valid under both $\sigma$ and $\sigma'$; in particular, $\alpha(u_{j,r}) = r + 1 \notin \{0, 1\}$.

Therefore, in $\alpha$, every neighbour of $v_i$ across all clauses $C_j$ has colour in $\{2, 3, 4\}$, disjoint from $L(v_i) = \{0, 1\}$. Recolouring $v_i$ from $\sigma(x_i)$ to $\sigma'(x_i) = 1 - \sigma(x_i)$ produces a valid $L$-colouring $\alpha' \in \mathcal{F}(\sigma')$ adjacent to $\alpha$ in $\mathcal{C}_L(G_\varphi)$. $\square$

#### Theorem Proof ($G(\varphi)$ connected $\iff \mathcal{C}_L(G_\varphi)$ connected)
- ($\Rightarrow$) Suppose $G(\varphi)$ is connected. Let $\alpha, \beta \in V(\mathcal{C}_L(G_\varphi))$ be any two proper $L$-colourings, and let $\sigma_\alpha, \sigma_\beta \in \{0, 1\}^n$ be their restrictions to $\{v_1, \dots, v_n\}$. By Lemma 1, $\sigma_\alpha, \sigma_\beta \models \varphi$. Let $\sigma_\alpha = \sigma_0, \sigma_1, \dots, \sigma_t = \sigma_\beta$ be a path in $G(\varphi)$. By Lemma 3, for each $0 \le p < t$ there exist adjacent colourings $\gamma_p \in \mathcal{F}(\sigma_p)$ and $\delta_{p+1} \in \mathcal{F}(\sigma_{p+1})$. By Lemma 2, $\alpha$ connects to $\gamma_0$ inside $\mathcal{F}(\sigma_0)$, each $\delta_p$ connects to $\gamma_p$ inside $\mathcal{F}(\sigma_p)$, and $\delta_t$ connects to $\beta$ inside $\mathcal{F}(\sigma_t)$. Concatenating these paths gives a path from $\alpha$ to $\beta$ in $\mathcal{C}_L(G_\varphi)$.
- ($\Leftarrow$) Suppose $\mathcal{C}_L(G_\varphi)$ is connected, and let $\sigma, \sigma' \models \varphi$. By Lemma 1, there exist $\alpha \in \mathcal{F}(\sigma)$ and $\beta \in \mathcal{F}(\sigma')$. Let $\alpha = \eta_0, \eta_1, \dots, \eta_s = \beta$ be a path in $\mathcal{C}_L(G_\varphi)$, and let $\sigma_p$ be the restriction of $\eta_p$ to $\{v_1, \dots, v_n\}$. By Lemma 1, $\sigma_p \models \varphi$ for every $0 \le p \le s$. Moreover, for each step $\eta_p \to \eta_{p+1}$, either an internal vertex $w \in W_j$ was recoloured (so $\sigma_p = \sigma_{p+1}$), or some variable vertex $v_i$ was recoloured (so $\sigma_p$ and $\sigma_{p+1}$ differ in exactly one coordinate, forming an edge in $G(\varphi)$). Removing consecutive duplicates from $\sigma_0, \dots, \sigma_s$ yields a path from $\sigma$ to $\sigma'$ in $G(\varphi)$.

Thus $G_\varphi$ is $L$-list-mixing if and only if $G(\varphi)$ is connected. Since $\mathrm{Conn}(\mathcal{S}_3)$ is $\mathsf{PSPACE}$-complete [GKMP09, Lemma 3.6], **$3$-List-Colour-Mixing** (even on bipartite graphs with palette $\{0, 1, 2, 3, 4\}$) and **$k$-List-Colour-Mixing** for every fixed $k \ge 3$ are **$\mathsf{PSPACE}$-complete**. $\square$

---

## References

- [GKMP09] P. Gopalan, P. G. Kolaitis, E. N. Maneva, and C. H. Papadimitriou, *The Connectivity of Boolean Satisfiability: Computational and Structural Dichotomies*, SIAM J. Comput. 38(6):2330–2355 (2009) / ICALP 2006 / `arXiv:cs/0609072v2` (Lemma 3.6 / Lemma 9).
- [vdH13] J. van den Heuvel, *The Complexity of Change*, Surveys in Combinatorics 2013, LMS Lecture Note Series 409, pp. 127–160 / `arXiv:1312.2816v1` (Section 3.1).
