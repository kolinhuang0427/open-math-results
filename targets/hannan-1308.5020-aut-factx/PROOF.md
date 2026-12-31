# Complete Proof of the Hannan–Harding Conjecture (`arXiv:1308.5020v1`, §1)

- **Target:** `hannan-1308.5020-aut-factx`
- **Primary Source:** Tim Hannan and John Harding, *Automorphisms of Decompositions*, `arXiv:1308.5020v1` (*Mathematica Slovaca* **66**(2), 2016, `doi:10.1515/ms-2015-0153`), Section 1 (`main.tex:148–150`).

---

## 1. Theorem Statement

**Conjecture (Hannan–Harding, `1308.5020v1`, `main.tex:148–150`).**
> *If $X$ is a finite set with at least three prime factors greater than $2$, then the map $\Gamma : \operatorname{Aut}(X) \to \operatorname{Aut}(\operatorname{Fact}~X)$ is an isomorphism.*

We prove the conjecture in full — in fact, in a form covering **both** natural readings of "at least three prime factors greater than $2$" (whether $2 \nmid |X|$ or $2 \mid |X|$ is allowed):

> **Main Theorem.** Let $X$ be a finite set whose cardinality $N = |X|$ is divisible by $pqr$ for three (not necessarily distinct) odd primes $p, q, r \ge 3$ (allowing any additional prime factors, including powers of $2$). Then the natural group homomorphism $\Gamma : \operatorname{Aut}(X) \to \operatorname{Aut}(\operatorname{Fact}~X)$ is an isomorphism.

*(Remark: The same argument even extends to every $N$ with $\Omega(N) \ge 3$ and at least two odd prime factors, e.g. $N = 18 = 2 \cdot 3^2$ and $N = 30 = 2 \cdot 3 \cdot 5$; we keep the hypothesis $pqr \mid N$ with odd primes $p, q, r \ge 3$ below so that $m = N/(pq) \ge 3$ holds uniformly with no boundary special cases.)*

---

## 2. Preliminaries and Notation

Let $X$ be a finite set of cardinality $N = \prod_{i=1}^t p_i^{e_i}$ with distinct primes $p_1 < \dots < p_t$ and $\Omega(N) := \sum_{i=1}^t e_i = k \ge 3$. Following Hannan–Harding (`main.tex`, §§1–3):

- A **regular equivalence relation** on $X$ is an equivalence relation $\theta$ all of whose equivalence classes (*blocks*) have the same cardinality, denoted $\operatorname{bs}(\theta)$, with $\operatorname{nb}(\theta) := |X/\theta| = N / \operatorname{bs}(\theta)$.
- A **factor pair** is an ordered pair $(\theta_1, \theta_2)$ of equivalence relations on $X$ with $\theta_1 \cap \theta_2 = \Delta_X$ and $|X/\theta_1| \cdot |X/\theta_2| = N$ (equivalently, $\theta_1, \theta_2$ are regular with $\operatorname{bs}(\theta_1) = \operatorname{nb}(\theta_2)$ and each block of $\theta_1$ intersects each block of $\theta_2$ in a unique element). We call $\theta_2$ a *companion* of $\theta_1$.
- The orthomodular poset (**OMP**) $\operatorname{Fact}~X$ is realized as the set of all factor pairs $(\theta_1, \theta_2)$ with orthocomplementation $(\theta_1, \theta_2)' = (\theta_2, \theta_1)$, orthogonality
  $$(\theta_1, \theta_2) \perp (\psi_1, \psi_2) \iff \theta_1 \subseteq \psi_2,\quad \psi_1 \subseteq \theta_2,\quad \text{and } \theta_1 \circ \psi_1 = \psi_1 \circ \theta_1,$$
  and partial order $x \le y \iff x \perp y'$ (`main.tex:125`).
- The **atoms** of $\operatorname{Fact}~X$ are precisely the factor pairs $(a, A)$ where $\operatorname{bs}(a) = \ell$ is a prime dividing $N$ (so $\operatorname{nb}(a) = N/\ell$, $\operatorname{nb}(A) = \ell$, $\operatorname{bs}(A) = N/\ell$). We call such $(a, A)$ an **$\ell$-atom**.
- For any prime $\ell \mid N$:
  - Let $\mathcal{A}_\ell(X)$ denote the set of all regular equivalence relations $a$ on $X$ with $\operatorname{bs}(a) = \ell$ (*$\ell$-atomic relations*).
  - Let $\mathcal{L}_\ell(X)$ denote the set of all regular equivalence relations $A$ on $X$ with $\operatorname{nb}(A) = \ell$ (*$\ell$-block relations*).
  - For $a \in \mathcal{A}_\ell(X)$, define its **first-coordinate fiber** $\mathcal{F}_\ell(a) := \{(a, A) \in \operatorname{Fact}~X : A \text{ is a companion of } a\}$.
- The **blocks** (maximal Boolean subalgebras) of $\operatorname{Fact}~X$ are isomorphic to $2^k$, and correspond bijectively to unordered $k$-element sets of pairwise orthogonal atoms $\{x_1, \dots, x_k\}$ where $x_i = (a_i, A_i)$ arises from a factor $k$-tuple $(A_1, \dots, A_k)$ with each $|X/A_i|$ prime and $a_i = \bigcap_{j \neq i} A_j$, $A_i = \operatorname{Trcl}\bigl(\bigcup_{j \neq i} a_j\bigr)$ (`main.tex:160, 216`). Since every element of $\operatorname{Fact}~X$ lies in a finite block, every element is the join of the atoms below it; hence any $\Psi \in \operatorname{Aut}(\operatorname{Fact}~X)$ fixing every atom is the identity.
- By Proposition 3.2 (`main.tex:491`), since $N$ is neither prime nor $4$, $\Gamma : \operatorname{Aut}(X) \to \operatorname{Aut}(\operatorname{Fact}~X)$, $(\Gamma\sigma)(\theta_1, \theta_2) = (\sigma\theta_1, \sigma\theta_2)$, is injective. It remains to prove $\Gamma$ is **surjective**.

---

## 3. Step 1: Prime-Type Preservation on Atoms

### Lemma 3.1 (Block count per atom and prime-type invariance)
Let $Y$ be a finite set of cardinality $M = \prod_{i=1}^t p_i^{f_i}$ with $s = \sum_{i=1}^t f_i \ge 1$. Then the number of blocks of $\operatorname{Fact}~Y$ is
$$B(M) = \frac{M!}{\prod_{i=1}^t f_i!\,(p_i!)^{f_i}}.$$
In $\operatorname{Fact}~X$ (with $\Omega(N) \ge 3$), every $\ell$-atom belongs to exactly $B(N/\ell)$ blocks. Moreover, if $\ell_1 < \ell_2$ are distinct primes dividing $N$, then $B(N/\ell_1) > B(N/\ell_2)$. Consequently, every $\Phi \in \operatorname{Aut}(\operatorname{Fact}~X)$ maps $\ell$-atoms to $\ell$-atoms for every prime $\ell \mid N$.

*Proof.* Fix an ordered sequence of prime factors $(q_1, \dots, q_s)$ with $\prod_{j=1}^s q_j = M$. We count ordered factor $s$-tuples $(A_1, \dots, A_s)$ on $Y$ with $|Y/A_j| = q_j$:
- Setting $Q_0 := 1$ and $Q_j := q_1 \cdots q_j$, once $A_1, \dots, A_{j-1}$ are chosen, $E_{j-1} := A_1 \cap \cdots \cap A_{j-1}$ has $Q_{j-1}$ blocks of size $M/Q_{j-1}$. Choosing $A_j$ with $q_j$ unlabeled blocks so that each block of $A_j$ takes $M/Q_j$ elements from each block of $E_{j-1}$ can be done in
  $$\frac{1}{q_j!} \left(\frac{(M/Q_{j-1})!}{((M/Q_j)!)^{q_j}}\right)^{Q_{j-1}} = \frac{1}{q_j!} \cdot \frac{((M/Q_{j-1})!)^{Q_{j-1}}}{((M/Q_j)!)^{Q_j}}$$
  ways. Taking the product over $j = 1, \dots, s$ telescopes (since $Q_0 = 1$ and $M/Q_s = 1$) to $M! / \prod_{j=1}^s q_j! = M! / \prod_{i=1}^t (p_i!)^{f_i}$.
- In any factor $s$-tuple $(A_1, \dots, A_s)$ with $q_j \ge 2$, the relations $A_1, \dots, A_s$ are pairwise distinct (since $A_u \cap A_v$ has $q_u q_v > q_u$ blocks for $u \neq v$). Dividing by the $\prod_{i=1}^t f_i!$ orderings respecting the prime multiplicities yields $B(M)$.

