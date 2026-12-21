# Proof: Efficient Algorithm for Parallel Double Rules (`arXiv:1103.4334v2`, Problem 2)

**Answer: YES.** Given a simple graph $G = (V, E)$ on $2n$ negative vertices partitioned into $n$ disjoint edges $e_1, \dots, e_n$, there is:
1. **(Theorem 1, completely self-contained)** a randomized polynomial-time ($\mathsf{coRP}$) algorithm running in $O(n^4 \operatorname{polylog} n)$ bit operations ($O(n^{\omega+1} \operatorname{polylog} n)$ with fast matrix multiplication), with **one-sided error** (always accepts YES instances; rejects NO instances with probability $> 1/2$, amplifiable to $1 - 2^{-k}$) and Las Vegas extraction of an explicit failing permutation on NO instances;
2. **(Theorem 2, deterministic $\mathsf{P}$ via Geelen–Iwata–Murota 2003)** a deterministic $O(n^5)$-time algorithm reducing the problem to $n$ instances of `Linear DM Parity` over $\mathbb{F}_2$ in twist form.

If $n = 0$, the empty set of rules applies vacuously and we output **YES**. Assume $n \ge 1$.

---

## 1. Setup and Exact Algebraic Characterization

Order the vertices as $V = (u_1, v_1, \dots, u_n, v_n)$ where $e_i = \{u_i, v_i\} \in E$. Let $A \in \mathbb{F}_2^{2n \times 2n}$ be the adjacency matrix of $G$. Since $G$ is simple and all vertices are negative, $A$ is **alternating** (symmetric with zero diagonal: $A = A^T$ and $A_{vv} = 0$ for all $v \in V$).

Define
$$J = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \qquad D = \operatorname{diag}(J, \dots, J) \in \mathbb{F}_2^{2n \times 2n}, \qquad B = A + D \in \mathbb{F}_2^{2n \times 2n}.$$
Thus $B$ is the adjacency matrix of $G' = G - \{e_1, \dots, e_n\}$: it is alternating and has zero $2 \times 2$ diagonal blocks ($B[e_i, e_i] = 0$ for all $i \in [n]$). For any subset $S \subseteq [n]$, write $V_S = \bigcup_{i \in S} e_i$, $A_S = A[V_S, V_S]$, and $B_S = B[V_S, V_S]$ (with convention $\det(A_\emptyset) = \det(B_\emptyset) = 1$).

### Lemma 1 (Preservation of alternating structure under Schur complement over $\mathbb{F}_2$)
Let $M = \begin{pmatrix} P & Q \\ Q^T & R \end{pmatrix}$ be an alternating matrix over $\mathbb{F}_2$ with $P$ nonsingular. Then $P^{-1}$ and the Schur complement $M / P := R + Q^T P^{-1} Q$ are alternating over $\mathbb{F}_2$.

**Proof.** For any column vector $x$ over $\mathbb{F}_2$,
$$x^T P x = \sum_a P_{aa} x_a^2 + 2 \sum_{a < b} P_{ab} x_a x_b = 0 \quad \text{in } \mathbb{F}_2.$$
Clearly $(P^{-1})^T = (P^T)^{-1} = P^{-1}$. For any basis vector $e_a$, let $x = P^{-1} e_a$; then
$$(P^{-1})_{aa} = e_a^T P^{-1} e_a = (Px)^T P^{-1} (Px) = x^T P^T x = x^T P x = 0.$$
Thus $P^{-1}$ is alternating. Hence $Q^T P^{-1} Q$ is symmetric, and for each $z$ (with $q_z$ the $z$-th column of $Q$), $(M / P)_{zz} = R_{zz} + q_z^T P^{-1} q_z = 0 + 0 = 0$. $\square$

### Lemma 2 (Parallel applicability $\iff$ all block principal minors of $A$ are $1$)
The $n$ double rules $\operatorname{gdr}_{e_1}, \dots, \operatorname{gdr}_{e_n}$ apply in parallel to $G$ if and only if $\det_{\mathbb{F}_2}(A_S) = 1$ for every $S \subseteq [n]$.

**Proof.** By definition (Section 1 / L87 of `1103.4334v2`), the rules apply in parallel iff for every permutation $\pi \in S_n$, the strategy $(\operatorname{gdr}_{e_{\pi(1)}}, \dots, \operatorname{gdr}_{e_{\pi(n)}})$ is applicable and all permutations yield the same graph. Whenever all $n$ rules are applicable, every permutation removes all $2n$ vertices and yields the empty graph $\emptyset$.

