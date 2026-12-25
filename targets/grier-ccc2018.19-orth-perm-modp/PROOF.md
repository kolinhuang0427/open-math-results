# Proof: $\mathrm{Mod}_p\mathrm{P}$-Completeness of Orthogonal Matrix Permanents for Every Prime $p \ge 5$

**Theorem.** Let $p \ge 5$ be any fixed prime. The decision problem of testing $\mathrm{per}(L) \not\equiv 0 \pmod p$ for an input matrix $L \in \mathrm{SO}(n, \mathbb{F}_p)$ (and hence also for $L \in \mathrm{O}(n, \mathbb{F}_p)$) is $\mathrm{Mod}_p\mathrm{P}$-complete under polynomial-time many-one reductions (Grier–Schaeffer, CCC 2018, Def. 28), and the function problem of computing $\mathrm{per}(L) \bmod p$ is $\mathrm{Mod}_p\mathrm{P}$-hard under single-call scaling reductions $\mathrm{FP}^{\mathcal{O}[1]}$ (§1.1).

More precisely, given a 3-CNF formula $\phi$ on $N$ variables and $M$ clauses, one can construct in polynomial time (for fixed $p$) a dimension $m = O_p(N + M)$, a matrix $L \in \mathrm{SO}(m, \mathbb{F}_p)$, and an explicitly computed nonzero scalar $C \in \mathbb{F}_p^\times$ such that
$$
\mathrm{per}(L) \equiv C \cdot \#\mathrm{SAT}(\phi) \pmod{p}.
$$

---

## 1. Membership in $\mathrm{Mod}_p\mathrm{P}$

Computing $\mathrm{per}(L) \bmod p$ for any $L \in \mathbb{F}_p^{n \times n}$ is in $\mathrm{Mod}_p\mathrm{P}$ (Valiant 1979, cited as Theorem 8 in Grier–Schaeffer, CCC 2018): a nondeterministic polynomial-time Turing machine guesses a permutation $\pi \in S_n$, computes $r = \prod_{i=1}^n L_{i, \pi(i)} \bmod p \in \{0, 1, \dots, p-1\}$, and nondeterministically creates $r$ accepting leaves. The total number of accepting paths modulo $p$ is $\mathrm{per}(L) \bmod p$.

---

## 2. Reduction from $\#\mathrm{3\text{-}SAT} \bmod p$ to $\#\mathrm{IS} \bmod p$