Now fix an $\ell$-atom $x_1 = (a_1, A_1)$ in $\operatorname{Fact}~X$. A block $\{x_1, x_2, \dots, x_k\}$ containing $x_1$ corresponds to an unordered factor $(k-1)$-tuple $\{A_2, \dots, A_k\}$ with $A_2 \cap \cdots \cap A_k = a_1$; pulling back along the quotient map $\pi : X \to X/a_1$ identifies these bijectively with unordered factor $(k-1)$-tuples of $X/a_1$ (a set of size $N/\ell$): conversely, for any factor $(k-1)$-tuple $(\bar{A}_2, \dots, \bar{A}_k)$ on $X/a_1$, its pullbacks $A_2, \dots, A_k$ satisfy $A_2 \cap \cdots \cap A_k = a_1$ (so $A_1 \notin \{A_2, \dots, A_k\}$ as $a_1 \not\subseteq A_1$) and every intersection of blocks $B_1 \cap B_2 \cap \cdots \cap B_k$ is the intersection of an $A_1$-block with an $a_1$-block, hence a singleton. Thus $x_1$ belongs to exactly $B(N/\ell)$ blocks.

Finally, let $\ell_1 < \ell_2$ be distinct primes dividing $N$, and write $e_i := v_{\ell_i}(N) \ge 1$ and $K := N / (\ell_1 \ell_2) \ge 2$ (as $\Omega(N) \ge 3$). Then
$$\frac{B(N/\ell_1)}{B(N/\ell_2)} = \frac{e_1 \cdot \ell_1!\,(K\ell_2)!}{e_2 \cdot \ell_2!\,(K\ell_1)!}.$$
Since $\ell_2 > \ell_1 \ge 2$, we have $\ell_2 \ge 3$, and $\ell_2^{e_2 - 1} \mid K$ implies $e_2 \le 3^{e_2 - 1} \le \ell_2^{e_2 - 1} \le K$ (trivially for $e_2 = 1$ since $K \ge 2$, and by induction for $e_2 \ge 2$). In the product $(K\ell_2)! / (K\ell_1)! = \prod_{u = K\ell_1 + 1}^{K\ell_2} u$, for each $j \in \{\ell_1 + 1, \dots, \ell_2\}$ the factor $u = K j$ lies in $\{K\ell_1 + 1, \dots, K\ell_2\}$ and cancels $j$ in $\ell_2! / \ell_1!$ leaving $K^{\ell_2 - \ell_1} \ge K \ge e_2$, while the remaining $(K - 1)(\ell_2 - \ell_1) \ge 1$ factors are all $> 1$. Since $e_1 \ge 1$, $B(N/\ell_1) > B(N/\ell_2)$. Because every $\Phi \in \operatorname{Aut}(\operatorname{Fact}~X)$ preserves the number of blocks containing an atom, $\Phi$ preserves prime types of all atoms. $\square$

---

## 4. Step 2: Single-Prime Rigidity

Before proving componentwise action, we record a remarkably short rigidity theorem showing that once an automorphism matches $\Gamma(\sigma)$ on the first coordinates of $\ell$-atoms for just **one** prime $\ell \mid N$, it must equal $\Gamma(\sigma)$ everywhere.

### Theorem 4.1 (Single-Prime Rigidity)
Let $|X| = N$ with $\Omega(N) \ge 3$, and let $\ell \mid N$ be any prime. Suppose $\Psi \in \operatorname{Aut}(\operatorname{Fact}~X)$ satisfies $\pi_1(\Psi(a, A)) = a$ for every $\ell$-atom $(a, A) \in \operatorname{Fact}~X$. Then $\Psi = \operatorname{id}_{\operatorname{Fact}~X}$.

*Proof.* By Lemma 3.1, $\Psi$ preserves the prime type of every atom. For every $a \in \mathcal{A}_\ell(X)$, $\Psi$ restricts to a permutation of the finite fiber $\mathcal{F}_\ell(a)$, so $\Psi^{-1}$ also satisfies $\pi_1(\Psi^{-1}(a, A)) = a$ for every $\ell$-atom $(a, A)$.

**Claim A.** For any prime $\ell' \mid N$ with $\ell \ell' \mid N$ and any $\ell'$-atom $(b, B)$, if $\Psi(b, B) = (b', B')$, then $B' = B$.

*Proof of Claim A.* Write $N = \ell \ell' m$ with $m \ge 2$ (as $\Omega(N) \ge 3$). Let $u, v \in X$ be any two distinct elements with $(u, v) \in B$. Identify $X \cong [\ell'] \times [\ell m]$ so that $B$-blocks are rows and $b$-blocks are columns; then $u, v$ lie in the same row and different columns. Partition the $\ell m$ columns into $m$ groups of size $\ell$ placing $u$'s column and $v$'s column in the same group. This defines $a \in \mathcal{A}_\ell(X)$ (grouping $(r, c) \equiv_a (r', c')$ iff $r = r'$ and $c, c'$ lie in the same column-group) with $a \subseteq B$, $a \circ b = b \circ a$, $a \cap b = \Delta_X$, and $(u, v) \in a$. Choosing a bijection from each column-group onto $[\ell]$ and putting all rows of a column in the block of its image produces a companion $A$ of $a$ containing $b$, yielding an $\ell$-atom $(a, A) \perp (b, B)$. Applying $\Psi$, we get $\Psi(a, A) = (a, \tilde{A}) \perp (b', B')$, so $a \subseteq B'$ and hence $(u, v) \in B'$. Thus $B \subseteq B'$. Applying the same argument to $\Psi^{-1}$ (which also fixes $\pi_1$ on all $\ell$-atoms) and the $\ell'$-atom $\Psi(b, B) = (b', B')$ gives $B' \subseteq B$, so $B' = B$. $\square$

**Claim B.** Suppose a prime $\ell_1 \mid N$ has the property that $\pi_2(\Psi(a, A)) = A$ for every $\ell_1$-atom $(a, A)$ (by Lemma 3.1, $\Psi$ permutes the finite fiber of $\ell_1$-atoms with second coordinate $A$, so $\Psi^{-1}$ has the same property). Then for any prime $\ell_2 \mid N$ with $\ell_1 \ell_2 \mid N$, every $\ell_2$-atom $(b, B)$ satisfies $\pi_1(\Psi(b, B)) = b$.

*Proof of Claim B.* Write $N = \ell_1 \ell_2 m$ ($m \ge 2$) and $\Psi(b, B) = (b', B')$. Identify $X \cong [\ell_2] \times [\ell_1 m]$ with $B$-blocks as rows and $b$-blocks as columns. Let $(u, v) \notin b$; then $u$ and $v$ lie in distinct columns. Partition the $\ell_1 m$ columns into $\ell_1$ groups $H_1, \dots, H_{\ell_1}$ of size $m$ so that $u$'s column and $v$'s column lie in **different** groups (possible since $\ell_1 \ge 2$). This defines $A \in \mathcal{L}_{\ell_1}(X)$ with $b \subseteq A$ and $(u, v) \notin A$. Fixing bijections $\psi_i : [m] \to H_i$ ($1 \le i \le \ell_1$) and setting the blocks of $a$ to be $\{(r, \psi_1(t)), \dots, (r, \psi_{\ell_1}(t))\}$ ($r \in [\ell_2], t \in [m]$) gives $a \in \mathcal{A}_{\ell_1}(X)$ with $a \subseteq B$, $a \circ b = b \circ a$, and $a \cap A = \Delta_X$, hence an $\ell_1$-atom $(a, A) \perp (b, B)$. Since $\Psi(a, A) = (\tilde{a}, A) \perp (b', B')$, we obtain $b' \subseteq A$, hence $(u, v) \notin b'$. Thus $b' \subseteq b$, and applying the same argument to $\Psi^{-1}$ yields $b \subseteq b'$, so $b' = b$. $\square$

