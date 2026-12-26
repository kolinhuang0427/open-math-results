# Randomized Polynomial-Time Complexity of Equivalence and Equation Solvability for $(S_3, \cdot, [\cdot, \cdot])$ and $(D_{2p}, \cdot, [\cdot, \cdot])$

## 1. Problem Statement and Main Results

Source: Gábor Horváth and Csaba Szabó, *The extended equivalence and equation solvability problems for groups*, *Discrete Mathematics & Theoretical Computer Science* **13:4** (2011), 23–32, Section 4, Problem 2 (p. 31; `doi:10.46298/dmtcs.536`, canonical VoR PDF `282,996` B, `10` pp., SHA-256 `131fcc87978262cc71d6ad4e5b15bc11c76a9047ff73c7912b50db31360f6b8e`):

> **Problem 2** Determine the complexity of the equivalence and equation solvability problems for $(S_3, \cdot, [, ])$.

See also Michael Kompatscher, *Some notes on extended equation solvability and identity checking for groups*, *Acta Math. Hungar.* (2019), `arXiv:1808.07776v1`, Question 1 (asking for the complexity of $\mathrm{Eq}(D_{2p}, \cdot, [\cdot, \cdot])$ and $\mathrm{Id}(D_{2p}, \cdot, [\cdot, \cdot])$ for every odd prime $p$, with $D_6 = S_3$).

For a finite algebra $\mathbf{A}$, the **equivalence problem** $\mathrm{Id}(\mathbf{A})$ asks, given two term or polynomial expressions $s, t$ over $\mathbf{A}$, whether $\mathbf{A} \models s \approx t$ (they define the same function on $\mathbf{A}$); the **equation solvability problem** $\mathrm{Eq}(\mathbf{A})$ asks whether there exists an assignment in $\mathbf{A}$ satisfying $s = t$. Input size is the syntactic length (number of leaves/operations) of the expressions $s, t$ (Section 1, p. 23). Here $[x, y] = x^{-1} y^{-1} x y$ (Section 2, p. 25).

**Theorem 1 (Main Result for $S_3$).** *For both term and polynomial expressions over $(S_3, \cdot, [\cdot, \cdot])$ (and even if unary inversion $x \mapsto x^{-1}$ is additionally included in the signature), letting $L = L(s) + L(t)$ be the total leaf count and $n \le L$ the number of distinct variables:*
1. *The equivalence problem $\mathrm{Id}(S_3, \cdot, [\cdot, \cdot])$ is in $\mathrm{coRP}$ (with one-sided error $\le 2^{-r}$ in $O(|s| + |t| + L^2 (n + 1)^2 + r L (n + 1)^4)$ time, and certified non-equivalence witness search in randomized polynomial time).*
2. *The equation solvability problem $\mathrm{Eq}(S_3, \cdot, [\cdot, \cdot])$ is in $\mathrm{RP}$ (with one-sided error $\le 2^{-r}$ in $O(|s| + |t| + r L^2 (n + 1)^4)$ time, and certified solution search in randomized polynomial time).*

**Corollary 2 (Ruling out $\mathrm{NP}$/$\mathrm{coNP}$-Completeness).** *Unless $\mathrm{NP} = \mathrm{RP}$ (which collapses the polynomial hierarchy to $\mathrm{PH} = \Sigma_2^P = \Pi_2^P$), neither $\mathrm{Id}(S_3, \cdot, [\cdot, \cdot])$ is $\mathrm{coNP}$-complete nor $\mathrm{Eq}(S_3, \cdot, [\cdot, \cdot])$ is $\mathrm{NP}$-complete. Conditional on standard derandomization ($\mathrm{P} = \mathrm{RP}$, e.g. $\mathrm{P} = \mathrm{BPP}$), both problems lie in $\mathrm{P}$.*

This sharply contrasts $(S_3, \cdot, [\cdot, \cdot])$ with $(A_4, \cdot, [\cdot, \cdot])$, where equivalence is $\mathrm{coNP}$-complete and equation solvability is $\mathrm{NP}$-complete (Horváth–Szabó 2011, p. 24).

**Theorem 3 (All Odd-Prime Dihedral Groups).** *For every fixed odd prime $p$, let $D_{2p} \cong \mathbb{F}_p \rtimes \mathbb{F}_2$ be the dihedral group of order $2p$ (with $D_6 \cong S_3$). Letting $L = L(s) + L(t)$ be the total leaf count and $n \le L$ the number of distinct variables, $\mathrm{Id}(D_{2p}, \cdot, [\cdot, \cdot]) \in \mathrm{coRP}$ (time $O(|s| + |t| + L^2 (n + 1)^2 + r L (n + 1)^4)$) and $\mathrm{Eq}(D_{2p}, \cdot, [\cdot, \cdot]) \in \mathrm{RP}$ (time $O(|s| + |t| + r L^{p - 1} (n + 1)^4)$), with certified witness/solution search in randomized polynomial time.*

**Theorem 4 (Deterministic $\mathrm{P}$ for the Single-Basis / Subcube Fragment).** *For every fixed odd prime $p$, if all $\mathbb{F}_2$-linear forms arising in the compiled normal form of $(s, t)$ over $(D_{2p}, \cdot, [\cdot, \cdot])$ belong to a single basis of $\mathbb{F}_2^n$ (equivalently, after a global $\mathrm{GL}_n(\mathbb{F}_2)$ change of variables and discarding any empty subspaces, all affine subspaces are axis-aligned subcubes), then both equivalence and equation solvability are decidable in **deterministic polynomial time**. Letting $m = \sum_{i=0}^n m_i \le 2L$ be the total number of surviving subcubes, the post-compilation ROABP phase runs in $O((m + 1)^3 (n + 1))$ time for equivalence and $O((m + 1)^{3(p - 1)} (n + 1))$ time for solvability, and total end-to-end deterministic time adds $O(|s| + |t| + L^2 (n + 1)^2 + (n + 1)^3)$ for compilation and basis change (plus $O(L^{p - 1} (n + 1))$ for subcube-intersection setup in $\mathrm{Eq}$).*

