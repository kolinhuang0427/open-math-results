# Proof: Every Linear Tight 2-Matroid Is Skew-Symmetrically Representable

## Statement Proved

In André Bouchet and Bill Jackson, *"Parity Systems and the Delta-Matroid Intersection Problem"*, *Electron. J. Combin.* **7** (2000), `#R14`, pp. 1–23 (`doi:10.37236/1492`):
- **Tightness (Section 7, p. 16):** A 2-matroid $Q = (U, \Omega, r)$ is *tight* if $r(T') \equiv r(T' \Delta v) + 1 \pmod{2}$ for every transversal $T'$ of $\Omega$ and every skew pair $v \in \Omega$.
- **Linearity (Section 8, p. 17):** A 2-matroid $Q = (U, \Omega, r)$ is *linear* (over a field $\mathbb{F}$) if there exist a base $T$ of $Q$ and a symmetric or skew-symmetric matrix $M \in \mathbb{F}^{T \times T}$ such that for every subtransversal $A \in S(\Omega)$,
  $$r(A) = \operatorname{rk}(M[\tilde{A}_1, T - A_2]) + |A_2|, \tag{$*$}$$
  where $A_1 = A - T$, $A_2 = A \cap T$, $\tilde{A}_1 = \{\tilde{u} : u \in A_1\} \subseteq T$ (with $\tilde{u}$ denoting the partner of $u$ in its skew pair), $M[X, Y]$ is the submatrix of $M$ with rows indexed by $X$ and columns indexed by $Y$, and $\operatorname{rk}$ denotes matrix rank over $\mathbb{F}$ (with $\operatorname{rk}(M[\emptyset, \emptyset]) = 0$).

Here a matrix $M \in \mathbb{F}^{T \times T}$ is *skew-symmetric* (alternating) if $M_{ij} = -M_{ji}$ for all $i, j \in T$ and $M_{ii} = 0$ for all $i \in T$ (matching the paper's convention on p. 5: *"a matrix with entries in $GF(2)$ is skew-symmetric if and only if it is symmetric with a null diagonal"*).

**Theorem.** *Let $Q = (U, \Omega, r)$ be a 2-matroid represented over a field $\mathbb{F}$ with respect to a base $T$ by a symmetric or skew-symmetric matrix $M \in \mathbb{F}^{T \times T}$ via $(*)$. Then $Q$ is tight if and only if $Q$ can be represented over the same field $\mathbb{F}$ with respect to $T$ by a skew-symmetric matrix $M' \in \mathbb{F}^{T \times T}$.*

In particular, every linear tight 2-matroid is representable by a skew-symmetric matrix (answering the converse left open on p. 17 and supplying the justification invoked on p. 21 in the proof of Theorem 8.4).

---

## Proof

### Forward direction ($\Leftarrow$, included for completeness)

Suppose $Q$ is represented with respect to a base $T$ by a skew-symmetric (zero-diagonal) matrix $M' \in \mathbb{F}^{T \times T}$. For any transversal $A$ of $\Omega$, let $S = T - A \subseteq T$; then $A = (T \setminus S) \cup \tilde{S}$, so $A_1 = \tilde{S}$, $\tilde{A}_1 = S$, $A_2 = T \setminus S$, and $T - A_2 = S$. Thus $(*)$ gives
$$r(A) = \operatorname{rk}(M'[S, S]) + |T| - |S|.$$
Every principal submatrix $M'[S, S]$ is skew-symmetric with zero diagonal (alternating), and every alternating matrix over any field $\mathbb{F}$ has even rank (standard theorem: if $\operatorname{rk}(M'[S, S]) = r > 0$, choosing an invertible $r \times r$ principal submatrix $B = M'[S_0, S_0]$ gives a nonzero alternating bilinear form on $\mathbb{F}^r$, whose non-degeneracy forces $r$ to be even; concretely, over any field $\mathbb{F}$, any nonzero alternating matrix admits a hyperbolic pair $u, v$ with $u^T B v = 1$, splitting off an orthogonal rank-$2$ summand $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ by induction on $r$). Hence $\operatorname{rk}(M'[S, S]) \equiv 0 \pmod{2}$, so
$$r(A) \equiv |T| - |S| \equiv |T| + |S| \pmod{2}.$$
For any skew pair $v = \{i, \tilde{i}\} \in \Omega$, replacing $A$ by $A \Delta v$ replaces $S$ by $S \Delta \{i\}$, which changes $|S|$ by $\pm 1$, so $r(A \Delta v) \equiv r(A) + 1 \pmod{2}$. Thus $Q$ is tight.