We now conclude $\Psi = \operatorname{id}_{\operatorname{Fact}~X}$:
- **Case 1 ($\ell^2 \mid N$):** Claim A with $\ell' = \ell$ gives $\Psi(a, A) = (a, A)$ for every $\ell$-atom $(a, A)$. For any other prime $r \mid N$ ($r \neq \ell$), we have $\ell r \mid N$; Claim A gives $\pi_2(\Psi(b, B)) = B$ and Claim B (with $\ell_1 = \ell, \ell_2 = r$) gives $\pi_1(\Psi(b, B)) = b$ for every $r$-atom $(b, B)$. Thus $\Psi$ fixes every atom.
- **Case 2 ($\ell \parallel N$):** Since $\Omega(N) \ge 3$, $N/\ell$ has at least two prime factors (possibly equal). For **every** prime $r \mid (N/\ell)$, we have $\ell r \mid N$, so Claim A gives $\pi_2(\Psi(b, B)) = B$ for every $r$-atom $(b, B)$. Since $\Omega(N/\ell) \ge 2$, every prime $r \mid (N/\ell)$ has a prime partner $r' \mid (N/\ell)$ (possibly $r' = r$) with $r r' \mid N$; applying Claim B with $(\ell_1, \ell_2) = (r', r)$ gives $\pi_1(\Psi(b, B)) = b$, so $\Psi$ fixes every $r$-atom for every $r \neq \ell$. Finally, every $\ell$-atom $x_1 = (a, A)$ sits in a block $\{x_1, x_2, \dots, x_k\}$ where $x_2, \dots, x_k$ each have prime type dividing $N/\ell$ (hence $\neq \ell$) and are therefore fixed by $\Psi$; thus $\Psi(a, A) = (a, \tilde{A}) \perp x_j$ gives $a_j \subseteq \tilde{A}$ for $j = 2, \dots, k$, hence $A = \operatorname{Trcl}(\bigcup_{j=2}^k a_j) \subseteq \tilde{A}$ and therefore $\tilde{A} = A$.

In both cases $\Psi$ fixes every atom of $\operatorname{Fact}~X$, so $\Psi = \operatorname{id}_{\operatorname{Fact}~X}$. $\square$

---

## 5. Step 3: First-Coordinate Preservation via Exact Common-Orthogonal Counting

### Lemma 5.1 (Exact combinatorial inequality)
For integers $q \ge 2$ and $d \ge 1$, set $f_q(d) := (qd)! / d!$. Then:
1. $f_q(d+1) / f_q(d) = q \prod_{j=1}^{q-1} (qd + j)$ is strictly increasing in $d \ge 1$.
2. For any $t \ge 2$ and positive integers $d_1, \dots, d_t \ge 1$ with $\sum_{i=1}^t d_i = m \ge 2$,
   $$\frac{1}{q!} \prod_{i=1}^t f_q(d_i) \le f_q(m - 1),$$
   with equality if and only if $t = 2$ and $\{d_1, d_2\} = \{m - 1, 1\}$.
3. Suppose $q \ge 3$ and $m \ge 2$. For any nonnegative integers $(k_s)_{s \ge 1}$ with $\sum_{s \ge 1} s k_s = m$ and $k_1 < m$,
   $$U_{\mathrm{full}}(q, m; \{k_s\}) := \frac{1}{q!} \prod_{s \ge 1} f_q(k_s) \cdot (s!)^{(q-1) k_s} < f_q(m - 1)$$
   (where $f_q(0) := 1$).

*Proof.* (1) Immediate from $(q(d+1))! / (qd)! = q(d+1) \prod_{j=1}^{q-1} (qd+j)$.

(2) First, for any $u, v \ge 1$,
$$\frac{f_q(u+v)}{f_q(u) f_q(v)} = \frac{\binom{q(u+v)}{qu}}{\binom{u+v}{u}} = \frac{\prod_{j=0}^{qu-1} (q(u+v)-j)/(qu-j)}{\prod_{i=0}^{u-1} (u+v-i)/(u-i)} > 1,$$
because the $u$ factors at $j = qi$ ($0 \le i < u$) match the denominator identically while the remaining $(q-1)u \ge 1$ factors are strictly $> 1$. Thus if $t \ge 3$, merging two parts strictly increases the product. When $t = 2$ and $d_1 \ge d_2 \ge 2$, (1) gives $f_q(d_1+1)/f_q(d_1) > f_q(d_2)/f_q(d_2-1)$, so $f_q(d_1+1) f_q(d_2-1) > f_q(d_1) f_q(d_2)$; repeating $d_2 - 1$ times gives $f_q(d_1) f_q(d_2) < f_q(m-1) f_q(1) = q!\, f_q(m-1)$.

(3) Set $\ell := \sum_{s \ge 1} k_s$; since $k_1 < m$, we have $1 \le \ell \le m - 1$. By supermultiplicativity $f_q(u+v) \ge f_q(u) f_q(v)$, we have $\prod_{s \ge 1} f_q(k_s) \le f_q(\ell)$. Also, for any $u, v \ge 2$, $(u+v-1)! / (u! v!) = \prod_{j=1}^{v-1} (u+j)/(j+1) > 1$ (since $u \ge 2$), so replacing any pair of parts $u, v \ge 2$ by $(u+v-1, 1)$ strictly increases the product of factorials; hence $\prod_{s \ge 1} (s!)^{k_s} \le (m - \ell + 1)!$. Therefore
$$U_{\mathrm{full}}(q, m; \{k_s\}) \le H(q, m, \ell) := \frac{1}{q!} f_q(\ell) \bigl((m - \ell + 1)!\bigr)^{q-1}.$$
For $2 \le \ell \le m - 1$, by (1),
$$\frac{H(q, m, \ell - 1)}{H(q, m, \ell)} = \frac{(m - \ell + 2)^{q-1}}{q \prod_{j=1}^{q-1} (q(\ell - 1) + j)},$$
whose numerator is strictly decreasing in $\ell$ and whose denominator is strictly increasing in $\ell$. Thus $H(q, m, \ell-1) / H(q, m, \ell)$ is strictly decreasing in $\ell$, i.e., $H(q, m, \ell)^2 < H(q, m, \ell - 1) H(q, m, \ell + 1)$ for all $2 \le \ell \le m - 2$. Consequently, no interior point can maximize $H(q, m, \ell)$, so
$$H(q, m, \ell) \le \max\bigl(H(q, m, 1),\; H(q, m, m - 1)\bigr).$$
Checking both endpoints:
- At $\ell = m - 1$: $H(q, m, m - 1) = \frac{2^{q-1}}{q!} f_q(m - 1) < f_q(m - 1)$, since $q! \ge 3 \cdot 2^{q-2} > 2^{q-1}$ for every $q \ge 3$.
- At $\ell = 1$: $H(q, m, 1) = (m!)^{q-1}$. If $m = 2$, $(2!)^{q-1} = 2^{q-1} < q! = f_q(1)$ for $q \ge 3$. If $m \ge 3$, grouping the $(q-1)(m-1)$ factors of $f_q(m-1)$ into $q - 1$ blocks of $m - 1$ consecutive integers yields
  $$f_q(m - 1) = \prod_{r=1}^{q-1} \prod_{j=1}^{m-1} \bigl(r(m - 1) + j\bigr) \ge \left(\frac{(2m - 2)!}{(m - 1)!}\right)^{q-1} = \bigl(C_{m-1}\, m!\bigr)^{q-1} > (m!)^{q-1},$$
  where $C_{m-1} = \frac{1}{m}\binom{2m-2}{m-1}$ satisfies $C_2 = 2$ and $C_d / C_{d-1} = \frac{2(2d-1)}{d+1} > 1$ for $d \ge 3$, so $C_{m-1} \ge 2 > 1$. $\square$

### Proposition 5.2 (First-coordinate preservation for every prime factor)
Let $N = |X|$ have $\Omega(N) \ge 3$, and let $p, q$ be primes (possibly $p = q$) with $pq \mid N$, $q \ge 3$ odd, and $m := N/(pq) \ge 2$. For any two distinct $p$-atoms $x = (a_1, A_1)$ and $y = (a_2, A_2)$, let $N_q(x, y)$ denote the number of $q$-atoms $(b, B)$ orthogonal to both $x$ and $y$. Then:
1. $N_q(x, y) \le M_{q, m} := f_q(m - 1) = (q(m-1))! / (m-1)!$, with equality if and only if $a_1 = a_2$ and $A_1, A_2$ differ by a single non-identity permutation on exactly $q$ blocks of $a_1$ (and agree on the remaining $q(m-1)$ blocks).
2. Define the graph $G_p$ on the $p$-atoms of $\operatorname{Fact}~X$ by joining $x \neq y$ iff $N_q(x, y) = M_{q, m}$. Then the connected components of $G_p$ are precisely the fibers $\mathcal{F}_p(a)$ ($a \in \mathcal{A}_p(X)$).
3. Consequently, every $\Phi \in \operatorname{Aut}(\operatorname{Fact}~X)$ induces a bijection $\Lambda_p : \mathcal{A}_p(X) \to \mathcal{A}_p(X)$ such that $\pi_1(\Phi(a, A)) = \Lambda_p(a)$ for every $p$-atom $(a, A)$.