---

## 2. Exact Semidirect Normal Form over $(D_{2p}, \cdot, [\cdot, \cdot])$

Fix an odd prime $p$ (taking $p = 3$ gives $D_6 \cong S_3$). Realize $D_{2p} \cong \mathbb{F}_p \rtimes \mathbb{F}_2$ as the set $\mathbb{F}_p \times \mathbb{F}_2$ with multiplication
$$(a_1, b_1) \cdot (a_2, b_2) = \bigl(a_1 + (-1)^{b_1} a_2 \bmod p,\;\; b_1 \oplus b_2\bigr),$$
where $b_1, b_2 \in \{0, 1\} = \mathbb{F}_2$, $\oplus$ denotes addition in $\mathbb{F}_2$, and $(-1)^0 = 1$, $(-1)^1 = -1 \equiv p - 1 \pmod p$. The identity is $(0, 0)$ and the inverse is $(a, b)^{-1} = (-(-1)^b a \bmod p,\; b)$.

**Lemma 1 (Closed-Form Commutator).** *For all $(a_1, b_1), (a_2, b_2) \in \mathbb{F}_p \times \mathbb{F}_2$,*
$$[(a_1, b_1), (a_2, b_2)] = \bigl(-2(-1)^{b_1} b_2 a_1 + 2(-1)^{b_2} b_1 a_2 \bmod p,\;\; 0\bigr),$$
*where $b_1, b_2 \in \{0, 1\}$ are embedded in $\mathbb{F}_p$. For $p = 3$, since $-2 \equiv 1 \pmod 3$, this simplifies to $\bigl((-1)^{b_1} b_2 a_1 - (-1)^{b_2} b_1 a_2 \bmod 3,\; 0\bigr)$.*

*Proof.* Direct multiplication gives
$$(a_1, b_1)^{-1}(a_2, b_2)^{-1} = \bigl(-(-1)^{b_1} a_1 - (-1)^{b_1 \oplus b_2} a_2,\; b_1 \oplus b_2\bigr), \qquad (a_1, b_1)(a_2, b_2) = \bigl(a_1 + (-1)^{b_1} a_2,\; b_1 \oplus b_2\bigr).$$
Multiplying these two pairs yields second coordinate $(b_1 \oplus b_2) \oplus (b_1 \oplus b_2) = 0$ and first coordinate modulo $p$:
$$-(-1)^{b_1} a_1 - (-1)^{b_1 \oplus b_2} a_2 + (-1)^{b_1 \oplus b_2}\bigl(a_1 + (-1)^{b_1} a_2\bigr) = (-1)^{b_1}\bigl((-1)^{b_2} - 1\bigr) a_1 + (-1)^{b_2}\bigl(1 - (-1)^{b_1}\bigr) a_2.$$
For $b \in \{0, 1\}$, we have $(-1)^b - 1 = -2b$ and $1 - (-1)^b = 2b$ identically in $\mathbb{F}_p$. Substituting gives the stated formula. $\square$

Let $x_1 = (a_1, b_1), \dots, x_n = (a_n, b_n)$ be variables over $D_{2p}$, and put $a_0 := 1$. For any expression $u(x_1, \dots, x_n)$ in the signature $(\cdot, [\cdot, \cdot], {}^{-1})$ (plus optional constants from $D_{2p}$), let $|u|$ be the syntactic size (total number of nodes in the parse tree of $u$) and $L(u)$ the number of leaves (variable and constant occurrences, so $1 \le L(u) \le |u|$).

**Lemma 2 (Linear-Size Affine-Subspace Compilation).** *In deterministic time $O(|u| + L(u)^2 (n + 1))$, any expression $u(x_1, \dots, x_n)$ compiles to an $\mathbb{F}_2$-affine form $B_u(b) = \beta_0 \oplus \bigoplus_{i=1}^n \beta_i b_i$ and a multiset of $m \le L(u)$ signed affine terms $(i_k, c_k, D_k, \mathcal{E}_k)$ ($i_k \in \{0, \dots, n\}$, $c_k \in \mathbb{F}_p^*$, $D_k : \mathbb{F}_2^n \to \mathbb{F}_2$ affine, and $\mathcal{E}_k$ a system of at most $L(u)$ $\mathbb{F}_2$-affine equations defining an affine subspace $H_k \subseteq \mathbb{F}_2^n$) such that for all $(a, b) \in \mathbb{F}_p^n \times \mathbb{F}_2^n$,*
$$u(a, b) = \bigl(A_u(a, b),\; B_u(b)\bigr), \qquad A_u(a, b) \equiv \sum_{k=1}^m c_k (-1)^{D_k(b)} \mathbf{1}_{H_k}(b) \cdot a_{i_k} \pmod p.$$
*Splitting each sign via $(-1)^{D_k(b)} = \mathbf{1}_{\{D_k(b)=0\}} - \mathbf{1}_{\{D_k(b)=1\}}$ yields, in $O(|u| + L(u)^2 (n + 1))$ deterministic time, unsigned affine-subspace decompositions*
$$A_u(a, b) \equiv g_0(b) + \sum_{i=1}^n a_i g_i(b) \pmod p, \qquad g_i(b) \equiv \sum_{j=1}^{m_i} w_{i, j} \mathbf{1}_{U_{i, j}}(b) \pmod p,$$
*with $w_{i, j} \in \mathbb{F}_p^*$, each $U_{i, j} \subseteq \mathbb{F}_2^n$ given by at most $L(u) + 1$ $\mathbb{F}_2$-affine equations, and $\sum_{i=0}^n m_i \le 2 L(u)$.*