---

### Converse direction ($\Rightarrow$, the open statement on p. 17)

Suppose $Q$ is tight and represented over $\mathbb{F}$ with respect to a base $T$ by a symmetric or skew-symmetric matrix $M \in \mathbb{F}^{T \times T}$ via $(*)$. If $M$ is already skew-symmetric (with zero diagonal), take $M' = M$ and we are done. (Note: if $\operatorname{char}(\mathbb{F}) \neq 2$, skew-symmetry $M_{ij} = -M_{ji}$ already forces $2 M_{ii} = 0$, hence $M_{ii} = 0$.)

Assume therefore that $M$ is symmetric ($M_{ij} = M_{ji}$ for all $i, j \in T$). If $T = \emptyset$, then $M$ is the empty matrix and is vacuously skew-symmetric.

**Step 1: Every principal submatrix of $M$ has even rank, and $M$ has zero diagonal.**

For every subset $S \subseteq T$, define the transversal $A_S = (T \setminus S) \cup \tilde{S}$. Then $(A_S)_1 = \tilde{S}$, $\widetilde{(A_S)_1} = S$, $(A_S)_2 = T \setminus S$, and $T - (A_S)_2 = S$, so $(*)$ yields
$$r(A_S) = \operatorname{rk}(M[S, S]) + |T| - |S|.$$
We prove by induction on $|S|$ that $r(A_S) \equiv |T| + |S| \pmod{2}$:
- For $S = \emptyset$, $A_\emptyset = T$, so $r(A_\emptyset) = \operatorname{rk}(M[\emptyset, \emptyset]) + |T| = |T| = |T| + 0$.
- For $|S| \ge 1$, pick any $i \in S$ and let $v = \{i, \tilde{i}\} \in \Omega$. Then $A_S = A_{S \setminus \{i\}} \Delta v$, so tightness gives
  $$r(A_S) \equiv r(A_{S \setminus \{i\}}) + 1 \equiv (|T| + |S| - 1) + 1 = |T| + |S| \pmod{2}.$$

Comparing with $r(A_S) = \operatorname{rk}(M[S, S]) + |T| - |S|$ gives
$$\operatorname{rk}(M[S, S]) \equiv 2|S| \equiv 0 \pmod{2} \qquad \text{for every } S \subseteq T. \tag{$**$}$$
In particular, for every $i \in T$, taking $S = \{i\}$ yields $\operatorname{rk}(M[\{i\}, \{i\}]) \equiv 0 \pmod{2}$. Since a $1 \times 1$ matrix has rank $0$ or $1$, we obtain $\operatorname{rk}(M[\{i\}, \{i\}]) = 0$, hence $M_{ii} = 0$ for all $i \in T$.

**Step 2: Characteristic $2$.**

If $\operatorname{char}(\mathbb{F}) = 2$, then symmetry gives $M_{ij} = M_{ji} = -M_{ji}$ for all $i, j \in T$, and Step 1 gives $M_{ii} = 0$ for all $i \in T$. Thus $M' = M$ is already skew-symmetric (with zero diagonal).

**Step 3: Characteristic $\neq 2$ — the support graph of $M$ is bipartite.**

Assume $\operatorname{char}(\mathbb{F}) \neq 2$. Define the simple undirected graph $G = (T, E)$ by
$$E = \big\{\{i, j\} \subseteq T : i \neq j \text{ and } M_{ij} \neq 0\big\}.$$
(Because $M$ is symmetric, $M_{ij} \neq 0 \iff M_{ji} \neq 0$; because $M_{ii} = 0$, $G$ has no loops.)

We claim that $G$ is bipartite. Suppose for contradiction that $G$ contains an odd cycle, and let $C = (c_0, c_1, \dots, c_{2k})$ ($k \ge 1$, indices taken modulo $2k + 1$) be a **shortest** odd cycle in $G$. Then $C$ is induced in $G$: if $G$ contained a chord $\{c_a, c_b\}$ between non-consecutive vertices of $C$ ($0 \le a < b \le 2k$), the two paths along $C$ between $c_a$ and $c_b$ would have lengths $b - a \ge 2$ and $(2k + 1) - (b - a) \ge 2$ summing to the odd number $2k + 1$; hence one path has even length $\ell \in \{2, 4, \dots, 2k - 2\}$, and together with the chord $\{c_a, c_b\}$ it forms an odd cycle of length $\ell + 1 \le 2k - 1 < 2k + 1$, contradicting the minimality of $C$.