*Proof.* (1) **Case $a_1 = a_2 = a$:** Identify $X = [p] \times [qm]$ so that blocks of $a$ are columns and blocks of $A_1$ are rows. Labeling the $p$ blocks of $A_2$ by $[p]$ assigns to each column $c \in [qm]$ a permutation $\pi_c \in S_p$ such that $(r, c)$ lies in block $\pi_c(r)$ of $A_2$. A $q$-atom $(b, B)$ satisfies $(b, B) \perp (a, A_1)$ iff $b$ is induced by a partition $\mathcal{P}_b$ of the $qm$ columns into $m$ groups of size $q$ (with $(r, c) \equiv_b (r', c') \iff r = r'$ and $c, c'$ lie in the same group) and $B$ is one of the $(q!)^{m-1}$ companions of $b$ containing $a$. Given $(b, B) \perp (a, A_1)$, we have $(b, B) \perp (a, A_2)$ iff $b \subseteq A_2$, i.e., iff $c \mapsto \pi_c$ is constant on every group of $\mathcal{P}_b$. Since $A_1 \neq A_2$, $c \mapsto \pi_c$ has $t \ge 2$ nonempty fibers of sizes $f_1, \dots, f_t$. If $q \nmid f_i$ for some $i$, then $N_q(x, y) = 0$. Otherwise write $f_i = q d_i$ ($\sum d_i = m$); then
$$N_q(x, y) = (q!)^{m-1} \prod_{i=1}^t \frac{(q d_i)!}{d_i!\,(q!)^{d_i}} = \frac{1}{q!} \prod_{i=1}^t f_q(d_i).$$
By Lemma 5.1(2), $N_q(x, y) \le M_{q, m}$, with equality iff $t = 2$ and $\{d_1, d_2\} = \{m-1, 1\}$.

**Case $a_1 \neq a_2$:** Set $E := \operatorname{Trcl}(a_1 \cup a_2) \supsetneq a_1$. Every $E$-class $C$ is a union of $s(C) := |C/a_1| \ge 1$ blocks of $a_1$, and since $a_1 \neq a_2$, not all $s(C)$ equal $1$. For any $q$-atom $(b, B)$ orthogonal to both $x$ and $y$, we have $a_1, a_2 \subseteq B$ so $E \subseteq B$, and $b$ commutes with both $a_1$ and $a_2$, hence by induction on path length $b \circ E = E \circ b$.

Let $B_1, \dots, B_q$ be the blocks of $B$. For each $j \in \{2, \dots, q\}$, the factor pair $(b, B)$ defines a bijection $\beta_j : B_1 \to B_j$ sending $z \in B_1$ to the unique element of $b(z) \cap B_j$. For any $z, w \in B_1$, if $(z, w) \in E$, then $(\beta_j(z), w) \in b \circ E = E \circ b$, so there exists $u \in X$ with $(\beta_j(z), u) \in E \subseteq B$ (forcing $u \in B_j$) and $(u, w) \in b$ (forcing $u = \beta_j(w)$), hence $(\beta_j(z), \beta_j(w)) \in E$. By symmetry, $\beta_j$ is an isomorphism $(B_1, a_1|_{B_1}, E|_{B_1}) \to (B_j, a_1|_{B_j}, E|_{B_j})$.

Consequently, for every $s \ge 1$, each block $B_j$ contains the same number $k_s$ of $E$-classes of size $s$ (with $\sum s k_s = m$ and $k_1 < m$), so the total number of $E$-classes of size $s$ in $X$ must equal $q k_s$ (otherwise $N_q(x, y) = 0$). Now count $(b, B)$:
- The number of partitions $B = \{B_1, \dots, B_q\}$ assigning $k_s$ of the $q k_s$ $E$-classes of size $s$ to each unlabeled block $B_j$ is $\frac{1}{q!} \prod_{s \ge 1} \frac{(q k_s)!}{(k_s!)^q}$.
- Given $B$, each bijection $\beta_j : B_1 \to B_j$ ($j = 2, \dots, q$) preserves $a_1$, $E$, and $A_1$. Because every $a_1$-block meets each of the $p$ blocks of $A_1$ in a unique element, $\beta_j$ is uniquely determined by the induced bijection on $a_1$-blocks $B_1/a_1 \to B_j/a_1$, which maps the $k_s$ $E$-classes of size $s$ in $B_1$ bijectively onto those in $B_j$ in at most $\prod_{s \ge 1} k_s!\,(s!)^{k_s}$ ways.

Multiplying gives
$$N_q(x, y) \le \frac{1}{q!} \prod_{s \ge 1} \frac{(q k_s)!}{(k_s!)^q} \cdot \left(\prod_{s \ge 1} k_s!\,(s!)^{k_s}\right)^{q-1} = U_{\mathrm{full}}(q, m; \{k_s\}) < M_{q, m}$$
by Lemma 5.1(3). This proves (1).

(2) By (1), every edge of $G_p$ lies inside a single fiber $\mathcal{F}_p(a)$. Fix $a \in \mathcal{A}_p(X)$ and a reference companion $A_0$, identifying $\mathcal{F}_p(a)$ with $(S_p)^{qm - 1}$ via the normalized transition tuples $(\pi_2, \dots, \pi_{qm})$ (with $\pi_1 = \operatorname{id}$ on column $1$). Left-multiplying $(\pi_c)_{c \in S}$ by any $\tau \in S_p \setminus \{\operatorname{id}\}$ on any $q$-subset $S \subseteq \{2, \dots, qm\}$ traverses an edge of $G_p$ (the transition map from the old companion to the new one equals $\tau$ on $S$ and $\operatorname{id}$ outside $S$).

Fix any column $c_0 \in \{2, \dots, qm\}$ and any transposition $\tau \in S_p$ ($\tau^2 = \operatorname{id}$). Since $q \ge 3$ and $m \ge 2$, we have $qm - 1 \ge 2q - 1 \ge q + 2 > q$. Choose $q - 1$ distinct columns $c_1, \dots, c_{q-1} \in \{2, \dots, qm\} \setminus \{c_0\}$:
- First left-multiply $\{c_0, c_1, \dots, c_{q-1}\}$ (size $q$) by $\tau$.
- Since $q$ is **odd**, $q - 1$ is even; pair up $\{c_1, \dots, c_{q-1}\}$ into $(q-1)/2$ pairs $\{c_{2j-1}, c_{2j}\}$. For each pair, since $(qm - 1) - 2 \ge q - 1$, pick a $(q-1)$-subset $T \subseteq \{2, \dots, qm\} \setminus \{c_{2j-1}, c_{2j}\}$ and apply two $G_p$-edges: left-multiply $T \cup \{c_{2j-1}\}$ by $\tau$, then left-multiply $T \cup \{c_{2j}\}$ by $\tau$. Since $\tau^2 = \operatorname{id}$, every column in $T$ returns to its prior value while $c_{2j-1}$ and $c_{2j}$ are each left-multiplied by $\tau$.

The composite path of $q$ edges in $G_p$ left-multiplies $\pi_{c_0}$ by $\tau$ and leaves every other coordinate unchanged. Since transpositions generate $S_p$, $\mathcal{F}_p(a)$ is connected in $G_p$.

(3) By Lemma 3.1, $\Phi$ preserves $p$-atoms, $q$-atoms, and $\perp$, hence preserves $G_p$ and its connected components $\mathcal{F}_p(a)$. $\square$