It is standard (and follows directly from Cook–Levin's parsimonious reduction) that computing $\#\mathrm{SAT}(\phi) \bmod p$ for a 3-CNF formula $\phi$ is $\mathrm{Mod}_p\mathrm{P}$-complete under polynomial-time many-one reductions.

Given a 3-CNF formula $\phi$ on variables $x_1, \dots, x_N$ and clauses $C_1, \dots, C_M$:
- If $\phi$ contains an empty clause, then $\#\mathrm{SAT}(\phi) = 0$; replace $\phi$ by the fixed unsatisfiable formula $(x_1) \wedge (\neg x_1)$.
- Discard any tautological clause containing both $x_i$ and $\neg x_i$. For each remaining clause, deduplicate repeated literals so it is a disjunction of $1, 2,$ or $3$ distinct literals.

Build a simple undirected graph $G = (V, E)$ as follows:
1. **Variable gadgets:** For each variable $x_i$, add two literal vertices $u_i, \bar{u}_i$ connected by an edge $(u_i, \bar{u}_i)$, plus a clique $A_i \cong K_{p-1}$ with edges from every vertex in $A_i$ to both $u_i$ and $\bar{u}_i$.
2. **Clause gadgets:** For each remaining clause $C_j$, add a clique $B_j \cong K_{p-1}$ with edges from every vertex in $B_j$ to each distinct literal vertex occurring in $C_j$.

**Correctness.** Fix any subset $S \subseteq \{u_1, \bar{u}_1, \dots, u_N, \bar{u}_N\}$ that is independent on the variable edges $(u_i, \bar{u}_i)$ (so for each $i$, $(x_{u_i}, x_{\bar{u}_i}) \in \{(0,0), (0,1), (1,0)\}$, where $x_v = \mathbf{1}_{v \in S}$). Because the cliques $A_i, B_j$ have no edges between them, the number of extensions of $S$ to an independent set of $G$ factors as a product over all $A_i$ and $B_j$:
- For a clique $K_{p-1}$ adjacent to a set $T$ of literal vertices:
  - If some $v \in T$ has $x_v = 1$, no vertex of the clique can be chosen, giving exactly $1$ extension ($\emptyset$).
  - If every $v \in T$ has $x_v = 0$, either $\emptyset$ or any single vertex of the clique can be chosen (since $K_{p-1}$ is complete, no two vertices can be chosen), giving exactly $1 + (p - 1) = p \equiv 0 \pmod p$ extensions.
- Therefore, $S$ contributes $0 \pmod p$ unless for every $i$ exactly one of $u_i, \bar{u}_i$ is in $S$ (defining a Boolean assignment $x_i = x_{u_i}$) AND for every clause $C_j$ at least one literal of $C_j$ is set to $1$ (meaning the assignment satisfies $\phi$), in which case $S$ contributes $1$.

Hence
$$
\#\mathrm{IS}(G) \equiv \#\mathrm{SAT}(\phi) \pmod{p}.
$$
Moreover, $|V(G)| = 2N + (p-1)(N + M') = O_p(N + M)$ and $|E(G)| = O_p(N + M)$.

---

## 3. Division-Free Multi-Layer Permanent Composition over $\mathbb{F}_p$

To avoid square roots of factorials and any division by $p$ (which breaks naive Fock-space formulas once occupation numbers reach $p$), we use an exact polynomial identity valid in every commutative ring.

For an $m \times m$ matrix $A$, a tuple $s = (s_1, \dots, s_m) \in [m]^m$ with multiplicity vector $\vec{n} = (n_1, \dots, n_m)$ (where $n_k = |\{r : s_r = k\}|$), and a multiplicity vector $\vec{m} = (m_1, \dots, m_m)$ with $\sum_k m_k = m$, define the multiset permanent
$$
\widetilde{\mathrm{per}}(A_{\vec{n}, \vec{m}}) := \sum_{\substack{f : [m] \to [m] \\ \vec{m}(f) = \vec{m}}} \prod_{r=1}^m A_{s_r, f(r)},
$$
where $\vec{m}(f)_k = |f^{-1}(k)|$. This depends only on $\vec{n}$ and $\vec{m}$ (not on the ordering of $s$), is a polynomial over $\mathbb{Z}$ with no divisions, and satisfies
$$
\mathrm{per}(A_{s, t}) = \left(\prod_{k=1}^m m_k!\right) \widetilde{\mathrm{per}}(A_{\vec{n}, \vec{m}})
$$
for any tuple $t$ with $\vec{m}(t) = \vec{m}$.

**Lemma 1 (Division-free composition).** For any commutative ring $R$ and any $m \times m$ matrices $G^{(T)}, \dots, G^{(1)}$ over $R$, with $\vec{m}^{(0)} = \vec{m}^{(T)} = \mathbf{1} = (1, \dots, 1)$,
$$
\mathrm{per}\!\left(G^{(T)} \cdots G^{(1)}\right) = \sum_{\vec{m}^{(1)}, \dots, \vec{m}^{(T-1)}} \prod_{t=1}^T \widetilde{\mathrm{per}}\!\left(G^{(t)}_{\vec{m}^{(t)}, \vec{m}^{(t-1)}}\right),
$$
where the sum runs over all $\vec{m}^{(t)} \in \mathbb{Z}_{\ge 0}^m$ summing to $m$.

*Proof.* By induction on $T$. For $T = 1$, $\widetilde{\mathrm{per}}(G_{\mathbf{1}, \mathbf{1}}) = \mathrm{per}(G)$. For the inductive step (including $T = 2$ via $\vec{n} = \vec{k} = \mathbf{1}$, giving $\mathrm{per}(AB) = \sum_{\vec{m}} \widetilde{\mathrm{per}}(A_{\mathbf{1}, \vec{m}}) \, \widetilde{\mathrm{per}}(B_{\vec{m}, \mathbf{1}})$), it suffices to show that for any $m \times m$ matrices $A, B$ over $R$ and any multiplicity vectors $\vec{n}, \vec{k}$,
$$
\widetilde{\mathrm{per}}\!\left((AB)_{\vec{n}, \vec{k}}\right) = \sum_{\vec{m}} \widetilde{\mathrm{per}}(A_{\vec{n}, \vec{m}}) \, \widetilde{\mathrm{per}}(B_{\vec{m}, \vec{k}}).
$$
Indeed, fixing $s$ with $\vec{m}(s) = \vec{n}$ and expanding,
$$
\widetilde{\mathrm{per}}\!\left((AB)_{\vec{n}, \vec{k}}\right) = \sum_{h : \vec{m}(h) = \vec{k}} \prod_{r=1}^m \sum_{u=1}^m A_{s_r, u} B_{u, h(r)} = \sum_{f : [m] \to [m]} \left(\prod_{r=1}^m A_{s_r, f(r)}\right) \sum_{h : \vec{m}(h) = \vec{k}} \prod_{r=1}^m B_{f(r), h(r)}.
$$
For fixed $f$ with $\vec{m}(f) = \vec{m}$, pick any fixed ordering $w$ of the multiset $\vec{m}$ and a permutation $\sigma \in S_m$ with $f(\sigma(r)) = w_r$. Re-indexing $h'(r) := h(\sigma(r))$ preserves $\vec{m}(h') = \vec{k}$ and transforms the inner sum into $\sum_{h' : \vec{m}(h') = \vec{k}} \prod_{r=1}^m B_{w_r, h'(r)} = \widetilde{\mathrm{per}}(B_{\vec{m}, \vec{k}})$. Factoring it out and grouping $f$ by $\vec{m}(f) = \vec{m}$ yields $\sum_{\vec{m}} \widetilde{\mathrm{per}}(A_{\vec{n}, \vec{m}}) \widetilde{\mathrm{per}}(B_{\vec{m}, \vec{k}})$. No divisions are used anywhere. $\square$

**Block factorization.** If $G \in R^{m \times m}$ acts as a matrix $H$ on a subset $S \subseteq [m]$ and as the identity on $[m] \setminus S$, then $\widetilde{\mathrm{per}}(G_{\vec{n}, \vec{m}})$ vanishes unless $n_i = m_i$ for all $i \notin S$, in which case it equals $\widetilde{\mathrm{per}}(H_{\vec{n}|_S, \vec{m}|_S})$. (In particular, for any untouched mode $i$ with input $1$ and output $1$, the occupation number on mode $i$ is $1$ at every layer.)

Note that in our circuit below, for every nonzero term in Lemma 1, every occupation number satisfies $m_i^{(t)} \in \{0, 1, 2\}$. In particular, every $\widetilde{\mathrm{per}}$ value equals either $\mathrm{per}(H_{\vec{n}|_S, \vec{m}|_S})$ (when all input multiplicities in $S$ are $\le 1$) or $\frac{1}{2} \mathrm{per}(H_{\vec{n}|_S, \vec{m}|_S})$ (when a single input mode in $S$ has multiplicity $2$ and all others have multiplicity $\le 1$, well-defined since $2$ is invertible in $\mathbb{F}_p$ for every $p \ge 5$).

---

## 4. The Four Gadget Families in $\mathrm{SO}(k, \mathbb{F}_p)$

For each gadget $H$, we specify a matrix in $\mathrm{SO}(k, \mathbb{F}_p)$ (so $H H^T = I_k$ and $\det(H) = 1$). Every product of embeddings of $\mathrm{SO}(k, \mathbb{F}_p)$ matrices is automatically in $\mathrm{SO}(m, \mathbb{F}_p)$.

### 4.1 Encoding Gadget $E \in \mathrm{SO}(4, \mathbb{F}_p)$ (All $p \ge 5$)

Let
$$
E := \frac{1}{6} \begin{pmatrix}
-3 & -3 & -3 & -3 \\
 5 & -1 & -1 & -3 \\
-1 &  5 & -1 & -3 \\
-1 & -1 &  5 & -3
\end{pmatrix} \in \mathrm{SO}(4, \mathbb{Z}[1/6]).
$$
This is the Householder reflection $I_4 - \frac{2}{12} v v^T$ for $v = (1,1,1,3)$ with row $3$ moved to row $0$ (an odd cyclic shift of $4$ rows, flipping $\det$ from $-1$ to $+1$). Since $6 = 2 \cdot 3$ is invertible in $\mathbb{F}_p$ for every $p \ge 5$, $E$ defines a matrix in $\mathrm{SO}(4, \mathbb{F}_p)$ for every $p \ge 5$.

Let $E$ act on modes $(u, d_u, a_1, a_2)$ with input $(1,1,1,1)$ and ancillas $a_1, a_2$ never touched again (hence forced to output $(1,1)$). Then $n_u + n_{d_u} = 2$, so $(n_u, n_{d_u}) \in \{(2,0), (1,1), (0,2)\}$, and since the input multiplicities are all $1$, $\widetilde{\mathrm{per}}(E_{\vec{n}, \mathbf{1}}) = \mathrm{per}(E_{\vec{n}, \mathbf{1}})$:
- $(2,0,1,1)$: $c_{20} = \mathrm{per}(E_{[0,0,2,3], [0,1,2,3]}) = 0$;
- $(1,1,1,1)$: $c_{11} = \mathrm{per}(E) = \frac{72}{1296} = \frac{1}{18} \in \mathbb{F}_p^\times$;
- $(0,2,1,1)$: $c_{02} = \mathrm{per}(E_{[1,1,2,3], [0,1,2,3]}) = \frac{-576}{1296} = -\frac{4}{9} \in \mathbb{F}_p^\times$.

Thus $E$ prepares only the two logical states $x_u = 0 \leftrightarrow (n_u, n_{d_u}) = (0,2)$ (amplitude $c_{02}$) and $x_u = 1 \leftrightarrow (n_u, n_{d_u}) = (1,1)$ (amplitude $c_{11}$), killing $(2,0)$ identically.

### 4.2 Decoding Gadget $D \in \mathrm{SO}(k, \mathbb{F}_p)$ (All $p \ge 5$)

- **For all $p \ge 11$ ($k = 2$):** Let
  $$
  D := \frac{1}{5} \begin{pmatrix} -3 & 4 \\ -4 & -3 \end{pmatrix} \in \mathrm{SO}(2, \mathbb{Z}[1/5]).
  $$
  Acting on $(u, d_u)$ with output $(1,1)$:
  - Input $(0,2)$: $\widetilde{\mathrm{per}}(D_{(1,1), (0,2)}) = \frac{1}{2} \mathrm{per}(D_{[0,1],[1,1]}) = D_{0,1} D_{1,1} = -\frac{12}{25} \in \mathbb{F}_p^\times$.
  - Input $(1,1)$: $\widetilde{\mathrm{per}}(D_{(1,1), (1,1)}) = \mathrm{per}(D) = \frac{9 - 16}{25} = -\frac{7}{25} \in \mathbb{F}_p^\times$.
  Combined with $E$, the logical weights are $w_0^{\mathrm{ED}} = c_{02} \cdot (-\frac{12}{25}) = \frac{16}{75} \in \mathbb{F}_p^\times$ and $w_1^{\mathrm{ED}} = c_{11} \cdot (-\frac{7}{25}) = -\frac{7}{450} \in \mathbb{F}_p^\times$.
- **For $p = 5$ ($k = 3$):** Let $D_5 = \begin{pmatrix} 1 & 1 & 2 \\ 1 & 2 & 1 \\ 2 & 1 & 1 \end{pmatrix} \in \mathrm{SO}(3, \mathbb{F}_5)$ (verified $D_5 D_5^T = I_3$, $\det(D_5) = 1$). Acting on $(u, d_u, a_D)$ with fresh untouched ancilla $a_D$ (input $1$, output $1$), we obtain $\widetilde{\mathrm{per}}((D_5)_{(1,1,1),(0,2,1)}) = 2 \in \mathbb{F}_5^\times$ and $\widetilde{\mathrm{per}}((D_5)_{(1,1,1),(1,1,1)}) = 1 \in \mathbb{F}_5^\times$, so $w_0^{\mathrm{ED}} = 4 \cdot 2 \equiv 3 \in \mathbb{F}_5^\times$ and $w_1^{\mathrm{ED}} = 2 \cdot 1 = 2 \in \mathbb{F}_5^\times$.
- **For $p = 7$ ($k = 3$):** Let $D_7 = \begin{pmatrix} 2 & 3 & 3 \\ 3 & 3 & 2 \\ 4 & 5 & 4 \end{pmatrix} \in \mathrm{SO}(3, \mathbb{F}_7)$ (verified $D_7 D_7^T = I_3$, $\det(D_7) = 1$). We obtain $\widetilde{\mathrm{per}}((D_7)_{(1,1,1),(0,2,1)}) = 6 \in \mathbb{F}_7^\times$ and $\widetilde{\mathrm{per}}((D_7)_{(1,1,1),(1,1,1)}) = 3 \in \mathbb{F}_7^\times$, so $w_0^{\mathrm{ED}} = 5 \cdot 6 \equiv 2 \in \mathbb{F}_7^\times$ and $w_1^{\mathrm{ED}} = 2 \cdot 3 = 6 \in \mathbb{F}_7^\times$.

*(In all cases, note that $d_u$ is untouched between $E$ and $D$, and the edge and weight layers below preserve $n_u \in \{0, 1\}$ individually, so mode $u$ carries the exact same Boolean value $x_u \in \{0, 1\}$ from $E$ to $D$.)*

### 4.3 Interaction Gadget $V \in \mathrm{SO}(k, \mathbb{F}_p)$ (All $p \ge 5$)

For any integer $t$ with $t^2 + 2 \not\equiv 0 \pmod p$, put $u = t^2 - 2$, $a = 2t$, $b = -2t$, and $s = t^2 + 2$. Note that $u^2 + a^2 + b^2 = (t^2 - 2)^2 + 8t^2 = (t^2 + 2)^2 = s^2$, so
$$
V(t) := \frac{1}{s} \begin{pmatrix}
u & 0 & -a & -b \\
0 & u & -b & a \\
b & -a & 0 & u \\
-a & -b & -u & 0
\end{pmatrix} \in \mathrm{SO}(4, \mathbb{Q})
$$
is well-defined in $\mathrm{SO}(4, \mathbb{F}_p)$ (exact orthogonality and $\det(V(t)) = 1$ follow algebraically and are verified identically over $\mathbb{Z}$ in `verify.py`).

Let $V(t)$ act on $(x, y, a_1, a_2)$ with fresh untouched ancillas $a_1, a_2$ (input $(1,1)$, output $(1,1)$). On input $(n_x, n_y) \in \{0,1\}^2$, photon conservation forces output $(m_x, m_y)$ with $m_x + m_y = n_x + n_y \le 2$. All six off-diagonal transitions vanish identically over $\mathbb{Q}$:
$$
\widetilde{\mathrm{per}}(V(t)_{(m_x,m_y,1,1),(n_x,n_y,1,1)}) = 0
\quad \text{for } ((m_x,m_y),(n_x,n_y)) \in \{((1,0),(0,1)), ((0,1),(1,0)), ((2,0),(1,1)), ((0,2),(1,1)), ((1,1),(2,0)), ((1,1),(0,2))\}.
$$
(The inputs $(2,0)$ and $(0,2)$ never occur since $n_x, n_y \in \{0,1\}$; we include the reverse transitions for completeness.) Thus $V(t)$ acts diagonally on $(x, y) \in \{0,1\}^2$, strictly preserving $(n_x, n_y)$, with diagonal amplitudes $a_{n_x, n_y}$:
- **For $t = 2$ ($s = 6$, valid for all $p \ge 5$):**
  $$
  a_{00} = -\frac{1}{9}, \quad a_{01} = a_{10} = \frac{7}{27}, \quad a_{11} = \frac{5}{27}, \qquad \omega := \frac{a_{00} a_{11}}{a_{01} a_{10}} = -\frac{15}{49}.
  $$
  - At **$p = 5$**: $a_{00} \equiv a_{01} \equiv a_{10} \equiv 1 \pmod 5$ and $a_{11} \equiv 0 \pmod 5$, an exact `NAND` gate!
  - For **all $p \ge 11, p \neq 17$**: $a_{00}, a_{01}, a_{10}, a_{11} \in \mathbb{F}_p^\times$ (numerators/denominators only have prime factors $2, 3, 5, 7$), $\omega \not\equiv 0 \pmod p$ (numerator $-15$), $\omega - 1 = -\frac{64}{49} \not\equiv 0 \pmod p$ (numerator $-2^6$), and $\omega + 1 = \frac{34}{49} \not\equiv 0 \pmod p$ (numerator $2 \cdot 17$). Hence $\omega \notin \{0, 1, -1\} \pmod p$!
- **For $p = 17$ ($t = 5, s = 27 \equiv 10 \pmod{17}$):** $a_{00} \equiv 1$, $a_{01} \equiv a_{10} \equiv 12$, $a_{11} \equiv 12 \pmod{17}$ (all nonzero), and $\omega \equiv 10 \notin \{0, 1, -1\} \pmod{17}$.
- **For $p = 7$ ($k = 5$):** Take
  $$
  V_7 := \begin{pmatrix}
  3 & 0 & 6 & 6 & 5 \\
  0 & 2 & 3 & 4 & 0 \\
  1 & 4 & 0 & 5 & 6 \\
  1 & 3 & 5 & 0 & 6 \\
  5 & 0 & 1 & 1 & 3
  \end{pmatrix} \in \mathrm{SO}(5, \mathbb{F}_7)
  $$
  (verified $V_7 V_7^T = I_5$, $\det(V_7) = 1$ in `verify.py`). On $(x, y, a_1, a_2, a_3)$ with fresh untouched ancillas $(a_1, a_2, a_3)$ starting and ending in $(1,1,1)$, all six off-diagonal transitions vanish and $a_{00} = 2, a_{01} = 1, a_{10} = 5, a_{11} = 4 \in \mathbb{F}_7^\times$, with $\omega = \frac{2 \cdot 4}{1 \cdot 5} \equiv 3 \notin \{0, 1, -1\} \pmod 7$.

### 4.4 Vertex-Weight Gadgets $W \in \mathrm{SO}(k, \mathbb{F}_p)$ and Generation of $\mathbb{F}_p^\times$

If a matrix $W \in \mathrm{SO}(k, \mathbb{F}_p)$ acts on $(u, a_1, \dots, a_{k-1})$ where $a_1, \dots, a_{k-1}$ are fresh untouched ancillas starting and ending in $1^{k-1}$, then photon conservation forces $n_u' = n_u \in \{0, 1\}$, multiplying the amplitude by $w_0 = \mathrm{per}(W_{[1..k-1],[1..k-1]})$ if $n_u = 0$ and by $w_1 = \mathrm{per}(W)$ if $n_u = 1$. Whenever $w_0, w_1 \in \mathbb{F}_p^\times$, this realizes a vertex weight ratio $\lambda(W) = w_1 / w_0 \in \mathbb{F}_p^\times$ (absorbing the overall nonzero factor $w_0$ into the constant $C$).

Let $\Lambda_p \subseteq \mathbb{F}_p^\times$ be the set of ratios realized by our family below.

**Lemma 2 (Generation of $\mathbb{F}_p^\times$).** For every prime $p \ge 5$, $\langle \Lambda_p \rangle = \mathbb{F}_p^\times$.

*Proof.* We treat three cases:

1. **$p \in \{5, 7\}$ (Householder family $H(1, b, c) \in \mathrm{SO}(3, \mathbb{F}_p)$):**
   For $(b, c) \in \mathbb{F}_p^2$ with $s = 1 + b^2 + c^2 \neq 0$, let $H(1, b, c) = I_3 - \frac{2}{s} v v^T$ for $v = (1, b, c)$, with row $2$ negated so $\det = 1$ (negating row $2$ multiplies both $w_0$ and $w_1$ by $-1$, leaving $w_1/w_0$ unchanged). Setting $x = b^2 + c^2$ and $z = b^2 c^2$, direct expansion of $I_3 - \frac{2}{s} v v^T$ (prior to negating row $2$) gives
   $$
   w_0 = \frac{1 - x^2 + 8z}{s^2}, \qquad w_1 = \frac{(x - 5)(1 - x^2 + 8z) + 4s}{s^3}.
   $$
   Explicitly, at $p = 5$ we obtain $\Lambda_5 = \{3, 4\}$ (so $3$ generates $\mathbb{F}_5^\times$), and at $p = 7$ we obtain $\Lambda_7 = \{3, 4, 6\}$ (so $3$ generates $\mathbb{F}_7^\times$), both verified directly in `verify.py`.

2. **All $p \ge 11$ (left-quaternion family $Q(a, b, c, d) \in \mathrm{SO}(4, \mathbb{F}_p)$):**
   For $(a, b, c, d) \in \mathbb{F}_p^4$ with $s := a^2 + b^2 + c^2 + d^2 = 1$, define
   $$
   Q(a, b, c, d) := \begin{pmatrix}
   a & b & c & d \\
   -b & a & -d & c \\
   -c & d & a & -b \\
   -d & -c & b & a
   \end{pmatrix} \in \mathrm{SO}(4, \mathbb{F}_p).
   $$
   Indeed $Q Q^T = s I_4 = I_4$ and $\det(Q) = s^2 = 1$. Setting $A = a^2, B = b^2, C = c^2, D = d^2$, direct expansion gives the exact polynomial identities (verified in `verify.py`):
   $$
   w_0 = a(2A - 1), \qquad w_1 = (2A - 1)^2 - 4(BC + BD + CD).
   $$

   - **Subcase 2a: $p \equiv 3 \pmod 4$, $p \ge 11$.**
     The circle $x^2 + y^2 = -1$ over $\mathbb{F}_p$ has $p - \left(\frac{-1}{p}\right) = p + 1 \ge 12$ solutions. The equation $x^2 y^2 = 1$ with $x^2 + y^2 = -1$ implies $(x^2)^2 + x^2 + 1 = 0$, which has at most $2$ solutions for $x^2$, each giving at most $2$ choices for $x$ and at most $2$ choices for $y$ (since $y^2 = -1 - x^2$), hence at most $8$ pairs $(x, y) \in \mathbb{F}_p^2$. Since $p + 1 \ge 12 > 8$, a solution $(x_0, y_0)$ with $x_0^2 + y_0^2 = -1$ and $x_0^2 y_0^2 \neq 1$ always exists.
     Set $(a, b, c, d) = (1, t x_0, t y_0, t)$ for $t \in \mathbb{F}_p$. Then $s = 1 + t^2(x_0^2 + y_0^2 + 1) = 1$, $w_0 = 1$, and since $B + C + D = 0$,
     $$
     w_1 = 1 - 4\bigl(x_0^2 y_0^2 + x_0^2 + y_0^2\bigr) t^4 = 1 + 4(1 - x_0^2 y_0^2) t^4.
     $$
     Let $\kappa := 4(1 - x_0^2 y_0^2) \in \mathbb{F}_p^\times$. Since $p \equiv 3 \pmod 4$, $\gcd(2, (p-1)/2) = 1$, so $t^4$ ranges over all nonzero squares $Q_p = (\mathbb{F}_p^\times)^2$ as $t$ runs over $\mathbb{F}_p^\times$. Thus $\Lambda_p \supseteq S_\kappa := (\{1\} \cup (1 + \kappa Q_p)) \setminus \{0\}$, which has size $|S_\kappa| \ge \frac{p+1}{2} - 1 = \frac{p-1}{2}$.
     Suppose for contradiction that $H := \langle S_\kappa \rangle$ is a proper subgroup of $\mathbb{F}_p^\times$. By Lagrange's theorem, $|H| \le \frac{p-1}{2}$, forcing $|S_\kappa| = |H| = \frac{p-1}{2}$. Since $\mathbb{F}_p^\times$ is cyclic, its unique subgroup of index $2$ is $Q_p$, so $S_\kappa = Q_p$ and $-\kappa^{-1} \in Q_p$ (so that $0 \in 1 + \kappa Q_p$). Multiplying $1 + \kappa Q_p \subseteq Q_p \cup \{0\}$ by $\kappa^{-1} \in -Q_p$ yields $\kappa^{-1} + Q_p \subseteq -Q_p \cup \{0\}$, and multiplying by $-1$ yields $(-\kappa^{-1}) - Q_p \subseteq Q_p \cup \{0\}$. Dividing by $(-\kappa^{-1}) \in Q_p$ shows that $1 - u \in Q_p \cup \{0\}$ for all $u \in Q_p$. Pick any $u \in Q_p \setminus \{1\}$ (which exists since $|Q_p| = \frac{p-1}{2} \ge 5$). Then $u^{-1} \in Q_p \setminus \{1\}$ as well, so both $1 - u \in Q_p$ and $1 - u^{-1} \in Q_p$. Hence $-1 = u (1 - u^{-1}) / (1 - u) \in Q_p$, contradicting $p \equiv 3 \pmod 4$. Therefore $\langle \Lambda_p \rangle = \mathbb{F}_p^\times$.

   - **Subcase 2b: $p \equiv 1 \pmod 4$, $p \ge 13$.**
     Since $-1$ is a square in $\mathbb{F}_p$, choose $i \in \mathbb{F}_p$ with $i^2 = -1$. For any $(a, b) \in \mathbb{F}_p^2$ with $a^2 + b^2 = 1$ and $a(2a^2 - 1) \neq 0$, and any $u \in \mathbb{F}_p$, set $(c, d) = (u, i u)$. Then $s = a^2 + b^2 + u^2 - u^2 = 1$, $w_0 = a(2a^2 - 1) \neq 0$, and since $C + D = 0$ and $CD = -u^4$,
     $$
     w_1 = (2a^2 - 1)^2 + 4 u^4, \qquad \lambda(a, u) = \frac{2a^2 - 1}{a} + \frac{4}{a(2a^2 - 1)} u^4.
     $$
     For the finite list $p \in \{13, 17, 29, 37, 41\}$, we verify directly in `verify.py` that $\langle \Lambda_p \rangle = \mathbb{F}_p^\times$ (in fact $\Lambda_p = \mathbb{F}_p^\times$).

     Now assume $p \ge 53$, and suppose for contradiction that $H := \langle \Lambda_p \rangle$ is a proper subgroup of $\mathbb{F}_p^\times$ of index $d = [\mathbb{F}_p^\times : H] \ge 2$. Taking $a = \pm 1, b = 0$ gives $S(1) := (\{1\} \cup (1 + 4 H_4)) \setminus \{0\} \subseteq H$ and $-S(1) = S(-1) \subseteq H$, where $H_4 = (\mathbb{F}_p^\times)^4$ has size $\frac{p-1}{4}$. Thus $-1 \in H$ and $|H| \ge |S(1)| \ge \frac{p-1}{4}$, so $d \le 4$, i.e., $d \in \{2, 3, 4\}$.
     - **If $d = 4$:** Then $|H| = |S(1)| = \frac{p-1}{4}$, so $H = H_4$ (the unique subgroup of index $4$ in $\mathbb{F}_p^\times$), $-1 \in H_4$, and $-1/4 \in H_4$. Consequently $4 = (-1)/(-1/4) \in H_4$ and $-4 \in H_4$, so $4 H_4 = -H_4$ and thus $1 - H_4 = 1 + 4 H_4 \subseteq H_4 \cup \{0\}$, i.e., $1 - u \in H_4 \cup \{0\}$ for all $u \in H_4$. For any $x, y \in H_4$, since $-x^{-1} y \in H_4$, we get $x + y = x(1 - (-x^{-1} y)) \in H_4 \cup \{0\}$. Thus $H_4 \cup \{0\}$ is closed under addition and contains $1$, forcing $H_4 \cup \{0\} = \mathbb{F}_p$, contradicting $|H_4| = \frac{p-1}{4} < p - 1$.
     - **If $d \in \{2, 3\}$:** Note that $3 \mid (p - 1)$ when $d = 3$. Let $\chi$ be a nontrivial multiplicative character of $\mathbb{F}_p^\times$ of order $d$ that is trivial on $H$ (with $\chi(0) = 0$). Using the rational parameterization $a = \frac{1 - t^2}{1 + t^2}, b = \frac{2t}{1 + t^2}$ (valid for all $t \in \mathbb{F}_p$ with $1 + t^2 \neq 0$) and taking $u = 0$, we obtain
       $$
       \lambda(a, 0) = \frac{2a^2 - 1}{a} = \frac{t^4 - 6t^2 + 1}{1 - t^4} \in H
       $$
       for every $t \in \mathbb{F}_p$ such that $f_2(t) := (1 - t^4)(t^4 - 6t^2 + 1) \neq 0$.
       Over $\overline{\mathbb{F}_p}$ (since $p \ge 5$), $1 - t^4$ has $4$ distinct roots (derivative $-4t^3$ vanishes only at $t=0$), $t^4 - 6t^2 + 1$ has $4$ distinct roots (as a quadratic in $t^2$, its discriminant is $32 \neq 0$ and constant term is $1 \neq 0$), and the two factors share no root (if $t^4 = 1$ and $t^4 - 6t^2 + 1 = 0$, then $3t^2 = 1$, hence $9 = 9t^4 = 1$, i.e. $8 = 0$, impossible). Thus $f_2$ has exactly $8$ distinct roots in $\overline{\mathbb{F}_p}$.
       - For **$d = 2$**: $\chi(t^4 - 6t^2 + 1)\chi(1 - t^4)^{-1} = \chi(f_2(t)) = 1$ for all $t \in \mathbb{F}_p$ with $f_2(t) \neq 0$, so $\sum_{t \in \mathbb{F}_p} \chi(f_2(t)) \ge p - 8$. The smooth projective model of $y^2 = f_2(t)$ has $8$ totally ramified finite branch points ($e = 2$) and $2$ unramified $\mathbb{F}_p$-rational points at $\infty$ (since the leading coefficient $-1$ is a square for $p \equiv 1 \pmod 4$). By Riemann–Hurwitz, $2g - 2 = 2(-2) + 8 = 4$, so $g = 3$. By the Hasse–Weil bound, $|N - (p + 1)| \le 6\sqrt{p}$, where $N = p + 2 + \sum_{t \in \mathbb{F}_p} \chi(f_2(t))$. Hence
         $$
         p - 8 \le \sum_{t \in \mathbb{F}_p} \chi(f_2(t)) \le 6\sqrt{p} + 1 \implies p - 9 \le 6\sqrt{p}.
         $$
       - For **$d = 3$**: $\chi(\lambda(a, 0)) = \chi(g_3(t)) = 1$ where $g_3(t) := (t^4 - 6t^2 + 1)(1 - t^4)^2$ is monic of degree $12$ with the same $8$ distinct roots (four of multiplicity $1$, four of multiplicity $2$). Thus $\operatorname{Re}\sum_{t \in \mathbb{F}_p} \chi(g_3(t)) \ge p - 8$. The smooth projective model of $y^3 = g_3(t)$ has $8$ totally ramified finite branch points ($e = 3$, each contributing $e - 1 = 2$) and $3$ unramified $\mathbb{F}_p$-rational points at $\infty$ (since $\deg g_3 = 12 \equiv 0 \pmod 3$ and leading coefficient $+1$ is a cube). By Riemann–Hurwitz, $2g - 2 = 3(-2) + 16 = 10$, so $g = 6$. By the Hasse–Weil bound, $|N - (p + 1)| \le 12\sqrt{p}$, where $N = p + 3 + 2\operatorname{Re}\sum_{t \in \mathbb{F}_p} \chi(g_3(t))$. Hence
         $$
         p - 8 \le \operatorname{Re}\sum_{t \in \mathbb{F}_p} \chi(g_3(t)) \le 6\sqrt{p} + 1 \implies p - 9 \le 6\sqrt{p}.
         $$
       In both cases, $p - 9 \le 6\sqrt{p}$ fails for every $p \ge 53$: at $p = 53$, $(53 - 9)^2 = 1936 > 1908 = 36 \cdot 53$, and the derivative of $(p-9)^2 - 36p$ is $2(p - 27) > 0$ for all $p > 27$. Contradiction!

   Therefore $\langle \Lambda_p \rangle = \mathbb{F}_p^\times$ for every prime $p \ge 5$. $\square$

*(Since $p$ is fixed, every element $\lambda \in \mathbb{F}_p^\times$ can be written as a product of at most $p - 2$ elements of $\Lambda_p$, found in $O_p(1)$ time by BFS in $\mathbb{F}_p^\times$.)*

---

## 5. Assembly of $L \in \mathrm{SO}(m, \mathbb{F}_p)$

Given the graph $G = (V, E)$ from Section 2 with $|V| = n$:

- **If $p = 5$:** Set $V_{\mathrm{all}} = V$ and $E_{\mathrm{all}} = E$. Since $V(2) \bmod 5$ has $a_{00} = a_{01} = a_{10} = 1$ and $a_{11} = 0$, each edge $(u, v) \in E$ contributes $\mathbf{1}[x_u x_v = 0]$ directly. Each vertex $u \in V_{\mathrm{all}}$ requires compensating weight ratio $r_u = (w_1^{\mathrm{ED}} / w_0^{\mathrm{ED}})^{-1} \in \mathbb{F}_5^\times$. The overall nonzero constant is $C = (w_0^{\mathrm{ED}})^{|V|} \cdot \prod_u \prod_{W \in \mathcal{W}_u} w_0(W) \in \mathbb{F}_5^\times$.

- **If $p \ge 7$:** For each edge $e = (u, v) \in E$, introduce a fresh gadget vertex $z_e$. Set $V_{\mathrm{all}} = V \sqcup \{z_e : e \in E\}$ and $E_{\mathrm{all}} = \{(u, z_e), (v, z_e) : e = (u, v) \in E\}$. Factor the diagonal amplitudes of our chosen $V$ gadget as
  $$
  a_{x, y} = a_{00} \cdot \alpha_1^x \alpha_2^y \cdot \omega^{xy},
  \qquad \alpha_1 := a_{10}/a_{00}, \quad \alpha_2 := a_{01}/a_{00}, \quad \omega := \frac{a_{00} a_{11}}{a_{01} a_{10}} \notin \{0, 1, -1\}.
  $$
  Set $\gamma := \frac{\omega}{\omega + 1} \in \mathbb{F}_p^\times$ and $f_{\mathrm{edge}} := 1 - \omega^{-2} = \omega^{-2}(\omega - 1)(\omega + 1) \in \mathbb{F}_p^\times$. Assign each $u \in V$ the compensating weight ratio
  $$
  r_u := \left( \frac{w_1^{\mathrm{ED}}}{w_0^{\mathrm{ED}}} \cdot (\alpha_1 \gamma)^{\deg_G(u)} \right)^{-1} \in \mathbb{F}_p^\times,
  $$
  and each $z_e$ ($e \in E$) the compensating weight ratio
  $$
  r_{z_e} := \left(-\omega^{-2}\right) \cdot \left( \frac{w_1^{\mathrm{ED}}}{w_0^{\mathrm{ED}}} \cdot \alpha_2^2 \right)^{-1} \in \mathbb{F}_p^\times.
  $$
  For each edge $e = (u, v) \in E$, summing over $x_{z_e} \in \{0, 1\}$ gives
  $$
  \sum_{x_{z_e} \in \{0, 1\}} (-\omega^{-2})^{x_{z_e}} \omega^{(x_u + x_v) x_{z_e}} = 1 - \omega^{x_u + x_v - 2} =
  \begin{cases}
  1 - \omega^{-2} = f_{\mathrm{edge}} & (x_u, x_v) = (0, 0), \\
  1 - \omega^{-1} = f_{\mathrm{edge}} \cdot \gamma & (x_u, x_v) \in \{(0, 1), (1, 0)\}, \\
  1 - 1 = 0 & (x_u, x_v) = (1, 1),
  \end{cases}
  $$
  i.e., $f_{\mathrm{edge}} \cdot \gamma^{x_u + x_v} \cdot \mathbf{1}[x_u x_v = 0]$. The factors $\gamma^{x_u}$ and $\alpha_1^{x_u}$ cancel against $r_u$ (across all $\deg_G(u)$ incident edges), and $\alpha_2^{2 x_{z_e}}$ cancels against $r_{z_e}$.

**Modes and layers.** Allocate disjoint modes:
- one variable mode $u$ and one dump mode $d_u$ for every $u \in V_{\mathrm{all}}$;
- two fresh ancilla modes for every $E$ gate (one per $u \in V_{\mathrm{all}}$);
- one fresh ancilla mode for every $D$ gate if $p \in \{5, 7\}$ (none if $p \ge 11$);
- $k_V - 2$ fresh ancilla modes for every $V$ gate (one per $(x, y) \in E_{\mathrm{all}}$);
- $k_W - 1$ fresh ancilla modes for every weight gadget $W \in \mathcal{W}_u$ realizing $r_u = \prod_{W \in \mathcal{W}_u} \lambda(W)$ (for every $u \in V_{\mathrm{all}}$).

Define $L := L_{\mathrm{dec}} L_{\mathrm{wt}} L_{\mathrm{edge}} L_{\mathrm{enc}} \in \mathrm{SO}(m, \mathbb{F}_p)$ as the product of:
1. $L_{\mathrm{enc}}$: apply $E$ to $(u, d_u, e_{u,1}, e_{u,2})$ for each $u \in V_{\mathrm{all}}$;
2. $L_{\mathrm{edge}}$: sequentially apply $V$ to $(x, y, v_{e,1}, \dots, v_{e,k_V - 2})$ for each $(x, y) \in E_{\mathrm{all}}$;
3. $L_{\mathrm{wt}}$: sequentially apply each $W \in \mathcal{W}_u$ to $(u, w_{W,1}, \dots, w_{W,k_W - 1})$ for each $u \in V_{\mathrm{all}}$;
4. $L_{\mathrm{dec}}$: apply $D$ to $(u, d_u)$ (or $(u, d_u, d_u^{\mathrm{anc}})$ for $p \in \{5, 7\}$) for each $u \in V_{\mathrm{all}}$.

**Exact evaluation by Lemma 1.**
- Every ancilla mode of $E$, $V$, $W$, and $D$ is touched by exactly one gate in the entire product, so its occupation number is forced to $1$ on both sides of that gate.
- In $L_{\mathrm{enc}}$, each $(u, d_u)$ exits in $(0, 2)$ (logical $x_u = 0$, factor $c_{02}$) or $(1, 1)$ (logical $x_u = 1$, factor $c_{11}$), since $c_{20} = 0$.
- In $L_{\mathrm{edge}}$, each $V$ gate receives inputs in $\{0, 1\}^2$, so by Section 4.3 it strictly preserves $(n_x, n_y) \in \{0, 1\}^2$ and multiplies by $a_{x, y}$.
- In $L_{\mathrm{wt}}$, each $W$ gate preserves $n_u \in \{0, 1\}$ and multiplies by $w_0(W) \lambda(W)^{x_u}$.
- In $L_{\mathrm{dec}}$, each $D$ gate receives $(0, 2)$ (for $x_u = 0$, factor $\widetilde{\mathrm{per}}(D_{(1,1),(0,2)})$) or $(1, 1)$ (for $x_u = 1$, factor $\widetilde{\mathrm{per}}(D_{(1,1),(1,1)})$) and outputs $(1, 1)$.

Multiplying out and summing over all $\vec{x} \in \{0, 1\}^{V_{\mathrm{all}}}$ yields
$$
\mathrm{per}(L) \equiv C \cdot \sum_{\vec{x} \in \{0,1\}^V} \prod_{(u,v) \in E} \mathbf{1}[x_u x_v = 0] = C \cdot \#\mathrm{IS}(G) \equiv C \cdot \#\mathrm{SAT}(\phi) \pmod{p},
$$
where $C \in \mathbb{F}_p^\times$ is the product of:
- $(w_0^{\mathrm{ED}})^{|V_{\mathrm{all}}|}$,
- $a_{00}^{|E_{\mathrm{all}}|}$,
- $f_{\mathrm{edge}}^{|E|}$ (if $p \ge 7$; $1$ if $p = 5$), and
- $\prod_{u \in V_{\mathrm{all}}} \prod_{W \in \mathcal{W}_u} w_0(W)$.

All factors are nonzero in $\mathbb{F}_p$ and computable in polynomial time. Since $m = O_p(N + M)$, $L \in \mathrm{SO}(m, \mathbb{F}_p)$ is constructed in polynomial time, and multiplying the oracle output $\mathrm{per}(L) \bmod p$ by $C^{-1} \bmod p$ recovers $\#\mathrm{SAT}(\phi) \bmod p$. $\blacksquare$
