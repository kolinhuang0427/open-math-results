# Proof: The 0/1 Partial Permanent Is `#P`-Complete Under Many-One Reductions

**Theorem.** *Computing the $0/1$ partial permanent $\mathrm{per}^*(B)$ on square $\{0, 1\}$-matrices $B$ is $\sharp\mathsf{P}$-complete under polynomial-time many-one reductions (`Definition def:manyone` of `arXiv:0902.2300v2`, lines 303–305).*

---

## Proof

### 1. Membership in $\sharp\mathsf{P}$

Given $B \in \{0, 1\}^{N \times N}$, a polynomial-time nondeterministic Turing machine guesses a matrix $E \in \{0, 1\}^{N \times N}$ and accepts if and only if $E_{ij} \le B_{ij}$ for all $i, j \in [N]$ and every row and every column of $E$ contains at most one $1$. The accepting paths correspond bijectively to injective partial maps $\pi$ on $[N]$ with $\prod_{i \in \mathrm{dom}(\pi)} B_{i,\pi(i)} = 1$, so the number of accepting paths equals $\mathrm{per}^*(B)$. Hence the $0/1$ partial permanent belongs to $\sharp\mathsf{P}$.

---

### 2. Polynomial-Time Many-One Reduction $(\sigma, \tau)$ from the $0/1$ Permanent

Computing the permanent $\mathrm{per}(A)$ on $\{0, 1\}$-matrices $A$ is $\sharp\mathsf{P}$-complete under polynomial-time many-one reductions (Zankó 1991, cited as `[Z91]` in `arXiv:0902.2300v2` line 945). We construct a polynomial-time many-one reduction $(\sigma, \tau)$ from the $0/1$ permanent to the $0/1$ partial permanent: $\sigma$ maps any $n \times n$ matrix $A \in \{0, 1\}^{n \times n}$ to a square matrix $B_H \in \{0, 1\}^{N \times N}$, and $\tau : \mathbb{N} \to \mathbb{N}$ computes $\mathrm{per}(A) = \tau(\mathrm{per}^*(B_H))$ from the single integer $Y = \mathrm{per}^*(B_H)$.

Let $(F_k)_{k \ge 0}$ denote the Fibonacci sequence $F_0 = 0$, $F_1 = 1$, $F_{k+1} = F_k + F_{k-1}$. Let $P_r$ denote the simple path on $r$ vertices ($r \ge 0$), where $P_0$ is the empty graph. A standard recurrence shows that the number of matchings (of all sizes, including the empty matching) in $P_r$ is $F_{r+1}$: indeed, $P_0$ has $1 = F_1$ matching, $P_1$ has $1 = F_2$ matching, and for $r \ge 2$ the matchings of $P_r$ omitting its first vertex biject with matchings of $P_{r-1}$ while those covering its first vertex must include its first edge and biject with matchings of $P_{r-2}$, giving $F_r + F_{r-1} = F_{r+1}$.

#### Definition of $\sigma(A)$
For $n = 0$ (empty matrix, $\mathrm{per}(\emptyset) = 1$), set $\sigma(\emptyset) := (1) \in \{0, 1\}^{1 \times 1}$, which has $\mathrm{per}^*((1)) = 2$.

For $n \ge 1$ and $A \in \{0, 1\}^{n \times n}$, let $G = (L \sqcup R, E_G)$ be the bipartite graph with $|L| = |R| = n$, $L = \{u_1, \dots, u_n\}$, $R = \{v_1, \dots, v_n\}$, and edge $(u_i, v_j) \in E_G$ iff $A_{ij} = 1$. Set
$$s := n^2, \qquad t := 2s = 2n^2, \qquad N := n(s + 1) = n^3 + n.$$
Form a graph $H = (L' \sqcup R', E_H)$ from $G$ by attaching, for each $i \in \{1, \dots, n\}$, a private path of $t$ new vertices $w_{i,1} - w_{i,2} - \dots - w_{i,t}$ together with the edge $(u_i, w_{i,1})$. Assigning odd-indexed path vertices $\{w_{i, 2a-1} : 1 \le a \le s\}$ to $R'$ and even-indexed path vertices $\{w_{i, 2a} : 1 \le a \le s\}$ to $L'$ preserves bipartiteness and yields $|L'| = |R'| = n + ns = N$. Let $\sigma(A) := B_H \in \{0, 1\}^{N \times N}$ be the biadjacency matrix of $H$ with respect to $(L', R')$. Clearly $\sigma(A)$ is computable in time $O(N^2) = O(n^6)$.

#### Exact Matching Decomposition of $\mathrm{per}^*(B_H)$
Because $H$ is bipartite with biadjacency matrix $B_H$, injective partial maps $\pi$ on $[N]$ with $\prod_{i \in \mathrm{dom}(\pi)} (B_H)_{i,\pi(i)} = 1$ are in bijection with matchings of $H$, so $\mathrm{per}^*(B_H)$ equals the total number of matchings in $H$.