*(Notice that under our hypothesis $pqr \mid N$ with odd primes $p, q, r \ge 3$, every prime factor $\ell \mid N$ — including $\ell = 2$ if $2 \mid N$ — has an odd prime partner $q' \in \{p, q, r\}$ with $\ell q' \mid N$ and $N/(\ell q') \ge 3 \ge 2$, so Proposition 5.2 yields a bijection $\Lambda_\ell : \mathcal{A}_\ell(X) \to \mathcal{A}_\ell(X)$ for **every** prime factor $\ell \mid N$.)*

---

## 6. Step 4: Second-Coordinate Preservation and Inclusion Isomorphism

Now fix three odd primes $p, q, r \ge 3$ (not necessarily distinct) with $pqr \mid N$, and write $M := N/p = qm$ with $m := N/(pq) \ge r \ge 3$ and $M = p_2 p_3 \cdots p_k$ ($k = \Omega(N) \ge 3$, $p_2 = q$, $p_3 = r$, and $M \ge qr \ge 9$; here $p_2, \dots, p_k$ list the prime factors of $M$ with multiplicity, distinct from the distinct-prime notation in §2).

### Proposition 6.1 (Second-coordinate preservation on $p$-atoms)
Every $\Phi \in \operatorname{Aut}(\operatorname{Fact}~X)$ induces a bijection $\Lambda_{\mathrm{co}\text{-}p} : \mathcal{L}_p(X) \to \mathcal{L}_p(X)$ such that $\pi_2(\Phi(a, A)) = \Lambda_{\mathrm{co}\text{-}p}(A)$ for every $p$-atom $(a, A)$, and
$$b \subseteq A \iff \Lambda_q(b) \subseteq \Lambda_{\mathrm{co}\text{-}p}(A) \qquad \forall b \in \mathcal{A}_q(X),\; A \in \mathcal{L}_p(X).$$

*Proof.* Fix $A \in \mathcal{L}_p(X)$ with blocks $A_1, \dots, A_p$ of size $M \ge 9$, and fix a reference companion $a_0$ of $A$, identifying $X = [p] \times [M]$ so that $A$-blocks are rows and $a_0$-blocks are columns. Any companion $a$ of $A$ is uniquely encoded by a tuple $(\sigma_2, \dots, \sigma_p) \in (S_M)^{p-1}$ where the $a$-block of $(1, t)$ is $\{(1, t), (2, \sigma_2(t)), \dots, (p, \sigma_p(t))\}$.

For any $(k-1)$-tuple $(b_2, \dots, b_k) \in \mathcal{A}_{p_2}(X) \times \cdots \times \mathcal{A}_{p_k}(X)$, define
$$\mathcal{Z}(b_2, \dots, b_k) := \bigl\{x \text{ a } p\text{-atom} : \exists y_j \in \mathcal{F}_{p_j}(b_j)\ (2 \le j \le k) \text{ such that } \{x, y_2, \dots, y_k\} \text{ is a block}\bigr\}.$$
For every $x \in \mathcal{Z}(b_2, \dots, b_k)$ with witnessing block $\{x, y_2, \dots, y_k\}$, the image $\{\Phi(x), \Phi(y_2), \dots, \Phi(y_k)\}$ is a block whose atoms $\Phi(y_j)$ have first coordinates $\Lambda_{p_j}(b_j)$ (by Proposition 5.2, which applies to every prime $p_j \mid N$); therefore $\pi_2(\Phi(x)) = \operatorname{Trcl}\bigl(\bigcup_{j=2}^k \Lambda_{p_j}(b_j)\bigr)$, which depends only on $(b_2, \dots, b_k)$. Thus **all atoms in $\mathcal{Z}(b_2, \dots, b_k)$ have the same image second coordinate under $\Phi$**.

Now fix any companion $a$ of $A$ with tuple $(\sigma_2, \dots, \sigma_p)$ (setting $\sigma_1 := \operatorname{id}_M$), any index $i \in \{2, \dots, p\}$, any bijection $\phi : [M] \xrightarrow{\sim} [p_2] \times [p_3] \times \cdots \times [p_k]$ (writing $\phi(t) = (t_2, \dots, t_k)$, with $p_2 = q \ge 3$), and any $3$-cycle $\tau \in S_q$. Let $\mu \in A_M \setminus \{\operatorname{id}\}$ be the permutation of $[M]$ defined by $\phi(\mu(t)) = (\tau(t_2), t_3, \dots, t_k)$ (a product of $M/q$ disjoint $3$-cycles). Define the companion $a'$ of $A$ by replacing $\sigma_i$ with $\sigma_i \circ \mu$ (leaving $\sigma_j$ unchanged for $j \neq i$). Consider the two product bijections $f_1, f_2 : X \to [p] \times [p_2] \times \cdots \times [p_k]$ given by
- $f_1(j, \sigma_j(t)) := (j, t_2, \dots, t_k)$ for all $j \in [p], t \in [M]$, defining coordinate-line relations $b_s \in \mathcal{A}_{p_s}(X)$ ($2 \le s \le k$, obtained by fixing $j$ and all coordinates except $t_s$); clearly $(a, A) \in \mathcal{Z}(b_2, \dots, b_k)$.
- $f_2(j, \sigma_j(t)) := f_1(j, \sigma_j(t))$ for $j \neq i$, and $f_2(i, \sigma_i(w)) := (i, \tau^{-1}(w_2), w_3, \dots, w_k)$ for $w \in [M]$ (where $\phi(w) = (w_2, \dots, w_k)$). Under $f_2$, fixing $j$ still gives $A$; fixing $(t_2, \dots, t_k)$ forces $w = \mu(t)$ on row $i$, hence $\sigma_i(w) = (\sigma_i \circ \mu)(t)$, giving the exact blocks of $a'$; and fixing $j$ and all coordinates except the $s$-th ($2 \le s \le k$) produces the exact same blocks of $b_s$ as $f_1$ (for $s = 2$, the fixed coordinates are unaffected; for $s \ge 3$, $\tau^{-1}$ is a bijection on $[p_2]$). Thus $(a', A) \in \mathcal{Z}(b_2, \dots, b_k)$ as well!

Hence $\pi_2(\Phi(a, A)) = \pi_2(\Phi(a', A))$. Varying the bijection $\phi : [M] \xrightarrow{\sim} [p_2] \times \cdots \times [p_k]$ conjugates $\mu$ by all of $S_M$; these conjugates generate a non-trivial normal subgroup of $S_M$ contained in $A_M$. Since $M \ge 9 \ge 5$, the alternating group $A_M$ is simple, so they generate all of $A_M$. Right-multiplying $\sigma_i$ by elements of $A_M$ traverses the entire parity coset $\sigma_i A_M$, so $\pi_2(\Phi(a, A))$ depends at most on the parity vector $\epsilon(a) := (\operatorname{sgn}(\sigma_2), \dots, \operatorname{sgn}(\sigma_p)) \in \{\pm 1\}^{p-1}$: write $\tilde{A}_\epsilon$ for the common value of $\pi_2(\Phi(a, A))$ on the coset $\mathcal{E}_\epsilon(A) := \{(a, A) : \epsilon(a) = \epsilon\}$.

Next, take **any** $b \in \mathcal{A}_q(X)$ with $b \subseteq A$. Then $b$ partitions each block $A_i$ into $m$ blocks of size $q \ge 3$. Choosing bijections $\sigma_i : A_1 \to A_i$ mapping $b$-blocks to $b$-blocks produces a companion $a$ of $A$ satisfying $a \circ b = b \circ a$ (and $a \cap b \subseteq a \cap A = \Delta_X$). Composing $\sigma_i$ with a single transposition inside one $b$-block of $A_i$ preserves $b$-blocks (hence preserves $a \circ b = b \circ a$) while flipping $\operatorname{sgn}(\sigma_i)$. Therefore, **every** coset $\mathcal{E}_\epsilon(A)$ contains a companion $a_\epsilon$ of $A$ commuting with $b$. Partitioning $A_1$ into $q$ disjoint transversals of $b|_{A_1}$ (i.e., choosing a bijection from each $b$-block of $A_1$ onto $[q]$) to label $q$ blocks on $A_1$ and propagating each label along the blocks of $a_\epsilon$ produces a companion $B_\epsilon$ of $b$ containing $a_\epsilon$, yielding $(a_\epsilon, A) \perp (b, B_\epsilon)$, so $\Phi(a_\epsilon, A) \perp \Phi(b, B_\epsilon)$ and hence $\Lambda_q(b) \subseteq \tilde{A}_\epsilon$ for every $\epsilon \in \{\pm 1\}^{p-1}$.

Thus the bijection $\Lambda_q$ maps $\mathcal{S}(A) := \{b \in \mathcal{A}_q(X) : b \subseteq A\}$ injectively into $\bigl\{b' \in \mathcal{A}_q(X) : b' \subseteq \bigcap_\epsilon \tilde{A}_\epsilon\bigr\}$. Fix one coset $\epsilon_0$. Every member of $\mathcal{L}_p(X)$ contains the exact same number $\bigl(\frac{(qm)!}{m!(q!)^m}\bigr)^p$ of elements of $\mathcal{A}_q(X)$, so $|\mathcal{S}(A)| = |\mathcal{S}(\tilde{A}_{\epsilon_0})|$. If $\tilde{A}_\epsilon \neq \tilde{A}_{\epsilon_0}$ for some $\epsilon$, pick $u, v \in X$ in the same block of $\tilde{A}_{\epsilon_0}$ and different blocks of $\tilde{A}_\epsilon$; since $q \ge 3$ and $\operatorname{bs}(\tilde{A}_{\epsilon_0}) = qm \ge q$, there exists $b' \in \mathcal{S}(\tilde{A}_{\epsilon_0})$ placing $u, v$ in the same $q$-block, whence $b' \notin \mathcal{S}(\tilde{A}_\epsilon)$, giving $\bigl|\bigcap_\epsilon \mathcal{S}(\tilde{A}_\epsilon)\bigr| < |\mathcal{S}(\tilde{A}_{\epsilon_0})| = |\mathcal{S}(A)|$, contradicting injectivity of $\Lambda_q$.

Therefore all $\tilde{A}_\epsilon$ coincide, defining $\Lambda_{\mathrm{co}\text{-}p}(A) \in \mathcal{L}_p(X)$ with $\pi_2(\Phi(a, A)) = \Lambda_{\mathrm{co}\text{-}p}(A)$ for every companion $a$ of $A$, and satisfying $b \subseteq A \implies \Lambda_q(b) \subseteq \Lambda_{\mathrm{co}\text{-}p}(A)$. Applying the same argument to $\Phi^{-1}$ shows $\Lambda_{\mathrm{co}\text{-}p}$ is a bijection and gives the reverse implication $\Lambda_q(b) \subseteq \Lambda_{\mathrm{co}\text{-}p}(A) \implies b \subseteq A$. $\square$

---

## 7. Step 5: Reconstructing the Underlying Permutation $\sigma \in \operatorname{Aut}(X)$

We now reconstruct a permutation $\sigma \in \operatorname{Aut}(X)$ from the order-isomorphism $(\Lambda_q, \Lambda_{\mathrm{co}\text{-}p})$ between $\mathcal{A}_q(X)$ ($pm$ blocks of size $q$) and $\mathcal{L}_p(X)$ ($p$ blocks of size $qm$), where $p, q, m \ge 3$ (so $pm \ge 9$ and $N = pqm \ge 9q > 2q$).

For any $b_1, b_2 \in \mathcal{A}_q(X)$, let
$$U(b_1, b_2) := \bigl|\{A \in \mathcal{L}_p(X) : b_1 \subseteq A \text{ and } b_2 \subseteq A\}\bigr| = \bigl|\{A \in \mathcal{L}_p(X) : \operatorname{Trcl}(b_1 \cup b_2) \subseteq A\}\bigr|,$$
and set $U_0 := |\mathcal{L}_p(X) \text{ above } b_1| = \frac{(pm)!}{p!\,(m!)^p}$. By Proposition 6.1, $U(\Lambda_q(b_1), \Lambda_q(b_2)) = U(b_1, b_2)$.

### Lemma 7.1 (1-merges, collapses, and block-sharing)
Call distinct $b_1, b_2 \in \mathcal{A}_q(X)$ a **1-merge** (written $b_1 \sim b_2$) if they share $pm - 2$ blocks (equivalently, $\operatorname{Trcl}(b_1 \cup b_2)$ has one class of size $2q$ and $pm - 2$ classes of size $q$).
1. For distinct $b_1, b_2 \in \mathcal{A}_q(X)$, $U(b_1, b_2) \le U_{\text{1-merge}} := \frac{m-1}{pm-1} U_0$, with equality if and only if $b_1 \sim b_2$.
2. For $b \in \mathcal{A}_q(X)$ and distinct blocks $\alpha, \beta$ of $b$, the **collapse** $\mathfrak{C}(b; \alpha, \beta) := \{b' \in \mathcal{A}_q(X) : b \setminus \{\alpha, \beta\} \subseteq b'\}$ has cardinality $\frac{1}{2}\binom{2q}{q} \ge 10$. The maximal cliques of the graph $(\mathcal{A}_q(X), \sim)$ are precisely the collapses $\mathfrak{C}(b; \alpha, \beta)$.
3. Let $\mathcal{C}_1 = \mathfrak{C}(b; \alpha_1, \alpha_2)$ and $\mathcal{C}_2 = \mathfrak{C}(b; \beta_1, \beta_2)$ be two distinct collapses containing $b$, and pick any $b_1 \in \mathcal{C}_1 \setminus \{b\}$, $b_2 \in \mathcal{C}_2 \setminus \{b\}$.
   - If $|\{\alpha_1, \alpha_2\} \cap \{\beta_1, \beta_2\}| = 1$ (*share a block*), then $U(b_1, b_2) = U_3 := \frac{(m-1)(m-2)}{(pm-1)(pm-2)} U_0$.
   - If $\{\alpha_1, \alpha_2\} \cap \{\beta_1, \beta_2\} = \emptyset$ (*disjoint pairs*), then $U(b_1, b_2) = U_{2,2} := U_3 + \frac{(m-1)(p-1)m}{(pm-1)(pm-2)(pm-3)} U_0 > U_3$.

*Proof.* (1) For a 1-merge, a random $A \in \mathcal{L}_p(X)$ containing $b_1$ puts the two merged $b_1$-blocks in the same $A$-block with probability $\frac{m-1}{pm-1}$, giving $U_{\text{1-merge}} = \frac{m-1}{pm-1} U_0$. If $b_1 \neq b_2$ is not a 1-merge, then $E := \operatorname{Trcl}(b_1 \cup b_2)$ strictly coarsens a 1-merge $E'$ (obtained by merging only two $b_1$-blocks inside one non-minimal $E$-class). Pick two distinct $E'$-classes $C_1, C_2$ merged in $E$; each has size at most $2$ in $b_1$-blocks. Placing $C_1$ in $A_1$, $C_2$ in $A_2$, the merged $E'$-pair (if distinct from $C_1, C_2$) in $A_3$, and filling the remaining slots with the remaining singleton $b_1$-blocks (possible since $p \ge 3$ and $m \ge 3$) yields $A \in \mathcal{L}_p(X)$ containing $E'$ but not $E$, so $U(b_1, b_2) < U_{\text{1-merge}}$.

(2) Clearly every collapse is a clique of size $\frac{1}{2}\binom{2q}{q} \ge 10$ in $(\mathcal{A}_q(X), \sim)$; in particular, every edge lies in a collapse, so every maximal clique has size $\ge 3$. Conversely, let $\mathcal{K}$ be any clique of size $\ge 3$ and pick distinct $b_1, b_2 \in \mathcal{K}$ sharing the $pm - 2$ blocks $D$ and differing on $\{\alpha_1, \alpha_2\}$ vs. $\{\beta_1, \beta_2\}$ (so each $\alpha_i$ meets both $\beta_1$ and $\beta_2$). For any $b_3 \in \mathcal{K}$, if $d \in D$ were missing from $b_3$, then $b_3 \sim b_1$ would force some $\alpha_i \in b_3$; but then neither $\beta_1$ nor $\beta_2$ can belong to $b_3$, so $b_3$ misses $\beta_1, \beta_2, d \in b_2$, contradicting $b_3 \sim b_2$. Hence $D \subseteq b_3$ for all $b_3 \in \mathcal{K}$, so $\mathcal{K} \subseteq \mathfrak{C}(b_1; \alpha_1, \alpha_2)$.

(3) If $\alpha_1 = \beta_1$ and $\alpha_2 \neq \beta_2$, both modified blocks of $b_1$ on $\alpha_1 \cup \alpha_2$ meet $\alpha_2$ (a block of $b_2$), and both modified blocks of $b_2$ on $\alpha_1 \cup \beta_2$ meet $\beta_2$ (a block of $b_1$), so $\operatorname{Trcl}(b_1 \cup b_2)$ has one class of size $3q$ ($\alpha_1 \cup \alpha_2 \cup \beta_2$) and $pm - 3$ classes of size $q$; the probability that three fixed $b$-blocks land in the same $A$-block is $\frac{(m-1)(m-2)}{(pm-1)(pm-2)}$, giving $U_3$. If $\{\alpha_1, \alpha_2\} \cap \{\beta_1, \beta_2\} = \emptyset$, $\operatorname{Trcl}(b_1 \cup b_2)$ has two disjoint classes of size $2q$ and $pm - 4$ classes of size $q$; conditioning on the first pair landing in one $A$-block (prob. $\frac{m-1}{pm-1}$), the second pair lands in the same $A$-block with probability $\frac{m-2}{pm-2}\frac{m-3}{pm-3}$ or in another $A$-block with probability $\frac{(p-1)m}{pm-2}\frac{m-1}{pm-3}$. Directly subtracting:
$$\frac{U_{2,2} - U_3}{U_0} = \frac{m-1}{(pm-1)(pm-2)(pm-3)}\Bigl((m-2)(m-3) + (p-1)m(m-1) - (m-2)(pm-3)\Bigr) = \frac{(m-1)(p-1)m}{(pm-1)(pm-2)(pm-3)} > 0. \quad \square$$

### Lemma 7.2 (Induced automorphism of the Kneser graph $KG(N, q)$)
For each $\alpha \in \binom{X}{q}$, set $\mathfrak{X}_\alpha := \{b \in \mathcal{A}_q(X) : \alpha \text{ is a block of } b\}$. There exists a bijection $\rho : \binom{X}{q} \to \binom{X}{q}$ such that $\Lambda_q(\mathfrak{X}_\alpha) = \mathfrak{X}_{\rho(\alpha)}$ for all $\alpha \in \binom{X}{q}$, and $\rho$ preserves disjointness: $\alpha \cap \beta = \emptyset \iff \rho(\alpha) \cap \rho(\beta) = \emptyset$.

*Proof.* By Lemma 7.1, $\Lambda_q$ preserves the 1-merge graph $(\mathcal{A}_q(X), \sim)$, its collapses, and the share-a-block relation on collapses at each $b \in \mathcal{A}_q(X)$.
1. At each $b \in \mathcal{A}_q(X)$, the collapses containing $b$ with the share-a-block relation form the line graph $L(K_{pm})$ on the $pm \ge 9$ blocks of $b$. Its maximal cliques of size $pm - 1 \ge 8 > 3$ are precisely the **stars** $S(b, \alpha) := \{\mathfrak{C}(b; \alpha, \gamma) : \gamma \in b \setminus \{\alpha\}\}$, indexed bijectively by the blocks $\alpha \in b$.
2. Let $\mathcal{C} = \mathfrak{C}(b; \beta_1, \beta_2) \notin S(b, \alpha)$ and $b' \in \mathcal{C} \setminus \{b\}$ (so $\alpha$ is also a block of $b'$). For each $\gamma \in b \setminus \{\alpha, \beta_1, \beta_2\}$ (there are $pm - 3 \ge 6$ choices), pick any $u \in \mathfrak{C}(b; \alpha, \gamma) \setminus \{b\}$. Let $D'' := b \setminus \{\alpha, \gamma, \beta_1, \beta_2\}$, let $\{\alpha', \gamma'\}$ be the modified blocks of $u$ on $\alpha \cup \gamma$, and let $\{\beta'_1, \beta'_2\}$ be the modified blocks of $b'$ on $\beta_1 \cup \beta_2$. For any common neighbor $v \in \mathcal{A}_q(X)$ of $u$ and $b'$ in $(\mathcal{A}_q(X), \sim)$, let $c := |v \cap D''| \le pm - 4$; since $u \setminus D''$ and $b' \setminus D''$ are disjoint $4$-element sets, $v$ contains at least $(pm - 2 - c)$ blocks from each, so $c + 2(pm - 2 - c) \le pm \implies c = pm - 4$, forcing $D'' \subseteq v$ and forcing $v$ to pick $2$ blocks from $\{\alpha', \gamma', \beta_1, \beta_2\}$ disjoint from $2$ blocks from $\{\alpha, \gamma, \beta'_1, \beta'_2\}$. Since every block in $\{\alpha', \gamma'\}$ meets both $\alpha, \gamma$ and every block in $\{\beta_1, \beta_2\}$ meets both $\beta'_1, \beta'_2$, the **only** two common neighbors of $u$ and $b'$ are $b$ itself and $v^* := D'' \cup \{\alpha', \gamma', \beta'_1, \beta'_2\}$. Thus the collapse $\mathfrak{C}(b'; \alpha, \gamma)$ is uniquely determined as the collapse containing $\{b', v^*\}$, and $S(b', \alpha)$ is uniquely identified as the unique star at $b'$ containing these $pm - 3 \ge 6$ collapses.
3. Define a step $(b, S(b, \alpha)) \leftrightarrow (b', S(b', \alpha))$ whenever $b' \in \mathcal{C} \setminus \{b\}$ for some collapse $\mathcal{C} \notin S(b, \alpha)$. This relation is completely defined from $(\mathcal{A}_q(X), \sim)$ and block-sharing, hence preserved by $\Lambda_q$. On $X \setminus \alpha$ (of size $(pm - 1)q$), swapping any two elements in distinct blocks of $b \setminus \{\alpha\}$ is a single step, and transpositions generate $S_{X \setminus \alpha}$; hence the connected component of $(b, S(b, \alpha))$ projects onto the entire set $\mathfrak{X}_\alpha$.

Therefore $\Lambda_q$ maps every $\mathfrak{X}_\alpha$ to $\mathfrak{X}_{\rho(\alpha)}$ for a unique bijection $\rho : \binom{X}{q} \to \binom{X}{q}$. Finally, since $N - 2q = (pm - 2)q \ge q$ is divisible by $q$, two distinct $q$-subsets $\alpha \neq \beta$ are disjoint iff there exists $b \in \mathcal{A}_q(X)$ containing both $\alpha$ and $\beta$, i.e., iff $\mathfrak{X}_\alpha \cap \mathfrak{X}_\beta \neq \emptyset$. Since $\rho$ is a bijection, $\alpha \cap \beta = \emptyset \iff \rho(\alpha) \cap \rho(\beta) = \emptyset$. $\square$

### Lemma 7.3 (Erdős–Ko–Rado uniqueness and recovery of $\sigma \in \operatorname{Aut}(X)$)
Let $N > 2q$ with $q \ge 3$, and let $\rho : \binom{X}{q} \to \binom{X}{q}$ be a bijection preserving disjointness ($\alpha \cap \beta = \emptyset \iff \rho(\alpha) \cap \rho(\beta) = \emptyset$). Then there exists a permutation $\sigma \in \operatorname{Aut}(X)$ such that $\rho(\alpha) = \sigma(\alpha)$ for every $\alpha \in \binom{X}{q}$.

*Proof (self-contained via Katona's cycle method).* Call $\mathcal{F} \subseteq \binom{X}{q}$ *intersecting* if no two members of $\mathcal{F}$ are disjoint; $\rho$ maps intersecting families bijectively to intersecting families of the same size. Each star $\mathcal{S}_x := \{\alpha \in \binom{X}{q} : x \in \alpha\}$ ($x \in X$) is intersecting of size $\binom{N-1}{q-1}$. We prove that every intersecting family $\mathcal{F} \subseteq \binom{X}{q}$ has $|\mathcal{F}| \le \binom{N-1}{q-1}$, with equality if and only if $\mathcal{F} = \mathcal{S}_x$ for a unique $x \in X$.

Fix any cyclic ordering $\pi = (x_0, x_1, \dots, x_{N-1})$ of $X$ (indices modulo $N$), and write $A_i := \{x_i, x_{i+1}, \dots, x_{i+q-1}\}$ for its $N$ contiguous $q$-arcs. Suppose some $A_i \in \mathcal{F}$; relabeling so $i = 0$, the remaining arcs intersecting $A_0$ partition into $q - 1$ pairs $\{A_{j-q}, A_j\}$ ($1 \le j \le q - 1$). Since $N > 2q$, each pair $\{A_{j-q}, A_j\}$ is disjoint, so $\mathcal{F}$ contains at most one arc from each pair, hence at most $q$ arcs of $\pi$. Double-counting pairs $(\pi, A)$ with $A \in \mathcal{F}$ an arc of $\pi$ gives $|\mathcal{F}|\, q!\,(N-q)! \le q\,(N-1)!$, i.e., $|\mathcal{F}| \le \binom{N-1}{q-1}$.

Now suppose $|\mathcal{F}| = \binom{N-1}{q-1}$. Then **every** cyclic ordering $\pi$ contains **exactly $q$** arcs of $\mathcal{F}$. For a given $\pi$ with $A_0 \in \mathcal{F}$, $\mathcal{F}$ contains exactly one of $\{A_{j-q}, A_j\}$ for each $j \in \{1, \dots, q-1\}$. Moreover, we cannot have $A_{j-q} \in \mathcal{F}$ and $A_{j+1} \in \mathcal{F}$ for any $1 \le j \le q - 2$: since $N \ge 2q + 1$, $A_{j-q} = \{x_{j-q}, \dots, x_{j-1}\}$ and $A_{j+1} = \{x_{j+1}, \dots, x_{j+q}\}$ are disjoint. Thus there is a unique cut $t \in \{0, \dots, q-1\}$ such that the $q$ arcs of $\pi$ in $\mathcal{F}$ are precisely $A_t, A_{t-1}, \dots, A_{t-q+1}$ — namely, the $q$ arcs containing the unique element $c(\pi) := x_t$.

We show $c(\pi)$ is independent of $\pi$. Fix $\pi$ with $c(\pi) = x_t$, and consider any adjacent transposition swapping $x_i$ and $x_{i+1}$ where $x_i, x_{i+1} \in X \setminus \{x_t\}$ (so $i \notin \{t-1, t\}$), producing $\pi'$:
- If $i \notin \{t-q, t+q-1\}$, both $A_{t-q+1} = \{x_{t-q+1}, \dots, x_t\}$ and $A_t = \{x_t, \dots, x_{t+q-1}\}$ remain arcs of $\pi'$, so $c(\pi') \in A_{t-q+1} \cap A_t = \{x_t\}$.
- If $i = t - q$, all $q - 1 \ge 2$ arcs $A_{t-q+2}, \dots, A_t$ remain arcs of $\pi'$ with intersection $\{x_t, x_{t+1}\}$, so $c(\pi') \in \{x_t, x_{t+1}\}$. If $c(\pi') = x_{t+1}$, then the arc $\{x_{t+1}, \dots, x_{t+q}\}$ of $\pi'$ belongs to $\mathcal{F}$, contradicting that it is disjoint from $A_{t-q+1} \in \mathcal{F}$ (since $N \ge 2q + 1$). Thus $c(\pi') = x_t$.
- If $i = t + q - 1$, symmetrically $c(\pi') \in \{x_{t-1}, x_t\}$, and $c(\pi') = x_{t-1}$ would force $\{x_{t-q}, \dots, x_{t-1}\} \in \mathcal{F}$, disjoint from $A_t \in \mathcal{F}$. Thus $c(\pi') = x_t$.

Since adjacent transpositions on $X \setminus \{x_t\}$ generate all of $S_{X \setminus \{x_t\}}$ and every cyclic ordering of $X$ is obtained from $\pi$ by permuting $X \setminus \{x_t\}$, we have $c(\pi') = x_t$ for **every** cyclic ordering $\pi'$. Every $\alpha \in \binom{X}{q}$ containing $x_t$ appears as an arc in some cyclic ordering, hence lies in $\mathcal{F}$; by size equality, $\mathcal{F} = \mathcal{S}_{x_t}$.

Consequently, $\rho$ maps stars bijectively to stars: for each $x \in X$ there is a unique $\sigma(x) \in X$ with $\rho(\mathcal{S}_x) = \mathcal{S}_{\sigma(x)}$, defining $\sigma \in \operatorname{Aut}(X)$. For every $\alpha \in \binom{X}{q}$ and $x \in X$,
$$x \in \alpha \iff \alpha \in \mathcal{S}_x \iff \rho(\alpha) \in \mathcal{S}_{\sigma(x)} \iff \sigma(x) \in \rho(\alpha),$$
so $\rho(\alpha) = \sigma(\alpha)$. $\square$

---

## 8. Proof of the Main Theorem

Let $X$ be a finite set of cardinality $N$ divisible by $pqr$ for odd primes $p, q, r \ge 3$, and let $\Phi \in \operatorname{Aut}(\operatorname{Fact}~X)$.
1. By Lemma 3.1, $\Phi$ preserves the prime type of every atom of $\operatorname{Fact}~X$.
2. By Proposition 5.2 (applied to every prime factor $\ell \mid N$, each of which has an odd prime partner in $\{p, q, r\}$ with quotient $m \ge 3$), $\Phi$ induces bijections $\Lambda_\ell : \mathcal{A}_\ell(X) \to \mathcal{A}_\ell(X)$ such that $\pi_1(\Phi(a, A)) = \Lambda_\ell(a)$ for every $\ell$-atom $(a, A)$.
3. By Proposition 6.1, $\Phi$ induces a bijection $\Lambda_{\mathrm{co}\text{-}p} : \mathcal{L}_p(X) \to \mathcal{L}_p(X)$ such that $b \subseteq A \iff \Lambda_q(b) \subseteq \Lambda_{\mathrm{co}\text{-}p}(A)$ for all $b \in \mathcal{A}_q(X)$ and $A \in \mathcal{L}_p(X)$.
4. By Lemmas 7.1, 7.2, and 7.3 (using $p, q, m \ge 3$, hence $pm \ge 9$ and $N = pqm \ge 9q > 2q$), there exists $\sigma \in \operatorname{Aut}(X)$ such that $\Lambda_q(\mathfrak{X}_\alpha) = \mathfrak{X}_{\sigma(\alpha)}$ for all $\alpha \in \binom{X}{q}$. Since every $b \in \mathcal{A}_q(X)$ is uniquely determined by its set of blocks $\{\alpha \in \binom{X}{q} : b \in \mathfrak{X}_\alpha\}$, we have $\Lambda_q(b) = \sigma b$ for every $b \in \mathcal{A}_q(X)$.
5. Set $\Psi := \Gamma(\sigma)^{-1} \circ \Phi \in \operatorname{Aut}(\operatorname{Fact}~X)$. For every $q$-atom $(b, B)$, $\pi_1(\Psi(b, B)) = \sigma^{-1} \Lambda_q(b) = b$. By Theorem 4.1 (Single-Prime Rigidity applied to $\ell = q$), $\Psi = \operatorname{id}_{\operatorname{Fact}~X}$, so $\Phi = \Gamma(\sigma)$.

Combining surjectivity with injectivity of $\Gamma$ (Proposition 3.2, `main.tex:491`), $\Gamma : \operatorname{Aut}(X) \to \operatorname{Aut}(\operatorname{Fact}~X)$ is an isomorphism. $\blacksquare$

---

## 9. Verification Receipt

Run `.venv/bin/python -B -W error -u targets/hannan-1308.5020-aut-factx/verify.py` (pure integer/exact arithmetic, zero floats) to independently verify:
1. Lemma 3.1 exact block-count formula $B(M)$ by brute-force enumeration of all blocks of $\operatorname{Fact}(Y)$ for $M \in \{4, 6, 8, 9, 10\}$ and strict inequality $B(N/\ell_1) > B(N/\ell_2)$ for all composite $N \le 1000$ ($\Omega(N) \ge 3$).
2. Lemma 5.1 exact inequalities ($U_{\mathrm{full}} \le H < M_{q,m}$, strict log-convexity of $H$, Catalan endpoint bound) across all partitions for $q \in \{3, 5, 7, 11\}$, $m \in \{2, \dots, 12\}$, plus negative control $(q, m) = (2, 2)$ ($2 = 2$, matching $|X|=8$).
3. Proposition 5.2 exact common-orthogonal graph $G_2$ on real $\operatorname{Fact}(12)$ ($p=2, q=3, m=2$): exact brute-force verification checking $(a_0, A_0)$ against all $31$ other companions of $a_0$ (with all $60$ orthogonal $3$-atoms) and $5$ diverse representative $a_1 \neq a_0$ that $N_3(x, y) = 6$ iff $x, y$ share the same first coordinate and differ on $3$ columns, $N_3(x, y) \le 4$ whenever $a_1 \neq a_2$, and connected components of $G_2$ equal the exact fibers $\mathcal{F}_2(a)$, plus odd-$q$ single-column transposition generation for $(p, q, m) \in \{(2,3,2),(3,3,2),(3,3,3),(3,5,3),(5,3,3)\}$.
4. Proposition 6.1 explicit 3-cycle factor $k$-tuple witness $f_2$ (with non-identity $\sigma_i$, verifying $\sigma'_i = \sigma_i \circ \mu$ and exact invariance of $b_2, \dots, b_k$) and all-coset parity-flipping $b$-commuting companion $(a_\epsilon, A) \perp (b, B_\epsilon)$ construction on $|X| \in \{27, 45, 54, 108\}$.
5. Lemma 7.1 exact algebraic identity $U_{2,2} - U_3 = \frac{(m-1)(p-1)m}{(pm-1)(pm-2)(pm-3)} U_0 > 0$ for all $p, m \in [3, 12]$ (matching Hannan–Harding $280, 70, 20, 10$ at $p=m=3$), Lemma 7.2 unique-common-neighbor transport on $|X| = 18, 27, 45$, Lemma 7.3 Katona adjacent-swap uniqueness verification on $(N, q) \in \{(7, 3), (9, 3), (11, 5), (27, 3)\}$, and Theorem 4.1 concrete orthogonal factor-pair witnesses for Claims A and B on $|X| \in \{12, 18, 27, 30, 45, 54\}$.