By Eq. (`\ref{combMatrix2}`), applying $\operatorname{gdr}_{e_i}$ to a graph with alternating adjacency matrix $M$ requires $M[e_i, e_i] = J$ (keeping all vertices negative) and replaces $M$ by $M / M[e_i, e_i] = R + Q^T J Q$ (since $J^{-1} = J$ in $\mathbb{F}_2$). By standard block Gaussian elimination (quotient rule for Schur complements), if $M = \begin{pmatrix} P & U & V \\ U^T & W & X \\ V^T & X^T & Z \end{pmatrix}$ with $P$ nonsingular, then setting $M' = M / P = \begin{pmatrix} W' & X' \\ (X')^T & Z' \end{pmatrix}$, we have:
1. $\det\begin{pmatrix} P & U \\ U^T & W \end{pmatrix} = \det(P)\det(W')$;
2. if $W'$ is nonsingular, then $M' / W' = M / \begin{pmatrix} P & U \\ U^T & W \end{pmatrix}$.

Indeed, over any field,
$$\begin{pmatrix} I & 0 & 0 \\ -U^T P^{-1} & I & 0 \\ -V^T P^{-1} & 0 & I \end{pmatrix} M \begin{pmatrix} I & -P^{-1}U & -P^{-1}V \\ 0 & I & 0 \\ 0 & 0 & I \end{pmatrix} = \begin{pmatrix} P & 0 & 0 \\ 0 & W' & X' \\ 0 & (X')^T & Z' \end{pmatrix};$$
taking the determinant of the top-left $2 \times 2$ block gives (1), and taking the Schur complement of $W'$ in the bottom-right $2 \times 2$ block finishes reducing the top-left $\begin{pmatrix}P & U \\ U^T & W\end{pmatrix}$ to block-diagonal form, yielding (2).

By induction on $t = 0, \dots, n$, if $\operatorname{gdr}_{e_{\pi(1)}}, \dots, \operatorname{gdr}_{e_{\pi(t)}}$ are applicable, then for $S = \{\pi(1), \dots, \pi(t)\}$, $A_S$ is nonsingular and the resulting graph has alternating adjacency matrix $A / A_S$ (by Lemma 1, all remaining vertices stay negative). For the next index $i = \pi(t+1) \notin S$, the $2 \times 2$ principal submatrix $(A / A_S)[e_i, e_i]$ is alternating, so it is either $J$ (determinant $1$) or $0$ (determinant $0$). By (1),
$$\det_{\mathbb{F}_2}(A_{S \cup \{i\}}) = \det_{\mathbb{F}_2}(A_S) \cdot \det_{\mathbb{F}_2}\bigl((A / A_S)[e_i, e_i]\bigr) = \det_{\mathbb{F}_2}\bigl((A / A_S)[e_i, e_i]\bigr).$$
Thus $\operatorname{gdr}_{e_i}$ applies after $S$ iff $\det_{\mathbb{F}_2}(A_{S \cup \{i\}}) = 1$.

- If $\det_{\mathbb{F}_2}(A_S) = 1$ for all $S \subseteq [n]$, then every step of every permutation $\pi \in S_n$ is applicable, ending at $\emptyset$.
- Conversely, if every permutation is applicable, then for any nonempty $S \subseteq [n]$, choose $\pi$ starting with the elements of $S$; induction gives $\det_{\mathbb{F}_2}(A_S) = 1$. $\square$

### Lemma 3 (Determinant = matching parity over $\mathbb{F}_2$, and Möbius inversion)
For any alternating matrix $M \in \mathbb{F}_2^{2m \times 2m}$, $\det_{\mathbb{F}_2}(M)$ equals the parity (mod $2$) of the number of perfect matchings of the support graph of $M$. Consequently,
$$\bigl(\forall S \subseteq [n],\; \det_{\mathbb{F}_2}(A_S) = 1\bigr) \iff \bigl(\forall R \subseteq [n] \setminus \{\emptyset\},\; \det_{\mathbb{F}_2}(B_R) = 0\bigr).$$

**Proof.** In the Leibniz expansion $\det_{\mathbb{F}_2}(M) = \sum_{\sigma \in S_{2m}} \prod_{a=1}^{2m} M_{a,\sigma(a)}$, any permutation $\sigma$ with $\sigma \neq \sigma^{-1}$ pairs with $\sigma^{-1}$, contributing the same monomial by symmetry ($M_{a,\sigma(a)} = M_{\sigma(a),a}$); the pair cancels in $\mathbb{F}_2$. Since $M_{aa} = 0$, only fixed-point-free involutions survive, and these are in bijection with perfect matchings of the support graph of $M$.

Now let $\operatorname{pm}(H)$ denote the number of perfect matchings of a graph $H$ (with $\operatorname{pm}(\emptyset) = 1$). Every perfect matching of $G[V_S]$ consists of some subset $\{e_i : i \in T\}$ ($T \subseteq S$) together with a perfect matching of $G'[V_{S \setminus T}]$. Setting $R = S \setminus T$:
$$\det_{\mathbb{F}_2}(A_S) \equiv \operatorname{pm}(G[V_S]) = \sum_{R \subseteq S} \operatorname{pm}(G'[V_R]) \equiv \sum_{R \subseteq S} \det_{\mathbb{F}_2}(B_R) \pmod 2.$$
- If $\det_{\mathbb{F}_2}(B_R) = 0$ for all nonempty $R$, then every sum equals $\det_{\mathbb{F}_2}(B_\emptyset) = 1$.
- Conversely, if $\det_{\mathbb{F}_2}(A_S) = 1$ for all $S$, then by strong induction on $|S| \ge 1$, $\det_{\mathbb{F}_2}(B_S) = \det_{\mathbb{F}_2}(A_S) + \sum_{R \subsetneq S} \det_{\mathbb{F}_2}(B_R) = 1 + 1 = 0$ in $\mathbb{F}_2$. $\square$

---

## 2. Theorem 1: Self-Contained $\mathsf{coRP}$ Algorithm (and Las Vegas Witness)

### Lemma 4 (Explicit finite fields of characteristic $2$)
For every integer $r \ge 0$, the polynomial $\Phi_{3^{r+1}}(x) = x^{2 \cdot 3^r} + x^{3^r} + 1$ is irreducible over $\mathbb{F}_2$. Hence $\mathbb{K}_r = \mathbb{F}_2[x] / (\Phi_{3^{r+1}}(x))$ is a finite field of characteristic $2$ of order $2^{2 \cdot 3^r}$.

**Proof.** We first show $\operatorname{ord}_{3^k}(2) = 2 \cdot 3^{k-1} = \varphi(3^k)$ for all $k \ge 1$. For $k=1$, $2^1 \equiv 2$ and $2^2 \equiv 1 \pmod 3$. For $k=2$, $2^2 = 4$, $2^3 = 8 \equiv -1$, and $2^6 = 64 = 1 + 7 \cdot 9 \equiv 1 \pmod 9$, so $\operatorname{ord}_9(2) = 6$. For $k \ge 2$, assume $2^{2 \cdot 3^{k-1}} = 1 + c_k 3^k$ with $3 \nmid c_k$. Cubing gives
$$2^{2 \cdot 3^k} = (1 + c_k 3^k)^3 = 1 + c_k 3^{k+1} + c_k^2 3^{2k+1} + c_k^3 3^{3k} = 1 + c_{k+1} 3^{k+1}$$
where $c_{k+1} = c_k + c_k^2 3^k + c_k^3 3^{2k-1} \equiv c_k \not\equiv 0 \pmod 3$ (since $k \ge 2 \implies 2k-1 \ge 3$). Hence $2^{2 \cdot 3^k} \equiv 1 \pmod{3^{k+1}}$ while $2^{2 \cdot 3^{k-1}} \not\equiv 1 \pmod{3^{k+1}}$. Since $\operatorname{ord}_{3^{k+1}}(2)$ is a multiple of $\operatorname{ord}_{3^k}(2) = 2 \cdot 3^{k-1}$ dividing $2 \cdot 3^k$, it equals $2 \cdot 3^k$.

Now $(x^{3^{r+1}} - 1) = (x^{3^r} - 1)\Phi_{3^{r+1}}(x)$ in $\mathbb{F}_2[x]$, and $\gcd(3^{r+1}, 2) = 1$, so the roots of $\Phi_{3^{r+1}}(x)$ in $\overline{\mathbb{F}_2}$ are precisely the primitive $3^{r+1}$-th roots of unity. For any such root $\alpha$, $\alpha \in \mathbb{F}_{2^m} \iff \alpha^{2^m - 1} = 1 \iff 3^{r+1} \mid (2^m - 1)$, whose least positive solution is $m = \operatorname{ord}_{3^{r+1}}(2) = 2 \cdot 3^r = \deg(\Phi_{3^{r+1}})$. Thus $\Phi_{3^{r+1}}(x)$ is irreducible over $\mathbb{F}_2$. $\square$

### Theorem 1
There is a randomized algorithm running in $O(n^4 \operatorname{polylog} n)$ bit operations ($O(n^{\omega+1} \operatorname{polylog} n)$ with fast matrix multiplication) that, on every instance $(G, \{e_1, \dots, e_n\})$:
- outputs **YES** with probability $1$ if $\operatorname{gdr}_{e_1}, \dots, \operatorname{gdr}_{e_n}$ apply in parallel;
- outputs **NO** with probability $> 1/2$ otherwise (amplifiable to $1 - 2^{-k}$ by $k$ independent repetitions).

Furthermore, on NO instances, a Las Vegas refinement extracts in expected $O(n^4 \operatorname{polylog} n)$ bit operations an explicit nonempty $R \subseteq [n]$ with $\det_{\mathbb{F}_2}(B_R) = 1$, and by recursive descent in expected $O(n^7 \operatorname{polylog} n)$ bit operations an explicit nonempty subset $S \subseteq R$ with $\det_{\mathbb{F}_2}(A_S) = 0$ (verified deterministically in $O(n^3)$ time), so that any permutation beginning with $S$ fails to apply all $n$ double rules.

**Proof.** Choose the smallest integer $r \ge 0$ such that $2^{2 \cdot 3^r} \ge 2n$, and set $\mathbb{K} = \mathbb{K}_r$ (Lemma 4). Note $2n \le |\mathbb{K}| < (2n)^3$, so field elements have bit-length $O(\log n)$ and field operations take $\operatorname{polylog}(n)$ bit operations.

For each $i \in [n]$, let $J_j \in \mathbb{K}^{2n \times 2n}$ have the block $J$ on $e_j \times e_j$ and zeros elsewhere, and define the polynomial matrix
$$M^{(i)}(y) := B + \sum_{j \in [n] \setminus \{i\}} y_j J_j \in \mathbb{K}[\{y_j : j \neq i\}]^{2n \times 2n}.$$
Since $M^{(i)}(y)$ is symmetric with zero diagonal and $\operatorname{char}(\mathbb{K}) = 2$, the exact Leibniz cancellation from Lemma 3 holds over the polynomial ring $\mathbb{K}[\{y_j : j \neq i\}]$:
$$\det\bigl(M^{(i)}(y)\bigr) = \sum_{\mu \in \operatorname{PM}(K_{2n})} \prod_{\{a,b\} \in \mu} \bigl(M^{(i)}(y)_{a,b}\bigr)^2 = \bigl(P_i(y)\bigr)^2,$$
using the Frobenius identity $(u + v)^2 = u^2 + v^2$ in characteristic $2$, where
$$P_i(y) := \sum_{\mu \in \operatorname{PM}(K_{2n})} \prod_{\{a,b\} \in \mu} M^{(i)}(y)_{a,b}.$$
Every perfect matching $\mu$ of $K_{2n}$ contributes a nonzero term only if every edge in $\mu$ is either some $e_j$ ($j \neq i$, weight $y_j$) or an edge of $G'$ (weight $1$). Grouping by the set $T \subseteq [n] \setminus \{i\}$ of edges $e_j$ used by $\mu$ and putting $R = [n] \setminus T$ (so $i \in R$), we obtain
$$P_i(y) = \sum_{\substack{R \subseteq [n] \\ i \in R}} \det_{\mathbb{F}_2}(B_R) \prod_{j \in [n] \setminus R} y_j \in \mathbb{F}_2[\{y_j : j \neq i\}].$$
Since distinct subsets $R \ni i$ yield distinct multilinear monomials $\prod_{j \in [n] \setminus R} y_j$,
$$P_i(y) \not\equiv 0 \iff \exists R \subseteq [n] \text{ with } i \in R \text{ and } \det_{\mathbb{F}_2}(B_R) = 1.$$

**Algorithm:** For each $i = 1, \dots, n$, sample $\hat{y} \in \mathbb{K}^{n-1}$ uniformly at random and compute $\det_{\mathbb{K}}(M^{(i)}(\hat{y}))$ by Gaussian elimination. Output **YES** iff all $n$ determinants vanish.

- **Completeness (YES):** By Lemmas 2–3, $\det_{\mathbb{F}_2}(B_R) = 0$ for all nonempty $R$, so $P_i \equiv 0$ and $\det_{\mathbb{K}}(M^{(i)}(\hat{y})) = 0$ for all $i$ with probability $1$.
- **Soundness (NO):** By Lemmas 2–3, some nonempty $R \subseteq [n]$ has $\det_{\mathbb{F}_2}(B_R) = 1$. Pick any $i \in R$. Then $P_i$ is a nonzero polynomial of total degree $\le n - 1$. By the Schwartz–Zippel lemma,
  $$\Pr\bigl[\det_{\mathbb{K}}(M^{(i)}(\hat{y})) = 0\bigr] = \Pr\bigl[P_i(\hat{y}) = 0\bigr] \le \frac{n - 1}{|\mathbb{K}|} \le \frac{n - 1}{2n} < \frac{1}{2}.$$
  Hence the algorithm outputs **NO** with probability $> 1/2$.
- **Running time:** Evaluating $n$ determinants of size $2n \times 2n$ over $\mathbb{K}$ takes $O(n^4)$ field operations via Gaussian elimination ($O(n^{\omega+1})$ with fast matrix multiplication), i.e., $O(n^4 \operatorname{polylog} n)$ bit operations.

**Witness extraction (on a NO hit for $i$):** Choose $r$ so that $|\mathbb{K}| \ge 2n^2$ (still $|\mathbb{K}| < (2n^2)^3$, so $d = O(\log n)$). Maintain a set $Z \subseteq [n] \setminus \{i\}$ of variables set to $0$ (initially $Z = \emptyset$), preserving the invariant $Q_Z(y) := P_i(y)|_{y_j = 0 \text{ for } j \in Z} \not\equiv 0$. For each $j \in [n] \setminus \{i\}$ in turn, draw a **fresh** uniform random vector $\hat{y}$ over $\mathbb{K}$ for the remaining variables $[n] \setminus (\{i\} \cup Z \cup \{j\})$, and test $\det_{\mathbb{K}}(M^{(i)}(y)|_{y_Z = 0, y_j = 0, \hat{y}}) \neq 0$. If nonzero, then $Q_{Z \cup \{j\}} \not\equiv 0$ deterministically, so update $Z \leftarrow Z \cup \{j\}$; otherwise leave $Z$ unchanged. At the end, set $R = \{i\} \cup Z$ and check $\det_{\mathbb{F}_2}(B_R) = 1$ (if false, repeat).

At each step $j$, if $Q_{Z \cup \{j\}} \not\equiv 0$ (a nonzero multilinear polynomial of degree $\le n - 2$), the probability of failing to add $j$ is $\le \frac{n-2}{|\mathbb{K}|}$. By a union bound over the $n - 1$ steps, with probability $\ge 1 - \frac{(n-1)(n-2)}{2n^2} > 1/2$, every variable $y_k$ not in $Z$ satisfies $Q_Z|_{y_k = 0} \equiv 0$. Since $Q_Z$ is multilinear, every $y_k$ ($k \notin R$) divides $Q_Z$, so $Q_Z(y) = \det_{\mathbb{F}_2}(B_R) \prod_{k \notin R} y_k$; because $Q_Z \not\equiv 0$, we must have $\det_{\mathbb{F}_2}(B_R) = 1$.

Finally, to obtain a deterministically verified obstruction $S \subseteq [n]$ with $\det_{\mathbb{F}_2}(A_S) = 0$: test whether $\det_{\mathbb{F}_2}(A_R) = 0$. If so, set $S = R$ and stop (by Lemma 2, any permutation beginning with $R$ gets stuck). Otherwise, run the decision algorithm (amplified to error $\le 2^{-2n}$) on the restriction $B_{R \setminus \{k\}}$ for each $k \in R$. If some $k$ returns **NO**, extract a nonempty $R' \subseteq R \setminus \{k\}$ with $\det_{\mathbb{F}_2}(B_{R'}) = 1$, replace $R \leftarrow R'$, and repeat (at most $n$ iterations). If every $R \setminus \{k\}$ returns **YES**, then with high probability every proper subset $R' \subsetneq R$ has $\det_{\mathbb{F}_2}(B_{R'}) = 0$, so by Lemma 3 $\det_{\mathbb{F}_2}(A_R) = \det_{\mathbb{F}_2}(B_\emptyset) + \det_{\mathbb{F}_2}(B_R) = 1 + 1 = 0$, contradicting the earlier test $\det_{\mathbb{F}_2}(A_R) = 1$ (if that rare failure ever happens, simply repeat). Thus in expected polynomial time we obtain a subset $S \subseteq [n]$ verified deterministically in $O(n^3)$ time to satisfy $\det_{\mathbb{F}_2}(A_S) = 0$. $\square$

---

## 3. Theorem 2: Deterministic Polynomial Time ($\mathsf{P}$) via Linear Delta-Matroid Parity

We recall the **linear delta-matroid parity problem** (`Linear DM Parity`) of Geelen, Iwata, and Murota (*J. Combin. Theory Ser. B* **88**(2):377–398, 2003, `doi:10.1016/S0095-8956(03)00039-X`): given an alternating matrix $C$ over a field $\mathbb{F}$ indexed by a ground set $W$, a subset $S \subseteq W$ defining the twist-represented linear delta-matroid $D = \mathbb{D}(C) \Delta S = (W, \mathcal{F})$ where $\mathcal{F} = \{F \subseteq W : C[F \Delta S] \text{ is nonsingular}\}$, and a partition $\Pi$ of $W$ into pairs, find $F \in \mathcal{F}$ minimizing the number of broken pairs $\delta_\Pi(F) = |\{P \in \Pi : |F \cap P| = 1\}|$. Geelen–Iwata–Murota (2003) give an $O(|W|^4)$ augmenting-path algorithm (working over fields including characteristic $2$; note that viewing a matrix over $\mathbb{F}_2$ inside any extension $\mathbb{F}_{2^d}$ leaves every minor $\det(C[X])$ unchanged!).

### Theorem 2
There is a deterministic $O(n^5)$-time algorithm (assuming Geelen–Iwata–Murota's $O(n^4)$ algorithm for `Linear DM Parity` over $\mathbb{F}_2$, or $O(n^5 \operatorname{polylog} n)$ if run over $\mathbb{K}_r = \mathbb{F}_{2^d}$) deciding whether $\operatorname{gdr}_{e_1}, \dots, \operatorname{gdr}_{e_n}$ apply in parallel.

**Proof.** By Lemmas 2–3, the rules fail to apply in parallel iff there exists $i \in [n]$ and $R' \subseteq [n] \setminus \{i\}$ such that $\det_{\mathbb{F}_2}(B_{R' \cup \{i\}}) = 1$.

Fix $i \in [n]$, set $W_i = V \setminus e_i$, and let $\Pi_i = \{e_j : j \in [n] \setminus \{i\}\}$. Define the family
$$\mathcal{F}_i = \{F' \subseteq W_i : \det_{\mathbb{F}_2}(B[e_i \cup F']) = 1\}.$$
We want to decide whether there exists $F' \in \mathcal{F}_i$ with $\delta_{\Pi_i}(F') = 0$ (i.e., $F' = \bigcup_{j \in R'} e_j$ for some $R' \subseteq [n] \setminus \{i\}$).