Therefore, among the entries of the $(2k + 1) \times (2k + 1)$ principal submatrix $M[C, C]$, the nonzero entries are precisely $M_{c_r, c_{r+1}}$ and $M_{c_{r+1}, c_r}$ for $r = 0, 1, \dots, 2k$ (indices modulo $2k + 1$). Consider the Leibniz expansion
$$\det(M[C, C]) = \sum_{\pi \in S_C} \operatorname{sgn}(\pi) \prod_{r=0}^{2k} M_{c_r, \pi(c_r)}.$$
A permutation $\pi \in S_C$ yields a nonzero summand only if $\pi(c_r) \in \{c_{r-1}, c_{r+1}\}$ for every $r$. We determine all such permutations:
- Every orbit (cycle) of $\pi$ on $C$ is either a $2$-cycle $\{c_r, c_{r+1}\}$ or a full $(2k + 1)$-cycle. Indeed, if $\pi(c_r) = c_{r+1}$ and $\pi(c_{r+1}) \neq c_r$, then necessarily $\pi(c_{r+1}) = c_{r+2}$; by induction (since $\pi$ is a bijection, $\pi(c_{r+j}) \neq c_{r+j-1}$ because $c_{r+j-1}$ is already the image of $c_{r+j-2}$), $\pi(c_{r+j}) = c_{r+j+1}$ for all $j$. Symmetrically, if $\pi(c_r) = c_{r-1}$ and $\pi(c_{r-1}) \neq c_r$, then $\pi(c_{r-j}) = c_{r-j-1}$ for all $j$.
- Since $|C| = 2k + 1$ is odd, $C$ cannot be partitioned into disjoint $2$-cycles.

Consequently, the **only** two permutations contributing nonzero terms are the cyclic shifts $\pi_+(c_r) = c_{r+1}$ and $\pi_-(c_r) = c_{r-1}$. Both are $(2k + 1)$-cycles, so $\operatorname{sgn}(\pi_+) = \operatorname{sgn}(\pi_-) = (-1)^{2k} = +1$. By symmetry of $M$,
$$\prod_{r=0}^{2k} M_{c_r, c_{r-1}} = \prod_{r=0}^{2k} M_{c_{r-1}, c_r} = \prod_{r=0}^{2k} M_{c_r, c_{r+1}}.$$
Hence
$$\det(M[C, C]) = 2 \prod_{r=0}^{2k} M_{c_r, c_{r+1}}.$$
Because $\operatorname{char}(\mathbb{F}) \neq 2$ and every factor $M_{c_r, c_{r+1}}$ is nonzero in the field $\mathbb{F}$, we have $\det(M[C, C]) \neq 0$. Thus $\operatorname{rk}(M[C, C]) = 2k + 1$, which is odd — contradicting $(**)$ for $S = C$.

Therefore $G$ contains no odd cycle, so $G$ is bipartite.

**Step 4: Sign-flip to a skew-symmetric matrix preserving all submatrix ranks.**