*Proof.* First collapse consecutive double inverses $(v^{-1})^{-1} = v$ in a single $O(|u|)$-time traversal. The resulting parse tree $u'$ computes the same function over $D_{2p}$, preserves the leaf count $L(u') = L(u)$, has exactly $2L(u) - 1$ non-inversion nodes (leaves and binary operations), and has at most one unary inversion directly above each non-inversion node, so $|u'| \le 4L(u) - 2 = O(L(u))$. (In particular, any chain of $K$ nested unary inverses collapses to depth at most $1$ in $O(K)$ time.)

By structural induction on the parse tree $u'$:
- **Constant leaf $(c, d) \in \mathbb{F}_p \times \mathbb{F}_2$:** $B_u = d$; if $c = 0$, empty list ($m = 0 \le 1$); if $c \neq 0$, single term $(0, c, 0, \emptyset)$ ($m = 1 = L(u)$).
- **Variable leaf $x_i$:** $B_u = b_i$ and single term $(i, 1, 0, \emptyset)$ ($m = 1 = L(u)$).
- **Inverse $u = u_1^{-1}$:** $B_u = B_{u_1}$ and $A_u = -(-1)^{B_{u_1}} A_{u_1}$; replace each term $(i_k, c_k, D_k, \mathcal{E}_k)$ of $u_1$ by $(i_k, -c_k \bmod p, D_k \oplus B_{u_1}, \mathcal{E}_k)$. Term count $m = m(u_1) \le L(u_1) = L(u)$ and equation counts are unchanged.
- **Product $u = u_1 \cdot u_2$:** $B_u = B_{u_1} \oplus B_{u_2}$ and $A_u = A_{u_1} + (-1)^{B_{u_1}} A_{u_2}$; keep all terms of $u_1$ unchanged and replace $D_k \leftarrow D_k \oplus B_{u_1}$ in every term of $u_2$. Term count is $m(u_1) + m(u_2) \le L(u_1) + L(u_2) = L(u)$.
- **Commutator $u = [u_1, u_2]$:** By Lemma 1, $B_u = 0$ and $A_u = -2(-1)^{B_{u_1}} B_{u_2} A_{u_1} + 2(-1)^{B_{u_2}} B_{u_1} A_{u_2} \pmod p$. Since $B_r(b) \in \{0, 1\}$ equals $\mathbf{1}_{\{B_r(b) = 1\}}(b)$ in $\mathbb{F}_p$, we multiply every term of $u_1$ by $-2 \bmod p$, update $D_k \leftarrow D_k \oplus B_{u_1}$, and attach the single $\mathbb{F}_2$-affine equation $B_{u_2}(b) = 1$ to the edge $(u, u_1)$ (implicitly appending it to $\mathcal{E}_k$ for every term from $u_1$); symmetrically, we multiply every term of $u_2$ by $2 \bmod p$, update $D_k \leftarrow D_k \oplus B_{u_2}$, and attach $B_{u_1}(b) = 1$ to the edge $(u, u_2)$. Term count is $m(u_1) + m(u_2) \le L(u_1) + L(u_2) = L(u)$, and each $\mathcal{E}_k$ gains at most $1$ equation per ancestor commutator node, so $|\mathcal{E}_k| \le L(u) - 1 < L(u)$.