Every matching $\widehat{M}$ of $H$ restricts to a unique matching $M := \widehat{M} \cap E_G$ of $G$. Let $m_k(G)$ denote the number of $k$-edge matchings in $G$ ($0 \le k \le n$), noting $m_0(G) = 1$ and $m_n(G) = \mathrm{per}(A)$. Fix a $k$-edge matching $M$ in $G$, covering $k$ vertices of $L$ and leaving $n - k$ vertices of $L$ uncovered. Because the $n$ private paths $\{w_{i,1}, \dots, w_{i,t}\}$ are pairwise disjoint and attach to $G$ solely at $u_i$:
- If $u_i$ is **covered** by $M$, edge $(u_i, w_{i,1})$ cannot be chosen, so the available subgraph on $\{w_{i,1}, \dots, w_{i,t}\}$ is $P_t$, contributing $F_{t+1}$ matchings.
- If $u_i$ is **uncovered** by $M$, edge $(u_i, w_{i,1})$ remains available, so the available subgraph on $\{u_i, w_{i,1}, \dots, w_{i,t}\}$ is $P_{t+1}$, contributing $F_{t+2}$ matchings.

Multiplying across $i = 1, \dots, n$ and summing over all $M$ yields
$$\mathrm{per}^*(B_H) = \sum_{k=0}^{n} m_k(G) \, F_{2s+1}^k \, F_{2s+2}^{n-k}. \tag{1}$$

#### Bounds and Interval Separation
We verify three elementary bounds for all $n \ge 1$ (with $s = n^2$):
1. **Exponential growth & $F_{2n^2+2} > n!$:** For all $k \ge 0$, $F_{2(k+1)+2} = F_{2k+3} + F_{2k+2} = 2 F_{2k+2} + F_{2k+1} \ge 2 F_{2k+2}$ (since $F_4 = 3 \ge 2 \cdot 1 = 2 F_2$ at $k=0$). Inductively, $F_{2k+2} \ge 2^k$ for all $k \ge 1$. For $k = n^2$, $F_{2n^2+2} \ge 2^{n^2} > n^n \ge n!$ for every $n \ge 1$ (at $n=1$, $F_4 = 3 > 1$; for $n \ge 2$, $\log_2 n < n \implies n^n < 2^{n^2}$).
2. **Upper and lower bounds on $\mathrm{per}^*(B_H)$:** Since $m_0(G) = 1$ and $F_{2s+1} \le F_{2s+2}$, while every matching in $G$ matches each of the $n$ vertices of $L$ to either one of at most $n$ vertices of $R$ or nothing ($\sum_{k=0}^n m_k(G) \le (n+1)^n$), equation (1) gives
   $$L_n := F_{2n^2+2}^n \;\le\; \mathrm{per}^*(B_H) \;\le\; (n+1)^n F_{2n^2+2}^n =: U_n.$$
3. **Strict separation $U_n < L_{n+1}$:** Applying $F_{2(k+1)+2} \ge 2 F_{2k+2}$ a total of $(n+1)^2 - n^2 = 2n + 1$ times yields $F_{2(n+1)^2+2} \ge 2^{2n+1} F_{2n^2+2}$. Since $2^{2n+1} > n + 1$ for all $n \ge 1$ and $F_{2(n+1)^2+2} \ge 2^{(n+1)^2} \ge 16 > 1$,
   $$L_{n+1} = F_{2(n+1)^2+2}^{n+1} > \big(2^{2n+1} F_{2n^2+2}\big)^n > (n+1)^n F_{2n^2+2}^n = U_n.$$
   Thus the intervals $[L_n, U_n]$ for $n \ge 1$ are pairwise strictly disjoint, with $L_1 = 3 > 2 = \mathrm{per}^*(\sigma(\emptyset))$.

#### Congruence Extraction and Definition of $\tau(Y)$
Reducing (1) modulo $F_{2s+2}$, every term with $k < n$ carries at least one factor of $F_{2s+2}$ and vanishes, leaving
$$\mathrm{per}^*(B_H) \equiv m_n(G) \, F_{2s+1}^n = \mathrm{per}(A) \, F_{2s+1}^n \pmod{F_{2s+2}}.$$
By Cassini's identity $F_{m+1} F_{m-1} - F_m^2 = (-1)^m$ evaluated at $m = 2s + 1$ (odd), we have $F_{2s+1}^2 \equiv 1 \pmod{F_{2s+2}}$, so $F_{2s+1}^{-1} \equiv F_{2s+1} \pmod{F_{2s+2}}$. Since $0 \le \mathrm{per}(A) \le n! < F_{2s+2}$, it follows that
$$\mathrm{per}(A) = \big(\mathrm{per}^*(B_H) \cdot F_{2n^2+1}^n\big) \bmod F_{2n^2+2}.$$

Define $\tau : \mathbb{N} \to \mathbb{N}$ on an integer input $Y$ (encoded in binary, bit-length $b = \lfloor \log_2(\max(Y, 1)) \rfloor + 1$) as follows:
1. If $Y = 2$, return $1$ (corresponding to $n = 0$). If $Y < 3$, return $0$.
2. Increment $n = 1, 2, 3, \dots$, computing $F_{2n^2+2}$ and $L_n = F_{2n^2+2}^n$ iteratively, until $Y < L_{n+1}$. Because $L_n \ge 2^{n^3}$, this loop terminates at $n \le b^{1/3} + 1$.
3. If $Y > U_n$, return $0$; otherwise compute $F_{2n^2+1}$ and return $(Y \cdot F_{2n^2+1}^n) \bmod F_{2n^2+2}$.

All arithmetic in $\tau(Y)$ involves integers of $O(n^3) = O(b)$ bits over $O(n) = O(b^{1/3})$ iterations, hence runs in time $\mathrm{poly}(b)$. For every $\{0, 1\}$-matrix $A$, $\tau(\mathrm{per}^*(\sigma(A))) = \mathrm{per}(A)$ holds identically, proving that the $0/1$ partial permanent is $\sharp\mathsf{P}$-complete under many-one reductions. $\blacksquare$