**Step 1 (Check non-emptiness of $\mathcal{F}_i$ and find a small feasible set $S_i$).**
Compute $\operatorname{rank}_{\mathbb{F}_2}(B[e_i, W_i])$ in $O(n)$ time.
- If $\operatorname{rank}_{\mathbb{F}_2}(B[e_i, W_i]) < 2$, then the two rows indexed by $e_i = \{u_i, v_i\}$ are linearly dependent in $B[e_i, V]$ (since $B[e_i, e_i] = 0$), so $\det_{\mathbb{F}_2}(B[e_i \cup F']) = 0$ for every $F' \subseteq W_i$. Thus $\mathcal{F}_i = \emptyset$, and we skip $i$.
- Otherwise, $\operatorname{rank}_{\mathbb{F}_2}(B[e_i, W_i]) = 2$, so we find in $O(n)$ time two vertices $S_i = \{x, y\} \subseteq W_i$ such that the $2 \times 2$ submatrix $Q = B[e_i, S_i]$ satisfies $\det_{\mathbb{F}_2}(Q) = 1$. Let $Y_i = e_i \cup S_i$. Then
  $$B[Y_i] = \begin{pmatrix} 0 & Q \\ Q^T & B[S_i] \end{pmatrix}$$
  has determinant $(\det_{\mathbb{F}_2}(Q))^2 = 1$ (since $B[e_i] = 0$ forces every nonzero term in the Leibniz expansion to map $e_i$ bijectively to $S_i$ and $S_i$ bijectively to $e_i$, giving $\det(Q)\det(Q^T) = 1$ regardless of $B[S_i]$).

**Step 2 (Deterministic contraction-to-twist reduction over $\mathbb{F}_2$).**
Let $P = B[Y_i]$ (invertible alternating $4 \times 4$ matrix), partition $B$ on $(Y_i, V \setminus Y_i)$ as $\begin{pmatrix} P & U \\ U^T & Z \end{pmatrix}$, and form the principal pivot transform
$$B * Y_i := \begin{pmatrix} P^{-1} & P^{-1} U \\ U^T P^{-1} & Z + U^T P^{-1} U \end{pmatrix} \in \mathbb{F}_2^{2n \times 2n}.$$
By Lemma 1, $B * Y_i$ is alternating over $\mathbb{F}_2$. Set $B_i^* := (B * Y_i)[W_i, W_i]$ (alternating on $W_i$, computed in $O(n^2)$ time since $|Y_i| = 4$).

**Claim (Tucker's identity over $\mathbb{F}_2$).** For every $T \subseteq V$, $\det_{\mathbb{F}_2}((B * Y_i)[T]) = \det_{\mathbb{F}_2}(B[Y_i \Delta T])$.

*Proof of Claim.* Let $T_1 = T \cap Y_i$, $T_2 = T \setminus Y_i$, and $Y' = Y_i \setminus T_1$. Permute rows and columns into block order $(Y', T_1, T_2)$ and write $P = \begin{pmatrix} P_{Y'Y'} & P_{Y'T_1} \\ P_{T_1 Y'} & P_{T_1 T_1} \end{pmatrix}$ and $U = \begin{pmatrix} U_{Y'} \\ U_{T_1} \end{pmatrix}$. Over $\mathbb{F}_2$ (where $-1 = 1$), direct block multiplication gives:
$$\begin{pmatrix} P^{-1}_{Y' Y'} & P^{-1}_{Y' T_1} & 0 \\ P^{-1}_{T_1 Y'} & P^{-1}_{T_1 T_1} & 0 \\ (U^T P^{-1})_{T_2 Y'} & (U^T P^{-1})_{T_2 T_1} & I_{T_2} \end{pmatrix} \begin{pmatrix} P_{Y' Y'} & 0 & U_{Y' T_2} \\ P_{T_1 Y'} & I_{T_1} & U_{T_1 T_2} \\ U^T_{T_2 Y'} & 0 & Z_{T_2 T_2} \end{pmatrix} = \begin{pmatrix} I_{Y'} & P^{-1}_{Y' T_1} & (P^{-1} U)_{Y' T_2} \\ 0 & P^{-1}_{T_1 T_1} & (P^{-1} U)_{T_1 T_2} \\ 0 & (U^T P^{-1})_{T_2 T_1} & (B * Y_i)_{T_2 T_2} \end{pmatrix}.$$
Verify the three column blocks of the product over $\mathbb{F}_2$:
- Column block 1: $P^{-1} P_{\cdot Y'} = \binom{I_{Y'}}{0}$, and $U^T_{T_2 \cdot} P^{-1} P_{\cdot Y'} + U^T_{T_2 Y'} = U^T_{T_2 Y'} + U^T_{T_2 Y'} = 0$.
- Column block 2: equals $(P^{-1}_{Y' T_1}, P^{-1}_{T_1 T_1}, (U^T P^{-1})_{T_2 T_1})^T$ directly.
- Column block 3: $P^{-1} U_{\cdot T_2}$ on top, and $U^T_{T_2 \cdot} P^{-1} U_{\cdot T_2} + Z_{T_2 T_2} = (B * Y_i)_{T_2 T_2}$ on bottom.

Taking $\det_{\mathbb{F}_2}$ of both sides:
- Left factor is block lower-triangular with diagonal blocks $P^{-1}$ and $I_{T_2}$, so its determinant is $\det_{\mathbb{F}_2}(P^{-1}) = 1$.
- Middle factor expands along its middle column block $(0, I_{T_1}, 0)^T$ to give $\det_{\mathbb{F}_2}\begin{pmatrix} P_{Y' Y'} & U_{Y' T_2} \\ U^T_{T_2 Y'} & Z_{T_2 T_2} \end{pmatrix} = \det_{\mathbb{F}_2}(B[Y' \cup T_2]) = \det_{\mathbb{F}_2}(B[Y_i \Delta T])$.
- Right factor is block upper-triangular with diagonal blocks $I_{Y'}$ and $(B * Y_i)[T_1 \cup T_2] = (B * Y_i)[T]$, so its determinant is $\det_{\mathbb{F}_2}((B * Y_i)[T])$.

Hence $\det_{\mathbb{F}_2}((B * Y_i)[T]) = \det_{\mathbb{F}_2}(B[Y_i \Delta T])$. $\square$

**Step 3 (Invoke Geelen–Iwata–Murota 2003).**
For every $F' \subseteq W_i$, putting $T = F' \Delta S_i \subseteq W_i$:
$$Y_i \Delta T = (e_i \cup S_i) \Delta (F' \Delta S_i) = e_i \cup F'$$
(since $e_i \cap W_i = \emptyset$). By the Claim,
$$\det_{\mathbb{F}_2}(B_i^*[F' \Delta S_i]) = \det_{\mathbb{F}_2}((B * Y_i)[T]) = \det_{\mathbb{F}_2}(B[e_i \cup F']).$$
Thus $D_i = \mathbb{D}(B_i^*) \Delta S_i$ is a twist-represented (even) linear delta-matroid over $\mathbb{F}_2$ whose feasible sets are precisely $\mathcal{F}_i$. Hence there exists $R' \subseteq [n] \setminus \{i\}$ with $\det_{\mathbb{F}_2}(B_{R' \cup \{i\}}) = 1$ iff $\delta(D_i, \Pi_i) = 0$. Running Geelen–Iwata–Murota's $O(|W_i|^4) = O(n^4)$ algorithm on $(D_i, \Pi_i)$ for each $i \in [n]$ decides the problem in deterministic $O(n^5)$ time (output **YES** iff $\delta(D_i, \Pi_i) > 0$ for every $i$ with $\operatorname{rank}_{\mathbb{F}_2}(B[e_i, W_i]) = 2$). $\square$

---

## 4. Exact Verification Notes
- See `verify.py` for exhaustive exact-arithmetic verification (zero floats, zero `/` or `//`):
  1. Tests Lemmas 1–3 by comparing all $n!$ permutations of the combinatorial `gdr` rule against `all det(A_S) == 1` and `all nonempty det(B_R) == 0` for small graphs including $n=1, 2$ (empty and $C_4$), $C_6$, `n=4` even-PM chord-swap graphs, and pseudorandom graphs (including rank-1 block graphs).
  2. Tests Lemma 4 (irreducibility of $\Phi_{3^{r+1}}(x)$ over $\mathbb{F}_2$ for $r = 0, 1, 2$ by verifying $\operatorname{ord}_{3^{r+1}}(2) = 2 \cdot 3^r$ and checking no irreducible factor of degree $\le d/2$ divides $\Phi_{3^{r+1}}$).
  3. Tests Theorem 1's exact identity $\det_{\mathbb{K}_1}(M^{(i)}(\hat{y})) = P_i(\hat{y})^2$ (evaluating $P_i(\hat{y}) = \sum_{R \ni i} \det_{\mathbb{F}_2}(B_R)\prod_{j\notin R}\hat{y}_j$ explicitly over $\mathbb{F}_{64}$ on $C_6$ and $n=4$ cases), the witness extraction routine returning $R$ with $\det_{\mathbb{F}_2}(B_R) = 1$, and the L104 descent returning $S \subseteq R$ with $\det_{\mathbb{F}_2}(A_S) = 0$ (including an explicit $n=4$ graph where $\det_{\mathbb{F}_2}(B_R)=1$ yet $\det_{\mathbb{F}_2}(A_R)=1$, triggering recursive descent).
  4. Tests Theorem 2's contraction-to-twist matrix identity $\det_{\mathbb{F}_2}(B_i^*[F' \Delta S_i]) = \det_{\mathbb{F}_2}(B[e_i \cup F'])$ across ALL $2^{|W_i|}$ subsets $F' \subseteq W_i$ for multiple $n=3, 4$ graphs (including cases where $S_i$ splits two distinct pairs $e_j, e_k$!).
- **Gate 2 check item:** Confirm directly from Geelen–Iwata–Murota (2003, *JCTB* **88**(2):377–398, `doi:10.1016/S0095-8956(03)00039-X`) that their $O(n^4)$ augmenting-path algorithm is deterministic over $\mathbb{F}_2$ (or over any finite field $\mathbb{F}_{2^d}$ of characteristic $2$, which preserves all minors of $B_i^*$ identically). Note that Theorem 1 is completely self-contained and does not depend on any external theorem.