To avoid copying equation lists at internal nodes, each node stores only $(i_k, c_k, D_k)$ and its leaf identifier per term (processing at most $L(u)$ terms in $O(n + 1)$ bit operations per term at each of the $|u'| \le 4L(u) - 2$ nodes, taking $O(L(u)^2 (n + 1))$ total time), and records any commutator equation on the corresponding edge of $u'$. Once the root is reached, walking the leaf-to-root path of each surviving term (at most $L(u) - 1$ commutator equations of length $n + 1$ each) writes out all $\mathcal{E}_k$ explicitly in $O(L(u)^2 (n + 1))$ total time. Finally, splitting $(-1)^{D_k(b)} = \mathbf{1}_{\{D_k(b)=0\}} - \mathbf{1}_{\{D_k(b)=1\}}$ doubles the term count to at most $2 L(u)$ and adds one equation to each system, again in $O(L(u)^2 (n + 1))$ time. Including the initial $O(|u|)$ double-inverse collapse gives $O(|u| + L(u)^2 (n + 1))$ total deterministic time. $\square$

---

## 3. Valiant–Vazirani Mod-$p$ Affine Zero-Testing ($\mathrm{coRP}$ / $\mathrm{RP}$)

Given an odd prime $p$ and an unsigned affine-subspace sum
$$g(b) := \sum_{j=1}^m w_j \mathbf{1}_{U_j}(b) \pmod p \qquad (b \in \mathbb{F}_2^n, \; w_j \in \mathbb{F}_p^*, \; U_j \subseteq \mathbb{F}_2^n \text{ affine}),$$
let $S(g) := \{b \in \mathbb{F}_2^n : g(b) \not\equiv 0 \pmod p\}$ be its support.

**Lemma 3 (Exact Subspace Summation in Deterministic Polynomial Time).** *For any affine subspace $K \subseteq \mathbb{F}_2^n$ given by at most $n + 1$ $\mathbb{F}_2$-affine equations, the modular sum*
$$M_g(K) := \sum_{b \in K} g(b) \pmod p$$
*is computable in deterministic time $O(m \cdot (q + n + 1)(n + 1)^2)$ (where $q$ is the maximum number of equations specifying any $U_j$).*

*Proof.* By linearity of summation modulo $p$,
$$M_g(K) \equiv \sum_{j=1}^m w_j \sum_{b \in K} \mathbf{1}_{U_j}(b) \equiv \sum_{j=1}^m w_j \, |U_j \cap K| \pmod p.$$
For $n = 0$, each system consists solely of constant equations $0 = \gamma$ ($\gamma \in \mathbb{F}_2$), so $|U_j \cap K|$ equals $1$ if all $\gamma = 0$ and $0$ otherwise, computable in $O(q + 1)$ time per $j$. For $n \ge 1$ and each $j \in \{1, \dots, m\}$, $U_j \cap K$ is the solution set of the combined $\mathbb{F}_2$-linear system (at most $q + n + 1$ equations in $n$ variables). Gaussian elimination over $\mathbb{F}_2$ determines in $O((q + n) n^2)$ time whether $U_j \cap K = \emptyset$ (size $0$) or nonempty of rank $r_j \in \{0, \dots, n\}$, in which case $|U_j \cap K| = 2^{n - r_j}$. Computing $2^{n - r_j} \bmod p$ (for $p = 3$, simply $1$ if $n - r_j$ is even and $2$ if odd) and summing modulo $p$ yields $M_g(K)$ exactly. $\square$

**Lemma 4 (Valiant–Vazirani Isolation Over $\mathbb{F}_2^n$).** *Let $S \subseteq \mathbb{F}_2^n$ be any subset with $|S| \ge 2$ (so $n \ge 1$). Let $k \in \{2, 3, \dots, n + 1\}$ be the unique integer satisfying $2^{k - 2} < |S| \le 2^{k - 1}$. Sample $A \in \mathbb{F}_2^{k \times n}$ and $v \in \mathbb{F}_2^k$ independently and uniformly at random, and set $K := \{b \in \mathbb{F}_2^n : A b = v\}$. Then*
$$\Pr_{A, v}\bigl[|S \cap K| = 1\bigr] > \frac{1}{8}.$$

*Proof.* First verify pairwise independence of the events $E_b := \{A b = v\}$ for $b \in \mathbb{F}_2^n$:
- For any fixed $b \in \mathbb{F}_2^n$, since $v$ is uniform in $\mathbb{F}_2^k$ and independent of $A$, $\Pr[E_b] = 2^{-k}$.
- For any distinct $b, b' \in \mathbb{F}_2^n$, set $d := b \oplus b' \neq 0$, and fix a coordinate $r$ with $d_r = 1$. Conditioning on all columns of $A$ other than column $r$, the vector $A d$ is uniform in $\mathbb{F}_2^k$, so $\Pr[A d = 0] = 2^{-k}$. Because $v$ is independent of $A$, the events $\{A d = 0\}$ and $\{v = A b\}$ are independent; hence $\Pr[E_b \cap E_{b'}] = \Pr[A d = 0] \cdot \Pr[v = A b] = 2^{-2k}$.

Let $X := |S \cap K| = \sum_{b \in S} \mathbf{1}_{E_b}$. For every integer $X \ge 0$, the pointwise inequality $\mathbf{1}_{X = 1} \ge X - X(X - 1) = X - 2 \binom{X}{2}$ holds (equality at $X \in \{0, 1, 2\}$, and $0 > X(2 - X)$ for $X \ge 3$). Taking expectations:
$$\Pr[X = 1] \ge \mathbb{E}[X] - 2\mathbb{E}\!\left[\binom{X}{2}\right] = \frac{|S|}{2^k} - \frac{|S|(|S| - 1)}{2^{2k}} = \frac{|S|}{2^k}\!\left(1 - \frac{|S| - 1}{2^k}\right).$$
Since $2^{k - 2} < |S| \le 2^{k - 1}$, we have $\frac{|S|}{2^k} > \frac{1}{4}$ and $\frac{|S| - 1}{2^k} < \frac{1}{2}$, so $\Pr[X = 1] > \frac{1}{4}\bigl(1 - \frac{1}{2}\bigr) = \frac{1}{8}$. $\square$

**Proposition 5 (Mod-$p$ Affine Zero-Testing in $\mathrm{coRP}$ and Witness Search).** *Given $g(b) = \sum_{j=1}^m w_j \mathbf{1}_{U_j}(b) \pmod p$ on $\mathbb{F}_2^n$ (with each $U_j$ having $\le q$ equations) and error parameter $r \ge 1$:*
1. *(Zero-Testing Algorithm $\mathsf{IsNonZero}(g, r)$.)* First compute $M_g(\mathbb{F}_2^n)$ via Lemma 3; if $M_g(\mathbb{F}_2^n) \not\equiv 0 \pmod p$, return $\mathsf{NONZERO}$. If $n = 0$, return $\mathsf{ZERO}$. Otherwise ($n \ge 1$), for each $k \in \{2, 3, \dots, n + 1\}$, repeat $R = 6r$ times: draw uniform $A \in \mathbb{F}_2^{k \times n}$ and $v \in \mathbb{F}_2^k$, set $K = \{A b = v\}$, compute $M_g(K)$ via Lemma 3, and return $\mathsf{NONZERO}$ if $M_g(K) \not\equiv 0 \pmod p$. If all checks return $0$, return $\mathsf{ZERO}$.
2. *(One-Sided Error.)* If $g \equiv 0 \pmod p$, $\mathsf{IsNonZero}(g, r)$ returns $\mathsf{ZERO}$ with probability $1$. If $g \not\equiv 0 \pmod p$, it returns $\mathsf{NONZERO}$ with probability at least $1 - (7/8)^{6r} > 1 - 2^{-r}$ (and deterministically if $n = 0$). The running time is $O(r m (q + n + 1)(n + 1)^3)$ (or $O(r m (n + 1)^4)$ after reducing each $U_j$ to $\le n$ independent equations once in preprocessing).
3. *(Certified Witness Search.)* If $g \not\equiv 0 \pmod p$, then for $n = 0$ return the empty tuple $()$ directly after confirming $g(()) \not\equiv 0 \pmod p$; for $n \ge 1$, running coordinate-by-coordinate self-reducibility (for $i = 1, \dots, n$, calling $\mathsf{IsNonZero}(g|_{b_1 = b^*_1, \dots, b_{i-1}=b^*_{i-1}, b_i = 0},\; \lceil \log_2(2n) \rceil + r)$ to choose $b^*_i \in \{0, 1\}$, then verifying $g(b^*) \not\equiv 0 \pmod p$ deterministically) outputs a verified witness $b^* \in S(g)$ with probability at least $1 - 2^{-r}$ and never outputs a false witness.

*Proof.* If $g \equiv 0 \pmod p$, then $M_g(K) = 0$ for every $K$, so $\mathsf{ZERO}$ is returned with probability $1$. If $S(g) \neq \emptyset$:
- If $|S(g)| = 1$, say $S(g) = \{b^*\}$, then $M_g(\mathbb{F}_2^n) = g(b^*) \not\equiv 0 \pmod p$, so the $k = 0$ check returns $\mathsf{NONZERO}$ deterministically.
- If $|S(g)| \ge 2$ (which forces $n \ge 1$), let $k \in \{2, \dots, n + 1\}$ be the unique index with $2^{k - 2} < |S(g)| \le 2^{k - 1}$. On each independent trial at this $k$, Lemma 4 gives $\Pr[|S(g) \cap K| = 1] > \frac{1}{8}$; whenever $S(g) \cap K = \{b^*\}$, we have $M_g(K) = \sum_{b \in K} g(b) \equiv g(b^*) \not\equiv 0 \pmod p$. Across $6r$ independent trials, the probability of missing all of them is at most $(7/8)^{6r} = (117649 / 262144)^r < 2^{-r}$.

For witness search, at each bit $i \in \{1, \dots, n\}$ the invariant $g|_{b_1 = b^*_1, \dots, b_{i-1} = b^*_{i-1}} \not\equiv 0 \pmod p$ fails to be preserved only if the $b_i = 0$ restriction is nonzero yet $\mathsf{IsNonZero}$ returns $\mathsf{ZERO}$ (probability $< 2^{-r} / (2n)$). By the union bound over $n$ coordinates, the invariant holds through $i = n$ with probability $> 1 - 2^{-r - 1} > 1 - 2^{-r}$, producing $b^*$ with $g(b^*) \not\equiv 0 \pmod p$, which is verified deterministically. $\square$

---

## 4. Proofs of Theorems 1, 3, 4 and Corollary 2

### Proof of Theorems 1 and 3 (Equivalence and Equation Solvability for $(D_{2p}, \cdot, [\cdot, \cdot])$)

Let $p$ be a fixed odd prime ($p = 3$ gives $D_6 \cong S_3$), and let $s(x_1, \dots, x_n)$ and $t(x_1, \dots, x_n)$ be input expressions over $(D_{2p}, \cdot, [\cdot, \cdot], {}^{-1})$ (with optional constants) of total leaf count $L = L(s) + L(t)$ and $n \le L$ distinct variables.

Apply Lemma 2 to $s$ and $t$ (in deterministic time $O(|s| + |t| + L^2 (n + 1))$) to obtain $(A_s, B_s)$ and $(A_t, B_t)$, and form the coordinate differences
$$B(b) := B_s(b) \oplus B_t(b) \pmod 2, \qquad A(a, b) := A_s(a, b) - A_t(a, b) \equiv g_0(b) + \sum_{i=1}^n a_i g_i(b) \pmod p,$$
where each $g_i(b) = \sum_{j=1}^{m_i} w_{i, j} \mathbf{1}_{U_{i, j}}(b) \pmod p$ and $\sum_{i=0}^n m_i \le 2L$. Pre-reduce each $U_{i, j}$ via $\mathbb{F}_2$-Gaussian elimination to at most $n$ independent equations (dropping empty $U_{i, j}$), in total deterministic time $O(L \cdot (L + n + 1)(n + 1)^2) = O(L^2 (n + 1)^2)$ (using $n \le L$).

For every $(a, b) \in \mathbb{F}_p^n \times \mathbb{F}_2^n$, we have $s(a, b) = t(a, b)$ iff $B(b) = 0$ and $A(a, b) \equiv 0 \pmod p$.

**Part 1: Equivalence ($\mathrm{Id} \in \mathrm{coRP}$).**
We have $s \approx t$ over $D_{2p}$ if and only if $B(b) = 0$ for all $b \in \mathbb{F}_2^n$ (i.e., all $n + 1$ coefficients of $B$ are $0$, checked deterministically in $O(n + 1)$ time) **and** $g_i(b) \equiv 0 \pmod p$ for all $i \in \{0, \dots, n\}$ and all $b \in \mathbb{F}_2^n$. (Indeed, for fixed $b \in \mathbb{F}_2^n$, $g_0(b) + \sum_{i=1}^n a_i g_i(b) \equiv 0 \pmod p$ for all $a \in \mathbb{F}_p^n$ iff $g_0(b) \equiv 0$ — set $a = 0$ — and $g_i(b) \equiv 0$ for all $i \ge 1$ — set $a = e_i$.)

Run $\mathsf{IsNonZero}(g_i, r)$ (Proposition 5) for each $i \in \{0, \dots, n\}$; reject ("not equivalent") if $B \not\equiv 0$ or any call returns $\mathsf{NONZERO}$, else accept ("equivalent").
- If $s \approx t$, then $B \equiv 0$ and every $g_i \equiv 0 \pmod p$, so all calls return $\mathsf{ZERO}$ and the algorithm accepts with probability $1$.
- If $s \not\approx t$, then either $B \not\equiv 0$ (rejected with probability $1$) or some $i^* \in \{0, \dots, n\}$ has $g_{i^*} \not\equiv 0 \pmod p$; on $i^*$ alone, $\mathsf{IsNonZero}(g_{i^*}, r)$ returns $\mathsf{NONZERO}$ with probability $> 1 - 2^{-r}$, so the algorithm rejects with probability $> 1 - 2^{-r}$.
- Total running time: $O(|s| + |t| + L^2 (n + 1)^2)$ for Lemma 2 compilation and pre-reduction, plus $\sum_{i=0}^n O(r m_i (n + 1)^4) = O(r L (n + 1)^4)$ for the Proposition 5 calls, giving $O(|s| + |t| + L^2 (n + 1)^2 + r L (n + 1)^4)$ total.
- For certified non-equivalence witness search, if $B \not\equiv 0$ pick any $b^*$ with $B(b^*) = 1$ (deterministic) and $a^* = 0$; otherwise run Proposition 5(3) on the failing $g_{i^*}$ to recover $b^*$ with $g_{i^*}(b^*) \not\equiv 0 \pmod p$, and choose $a^* = 0$ (if $i^* = 0$, or if $g_0(b^*) \not\equiv 0$) or $a^* = e_{i^*}$ (if $i^* \ge 1$ and $g_0(b^*) \equiv 0$), giving $A(a^*, b^*) \not\equiv 0 \pmod p$.

**Part 2: Equation Solvability ($\mathrm{Eq} \in \mathrm{RP}$).**
Let $H_B := \{b \in \mathbb{F}_2^n : B(b) = 0\}$. If $B \equiv 1$ (the constant $1$ form), then $H_B = \emptyset$ and $s = t$ has no solution; reject deterministically. Otherwise $H_B$ is a nonempty affine subspace of $\mathbb{F}_2^n$.

For any fixed $b \in H_B$, the linear equation $g_0(b) + \sum_{i=1}^n a_i g_i(b) \equiv 0 \pmod p$ has a solution $a \in \mathbb{F}_p^n$ **if and only if** either:
- there exists $i \in \{1, \dots, n\}$ with $g_i(b) \not\equiv 0 \pmod p$ (since $\mathbb{F}_p$ is a field, setting $a_i = -g_0(b) g_i(b)^{-1} \bmod p$ and $a_j = 0$ for $j \neq i$ solves it), **or**
- $g_0(b) \equiv 0 \pmod p$ (then $a = 0$ solves it).

Define $n + 1$ unsigned affine-subspace sums modulo $p$ on $\mathbb{F}_2^n$:
- For $i \in \{1, \dots, n\}$: $h_i(b) := \mathbf{1}_{H_B}(b) \cdot g_i(b) \equiv \sum_{j=1}^{m_i} w_{i, j} \mathbf{1}_{U_{i, j} \cap H_B}(b) \pmod p$ (at most $m_i$ subspaces).
- For $i = 0$: by Fermat's Little Theorem in $\mathbb{F}_p$, $1 - x^{p - 1} \equiv \mathbf{1}_{\{x \equiv 0 \pmod p\}}$ for all $x \in \mathbb{F}_p$. Hence
  $$h_0(b) := \mathbf{1}_{H_B}(b) \cdot \bigl(1 - g_0(b)^{p - 1}\bigr) \equiv \mathbf{1}_{H_B}(b) - \sum_{(j_1, \dots, j_{p-1}) \in \{1, \dots, m_0\}^{p - 1}} \Bigl(\prod_{\ell=1}^{p-1} w_{0, j_\ell}\Bigr) \mathbf{1}_{H_B \cap U_{0, j_1} \cap \dots \cap U_{0, j_{p-1}}}(b) \pmod p$$
  equals $1 \pmod p$ if $b \in H_B$ and $g_0(b) \equiv 0 \pmod p$, and $0 \pmod p$ otherwise! The number of subspaces in $h_0$ is at most $1 + m_0^{p - 1} \le 1 + (2L)^{p - 1}$ (for $p = 3$, at most $1 + 4L^2$), and each intersection is pre-reduced to $\le n$ independent equations over $\mathbb{F}_2$.

Thus $s = t$ has a solution in $D_{2p}^n$ **if and only if** at least one of $h_0, h_1, \dots, h_n$ is not identically $0 \pmod p$. Run $\mathsf{IsNonZero}(h_i, r)$ for $i = 0, 1, \dots, n$; accept ("solvable") if any call returns $\mathsf{NONZERO}$, else reject ("unsolvable").
- If $s = t$ is unsolvable, every $h_i \equiv 0 \pmod p$, so the algorithm rejects with probability $1$.
- If $s = t$ is solvable, some $i^* \in \{0, \dots, n\}$ has $h_{i^*} \not\equiv 0 \pmod p$, so $\mathsf{IsNonZero}(h_{i^*}, r)$ returns $\mathsf{NONZERO}$ with probability $> 1 - 2^{-r}$.
- Total running time: for fixed odd prime $p \ge 3$ (so $L^2 \le L^{p - 1}$), the $O(L^2 (n + 1)^2)$ compilation/pre-reduction and $O(L^{p - 1} (n + 1)^3)$ intersection pre-reduction are absorbed into $O(r L^{p - 1} (n + 1)^4)$ (with $r \ge 1$), giving $O(|s| + |t| + r L^{p - 1} (n + 1)^4)$ total (for $S_3$, $p = 3$: $O(|s| + |t| + r L^2 (n + 1)^4)$).
- Certified solution search: run Proposition 5(3) on a triggering $h_{i^*}$ to recover $b^* \in H_B$ with $h_{i^*}(b^*) \not\equiv 0 \pmod p$; if $i^* \ge 1$, set $a^*_{i^*} = -g_0(b^*) g_{i^*}(b^*)^{-1} \bmod p$ (others $0$), and if $i^* = 0$, set $a^* = 0$. Verify $s(a^*, b^*) = t(a^*, b^*)$ deterministically. $\square$

### Proof of Corollary 2

If $\mathrm{Eq}(S_3, \cdot, [\cdot, \cdot])$ were $\mathrm{NP}$-complete (or $\mathrm{Id}(S_3, \cdot, [\cdot, \cdot])$ were $\mathrm{coNP}$-complete), Theorem 1 would imply $\mathrm{NP} \subseteq \mathrm{RP}$ (hence $\mathrm{NP} = \mathrm{RP}$ since $\mathrm{RP} \subseteq \mathrm{NP}$). Then $\mathrm{NP} = \mathrm{RP} \subseteq \mathrm{BPP}$, hence $\mathrm{coNP} \subseteq \mathrm{BPP}$ (since $\mathrm{BPP}$ is closed under complement), and by induction on the levels of the polynomial hierarchy using $\mathrm{BPP}^{\mathrm{BPP}} = \mathrm{BPP}$ (Zachos 1988), $\mathrm{PH} = \mathrm{BPP}$. By the Sipser–Gács–Lautemann theorem ($\mathrm{BPP} \subseteq \Sigma_2^P \cap \Pi_2^P$), this collapses $\mathrm{PH} = \Sigma_2^P = \Pi_2^P$. Moreover, if $\mathrm{P} = \mathrm{RP}$ (which follows from $\mathrm{P} = \mathrm{BPP}$), then $\mathrm{P} = \mathrm{coRP}$ as well, placing both $\mathrm{Id}$ and $\mathrm{Eq}$ in $\mathrm{P}$. $\square$

### Proof of Theorem 4 (Deterministic $\mathrm{P}$ for the Single-Basis / Subcube Fragment)

Suppose all affine subspaces $U_1, \dots, U_m \subseteq \mathbb{F}_2^n$ in $g(b) = \sum_{j=1}^m w_j \mathbf{1}_{U_j}(b) \pmod p$ are defined by equations drawn from a single basis of $\mathbb{F}_2^n$. Applying the inverse change-of-basis matrix $M^{-1} \in \mathrm{GL}_n(\mathbb{F}_2)$ (in $O((n + 1)^3)$ deterministic time) rewrites every equation as a single-coordinate constraint $y_i = \sigma_i$ (or a constant equation $0 = \gamma$); discarding any empty subspace $U_j = \emptyset$ (e.g., those containing $0 = 1$ or contradictory constraints $y_i = 0$ and $y_i = 1$) leaves $m' \le m$ nonempty axis-aligned subcubes. If $m' = 0$, then $g \equiv 0 \pmod p$ immediately. Otherwise, relabeling the surviving subcubes as $U_1, \dots, U_{m'}$ (and writing $m$ for $m' \ge 1$ below), each has the product form
$$\mathbf{1}_{U_j}(b) = \prod_{i=1}^n \ell_{j, i}(b_i), \qquad \ell_{j, i}(b_i) \in \{1,\; b_i,\; 1 - b_i\}$$
(with the empty product equal to $1$ when $n = 0$).
For each coordinate $i \in \{1, \dots, n\}$ and bit $\sigma \in \{0, 1\}$, let $D_{i, \sigma} \in \mathbb{F}_p^{m \times m}$ be the diagonal matrix with $(j, j)$-entry $\ell_{j, i}(\sigma) \in \{0, 1\}$. Put $v^{(0)} := (w_1, \dots, w_m)^T \in \mathbb{F}_p^m$. Then for every $b = (b_1, \dots, b_n) \in \{0, 1\}^n$,
$$g(b) \equiv \mathbf{1}^T D_{n, b_n} \cdots D_{1, b_1} v^{(0)} \pmod p,$$
where $\mathbf{1} = (1, \dots, 1)^T \in \mathbb{F}_p^m$. Define subspaces $V_0, V_1, \dots, V_n \subseteq \mathbb{F}_p^m$ inductively by $V_0 := \mathrm{span}_{\mathbb{F}_p}\{v^{(0)}\}$ and
$$V_i := \mathrm{span}_{\mathbb{F}_p}\bigl(D_{i, 0}(V_{i-1}) \cup D_{i, 1}(V_{i-1})\bigr) \qquad (i = 1, \dots, n).$$
By induction on $i$, $V_i = \mathrm{span}_{\mathbb{F}_p}\{D_{i, b_i} \cdots D_{1, b_1} v^{(0)} : (b_1, \dots, b_i) \in \{0, 1\}^i\}$. Since $V_i \subseteq \mathbb{F}_p^m$, we have $\dim(V_i) \le m$ at every step, so maintaining a basis of $V_i$ by $\mathbb{F}_p$-Gaussian elimination on at most $2m$ vectors takes $O(m^3)$ deterministic time per coordinate, $O(m^3 (n + 1))$ post-compilation time total (including $n = 0$, where only $V_0$ is checked). Finally, since $\mathbf{1}^T$ is linear on $\mathbb{F}_p^m$,
$$g(b) \equiv 0 \pmod p \;\;\forall b \in \{0, 1\}^n \iff \mathbf{1}^T v \equiv 0 \pmod p \text{ for every basis vector } v \text{ of } V_n.$$
For equivalence ($\mathrm{Id}$), checking $B \equiv 0$ and applying this test to each $g_0, \dots, g_n$ (with $m = \sum_{i=0}^n m_i \le 2L$) takes $\sum_{i=0}^n O((m_i + 1)^3 (n + 1)) = O((m + 1)^3 (n + 1))$ post-compilation time (plus $O(|s| + |t| + L^2 (n + 1)^2 + (n + 1)^3)$ for Lemma 2 compilation, transforming the $\le 2L$ systems of $\le L + 1$ equations, and inverting $M$). For equation solvability ($\mathrm{Eq}$), when $B$ also lies in the single basis (with $B \equiv 1$ rejected deterministically), forming all intersections $U_{0, j_1} \cap \dots \cap U_{0, j_{p-1}} \cap H_B$ (in $O(L^{p - 1} (n + 1))$ time) and discarding empty intersections produces at most $1 + m_0^{p - 1}$ nonempty axis-aligned subcubes for $h_0$ (covering $m_0 = 0$, where $h_0 = \mathbf{1}_{H_B}$ has $1$ subcube) and at most $m_i$ for each $h_i$ ($i \ge 1$); running the same ROABP test decides solvability deterministically in $O((m + 1)^{3(p - 1)} (n + 1))$ post-compilation time (plus the same compilation and basis-change preprocessing). $\square$

---

## 5. Exact Derandomization Barrier for Unconditional Deterministic $\mathrm{P}$

Our proof reduces $\mathrm{Id}(S_3, \cdot, [\cdot, \cdot])$ in deterministic polynomial time to `MOD3-AFFINE-ZERO` (and conversely, any instance $\sum_{j=1}^m c_j \mathbf{1}_{U_j}(b) \equiv 0 \pmod 3$ embeds into a single polynomial expression $\prod_{j=1}^m t_j \approx (0, 0)$ over $(S_3, \cdot, [\cdot, \cdot])$, where each $t_j$ is an iterated commutator of $(c_j, 0)$ with the $\mathbb{F}_2$-linear forms defining $U_j$): deciding whether $g(b) = \sum_{j=1}^m w_j \mathbf{1}_{U_j}(b) \equiv 0 \pmod 3$ on $\mathbb{F}_2^n$ for general affine subspaces $U_j \subseteq \mathbb{F}_2^n$.

- Why black-box derandomization of Lemma 4 fails: any family of affine subspaces $K \subseteq \mathbb{F}_2^n$ that isolates an arbitrary unknown subset $S \subseteq \mathbb{F}_2^n$ of size up to $2^n$ requires $2^{\Omega(n)}$ subspaces.
- Why the Raz–Shpilka ROABP algorithm of Theorem 4 fails for multiple bases: fixing $(b_1, \dots, b_i)$ in a general affine subspace $\{M b = r\}$ shifts the residual system $M_{> i} b_{> i} = r + M_{\le i} b_{\le i}$ across up to $2^{\operatorname{rank}}$ distinct cosets, giving exponential state-space dimension when subspaces use incompatible bases.
- Connection to algebraic PIT: writing $z_i = (-1)^{b_i} \in \mathbb{F}_3$, a variable-disjoint pairing of $\mathbb{F}_2$-linear equations $b_u \oplus b_v = \beta_e$ encodes $\prod_{e=(u,v)} 2(1 + (-1)^{\beta_e} z_u z_v)$, which is formally multilinear over $\mathbb{F}_3$; hence deterministic `MOD3-AFFINE-ZERO` subsumes deterministic identity testing for unbounded-fan-in sums of products of disjoint quadratic binomials over $\mathbb{F}_3$ (a multi-order ROABP / depth-4 PIT problem whose deterministic polynomial-time solvability is open).

---

## Scope and Non-Claims

- Internal proof and exact finite verification only; this work is not externally peer-reviewed and is not formalized in Lean 4.
- **What is proved unconditionally:** $\mathrm{Id}(S_3, \cdot, [\cdot, \cdot]) \in \mathrm{coRP}$, $\mathrm{Eq}(S_3, \cdot, [\cdot, \cdot]) \in \mathrm{RP}$ (both terms and polynomials, with or without unary inverse, and with certified witness/solution search), the same $\mathrm{coRP}$/$\mathrm{RP}$ bounds for every odd-prime dihedral group $(D_{2p}, \cdot, [\cdot, \cdot])$, deterministic $\mathrm{P}$ for the single-basis/subcube fragment, and the corollary that neither problem is $\mathrm{coNP}$-complete/$\mathrm{NP}$-complete unless $\mathrm{NP} = \mathrm{RP}$ ($\mathrm{PH} = \Sigma_2^P = \Pi_2^P$).
- **What is NOT claimed:** This work does **not** prove unconditional deterministic polynomial time ($\mathrm{P}$) for general $(S_3, \cdot, [\cdot, \cdot])$ or $(D_{2p}, \cdot, [\cdot, \cdot])$ (derandomizing Valiant–Vazirani isolation for general `MOD3-AFFINE-ZERO` remains open), nor does it classify arbitrary non-dihedral finite groups $(G, \cdot, [\cdot, \cdot])$ in Problem 1.