Choose a bipartition $T = X \uplus Y$ of $G$ (allowing either part to be empty). By definition of $G$, $M_{xx'} = 0$ for all $x, x' \in X$ and $M_{yy'} = 0$ for all $y, y' \in Y$. Define the diagonal matrix $D \in \mathbb{F}^{T \times T}$ by
$$D_{xx} = +1 \quad (x \in X), \qquad D_{yy} = -1 \quad (y \in Y), \qquad D_{ij} = 0 \quad (i \neq j),$$
and set $M' = D M \in \mathbb{F}^{T \times T}$.

1. *$M'$ is skew-symmetric with zero diagonal:* For all $i, j \in T$,
   - if $i, j \in X$, then $M'_{ij} = M_{ij} = 0 = -M'_{ji}$;
   - if $i, j \in Y$, then $M'_{ij} = -M_{ij} = 0 = -M'_{ji}$;
   - if $i \in X, j \in Y$, then $M'_{ij} = M_{ij}$ and $M'_{ji} = -M_{ji} = -M_{ij} = -M'_{ij}$ (using symmetry of $M$);
   - if $i \in Y, j \in X$, then $M'_{ij} = -M_{ij} = -M_{ji} = -M'_{ji}$.
   In particular, $M'_{ii} = 0$ for all $i \in T$.

2. *$M'$ represents the exact same 2-matroid $Q$ with respect to $T$:* For every subtransversal $A \in S(\Omega)$, let $R = \tilde{A}_1 \subseteq T$ and $C = T - A_2 \subseteq T$. Because $D$ is diagonal,
   $$M'[R, C] = D[R, R] \cdot M[R, C].$$
   Since every diagonal entry of $D[R, R]$ lies in $\{+1, -1\} \subseteq \mathbb{F}^\times$, the matrix $D[R, R]$ is invertible over $\mathbb{F}$. Left-multiplication by an invertible matrix preserves matrix rank, so
   $$\operatorname{rk}(M'[R, C]) = \operatorname{rk}(M[R, C]).$$
   Hence $\operatorname{rk}(M'[\tilde{A}_1, T - A_2]) + |A_2| = \operatorname{rk}(M[\tilde{A}_1, T - A_2]) + |A_2| = r(A)$ for every subtransversal $A \in S(\Omega)$.

Therefore $M'$ is a skew-symmetric matrix over $\mathbb{F}$ representing $Q$ with respect to $T$ (and hence, by Proposition 4.3.3 of Bouchet 1988 [ref. 3 in the paper], $Q$ is representable by a skew-symmetric matrix over $\mathbb{F}$ with respect to every base). $\blacksquare$

## Verification Summary

[verify.py](verify.py) (pure integer arithmetic over $\mathbb{F}_p$, strict import allowlist `{"ast", "itertools", "pathlib"}`, zero floats/rationals/divisions/powers) independently verifies:
1. Exhaustive classification of all zero-diagonal symmetric matrices over $\mathbb{F}_2$ ($n = 2, 3, 4$: $2, 8, 64$ matrices), $\mathbb{F}_3$ ($n = 2, 3, 4$: $3, 27, 729$ matrices), and $\mathbb{F}_5$ ($n = 2, 3$: $5, 125$ matrices): over $\mathbb{F}_3$ and $\mathbb{F}_5$, every matrix with all principal submatrix ranks even has bipartite support graph (`nonbip_even = 0`), whereas over $\mathbb{F}_2$ such non-bipartite matrices exist (and are already skew-symmetric).
2. Exact Leibniz-formula determinant verification for all $9$ pairs $(C_3, C_5, C_7) \times (\mathbb{F}_3, \mathbb{F}_5, \mathbb{F}_7)$ with explicit nonzero edge weightings, confirming $\det(M[C, C]) \equiv 2 \prod M_{c_r, c_{r+1}} \not\equiv 0 \pmod{p}$.
3. For every even-rank bipartite symmetric matrix on $n = 4$ over $\mathbb{F}_3$ (all $249$ matrices, plus a weighted $K_{2,2}$ over $\mathbb{F}_3$), verification that $M' = DM$ is skew-symmetric with zero diagonal, satisfies $\operatorname{rk}(M'[R, C]) = \operatorname{rk}(M[R, C])$ on **all** $2^{2n} = 256$ pairs $(R, C)$, and yields a 2-matroid satisfying axioms 2.1–2.4 and tightness on all $3^4 = 81$ subtransversals and $2^4 = 16$ transversals (plus principal-rank evenness and all $(R, C)$ rank equalities for structured $n = 5, 6$ bipartite symmetric matrices over $\mathbb{F}_5, \mathbb{F}_7$).

## Scope and Non-Claims

- Settles the exact converse stated as unknown on p. 17 over every field $\mathbb{F}$ (both $\operatorname{char}(\mathbb{F}) = 2$ and $\operatorname{char}(\mathbb{F}) \neq 2$), justifying the equivalence used on p. 21 in Theorem 8.4.
- Does not address non-linear tight 2-matroids or change-of-field representability.
- Does not resolve Problem 1.4 / Problem 2.8 (delta-matroid intersection complexity).
- Internal proof and finite-field exact checks in [verify.py](verify.py) are not external peer review or a Lean formalization.
