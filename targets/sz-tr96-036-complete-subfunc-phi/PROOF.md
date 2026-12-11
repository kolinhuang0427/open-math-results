# Resolution of the Savický–Žák Open Problem (`ECCC TR96-036`, §4): Explicit $\phi : \{0,1\}^n \to [n]$ Satisfying Conditions 1 and 2 with $s(n) < \sqrt{n}$

**Target:** `targets/sz-tr96-036-complete-subfunc-phi`  
**Primary Source:** Petr Savický and Stanislav Žák, *"A large lower bound for 1-branching programs"*, Electronic Colloquium on Computational Complexity (`ECCC TR96-036`, 28 May 1996), §4 ("Remarks and an open problem"), pp. 5–6; merged journal version *"A read-once lower bound and a $(1,+k)$-hierarchy for branching programs"* (combining `TR96-036` and `TR96-050`), *Theoretical Computer Science* **238**(1–2):347–362 (2000), DOI `10.1016/S0304-3975(98)00219-9`.  
**Verdict:** **AFFIRMATIVE (Theorem 1 and Theorem 2 below).** For every fixed constant $\varepsilon \in (0, 1/2)$, there exists an explicit (deterministic polynomial-time computable) family of functions $\phi_n : \{0,1\}^n \to \{1, 2, \dots, n\}$ satisfying Savický–Žák's Conditions 1 and 2 with $s(n) = O(n^\varepsilon) < \sqrt{n}$ (and, for any fixed integer $D \ge 3$, with explicit polynomial degree $p(n) = 2^D n^D + 1 = O(n^D)$ and $s(n) = n^{1/D + o(1)} < \sqrt{n}$; in particular $p(n) = 8n^3 + 1$ and $s(n) = n^{1/3 + o(1)}$ at $D = 3$).

---

## 1. Exact Problem Statement and Preliminaries

From Savický and Žák (`ECCC TR96-036`, §4, p. 6; visually verified against `tools/.arxiv_cache/eccc/tr96-036.pdf`):

> *"There is also a possibility to replace the weighted sum of input bits by a more general function $\phi : \{0,1\}^n \to \{1, 2, \dots, n\}$. The following two conditions on such a function $\phi$ for some $s < \sqrt{n}$ are sufficient to prove a good lower bound:*
>
> *1. If at most $n - s$ input bits are set to some constants, the restricted function $\phi$ has still all the values from $\{1, 2, \dots, n\}$ in its range.*
> *2. There is a polynomial $p(n)$ such that for every $I \subseteq \{1, 2, \dots, n\}$, $|I| = n - s$, there is at most $p(n) - 1$ different settings of the bits with indices from $I$ giving different subfunctions of $\phi$ on the remaining bits.*
>
> *If a function $\phi$ satisfies these two conditions, then every `1-b.p.` for the Boolean function $f(x) = x_{\phi(x)}$ has size at least $2^{n-s}/p(n)$. The proof uses the lower bound technique of [11] and it is omitted. **It is an open problem if an explicitly defined function $\phi$ satisfying the two conditions for some $s < \sqrt{n}$ may be constructed.**"*

### Formal Restatement

For a positive integer $n$, let $[n] := \{1, 2, \dots, n\}$. For a function $\phi : \{0,1\}^n \to [n]$, a subset $I \subseteq [n]$, and a partial assignment $\alpha \in \{0,1\}^I$, let $J := [n] \setminus I$ and denote by $\phi|_{\alpha} : \{0,1\}^J \to [n]$ the restricted function obtained by fixing $x_i = \alpha_i$ for all $i \in I$ and leaving $x_j$ ($j \in J$) free.

Given integer parameters $1 \le s \le n$ and a polynomial $p(n)$:
- **Condition 1 ($s$-surjectivity):** For every $I \subseteq [n]$ with $|I| \le n - s$ and every $\alpha \in \{0,1\}^I$, $\phi|_{\alpha}(\{0,1\}^{[n]\setminus I}) = [n]$.
- **Condition 2 (polynomial subfunction count):** For every $I \subseteq [n]$ with $|I| = n - s$,
  $$\left|\left\{\phi|_{\alpha} : \alpha \in \{0,1\}^I\right\}\right| \le p(n) - 1.$$
- **Explicitness:** The family $\{\phi_n\}$ is deterministically computable in time polynomial in $n$.

**Remark on small $n$ (why the question is necessarily asymptotic).** Condition 1 with $|I| = n - s$ requires $2^s = |\{0,1\}^s| \ge |[n]| = n$, i.e., $s \ge \lceil \log_2 n \rceil$. For every integer $n \in \{3, 4, \dots, 25\}$, every integer $s < \sqrt{n}$ satisfies $2^s < n$ (specifically: $3 \le n \le 4 \Rightarrow s \le 1, 2^1 = 2 < n$; $5 \le n \le 9 \Rightarrow s \le 2, 2^2 = 4 < n$; $10 \le n \le 16 \Rightarrow s \le 3, 2^3 = 8 < n$; $17 \le n \le 25 \Rightarrow s \le 4, 2^4 = 16 < n$). Thus $s < \sqrt{n}$ is information-theoretically impossible for $3 \le n \le 25$, and (as in `TR96-036` itself) the problem asks for an explicit family holding for all sufficiently large $n \ge n_0$.

### Overview of the Construction

Why did modular weighted sums $\phi(x) = \sum_{i=1}^n w_i x_i \bmod n$ stall at $s \ge \sqrt{n}$? Because a linear function into a group $G$ of order $n$ has only $n$ states ($p(n) = n + 1$), and in $\mathbb{Z}/p\mathbb{Z}$ (prime $p$) Szemerédi's averaging bound shows that any $n$-element sequence contains an $s$-element subset of small residues unless $s \ge \sqrt{n}$.

Condition 2, however, permits **polynomially many** ($p(n) = O(n^D)$) intermediate states rather than $n + 1$. Our construction exploits this degree of freedom via a two-stage composition $\phi_n(x) = \tau(\Psi(L(x)))$:

1. **Stage 1 (Explicit BCH Odd-Power Linear Compression $L : \mathbb{F}_2^n \to \mathbb{F}_2^{Dm}$):**
   Let $m := \lceil \log_2(n + 1) \rceil$ so that $n + 1 \le 2^m \le 2n$, and work over the finite field $\mathbb{F}_{2^m}$ of characteristic $2$. For a constant integer $D \ge 3$ and $r := D m$, assign to each coordinate $i \in [n]$ the binary vector
   $$v_i := \bigl(\alpha_i,\; \alpha_i^3,\; \alpha_i^5,\; \dots,\; \alpha_i^{2D - 1}\bigr) \in \mathbb{F}_{2^m}^D \cong \mathbb{F}_2^r,$$
   where $\alpha_1, \dots, \alpha_n \in \mathbb{F}_{2^m}^*$ are $n$ distinct nonzero field elements, and set $L(x) := \sum_{i=1}^n x_i v_i \in \mathbb{F}_2^r$.
   - **Condition 2 is automatic:** For any $I \subseteq [n]$ and $\alpha \in \{0,1\}^I$, the subfunction $\phi_n|_{\alpha}$ depends on $\alpha$ only through the vector $g_\alpha := \sum_{i \in I} \alpha_i v_i \in \mathbb{F}_2^r$. Thus the number of distinct subfunctions is at most $|\mathbb{F}_2^r| = 2^{Dm} \le (2n)^D = 2^D n^D$.
   - **High-dimensional affine image under arbitrary restrictions:** By the BCH/Vandermonde argument in characteristic $2$, every $2D$ vectors among $v_1, \dots, v_n$ are $\mathbb{F}_2$-linearly independent (Lemma 2(a)). Consequently, for every subset $J \subseteq [n]$ of size $|J| \ge s$, all $\binom{|J|}{D}$ sums of $D$ distinct vectors from $\{v_j : j \in J\}$ are distinct elements of the $\mathbb{F}_2$-linear subspace $W_J := \operatorname{span}_{\mathbb{F}_2}\{v_j : j \in J\} \subseteq \mathbb{F}_2^r$, yielding
     $$\dim_{\mathbb{F}_2}(W_J) \ge \left\lceil \log_2 \binom{s}{D} \right\rceil \ge D \log_2\!\left(\frac{s}{D}\right).$$
     Moreover, under uniform random assignment $Y \sim U(\{0,1\}^J)$, $L(\alpha, Y)$ is **uniformly distributed** on the affine subspace $A_{\alpha, J} := g_\alpha + W_J \subseteq \mathbb{F}_2^r$ (Lemma 2(c)).

2. **Stage 2 (Explicit Zero-Error Affine Disperser $\Psi : \mathbb{F}_2^r \to \{0,1\}^m$):**
   Because $L(\alpha, Y)$ is an **exact $\mathbb{F}_2$-affine source** of length $r = Dm = O(\log n)$ and min-entropy $k_J = \dim_{\mathbb{F}_2}(W_J)$, any explicit zero-error affine disperser $\Psi : \mathbb{F}_2^r \to \{0,1\}^m$ for min-entropy $k \le k_J$ (followed by the trivial surjection $\tau : \{0,1\}^m \to [n]$) satisfies $\Psi(A_{\alpha, J}) = \{0,1\}^m$ and hence Condition 1! Because $r = O(\log n)$, any deterministic $\operatorname{poly}(r)$-time disperser runs in $\operatorname{polylog}(n)$ time.

Instantiating Stage 2 with two landmark explicit constructions over $\mathbb{F}_2$ yields our two main theorems:
- **Theorem 1** (via Bourgain's linear-entropy affine extractor with exponentially small error $2^{-\Omega(r)}$): for every constant $\varepsilon \in (0, 1/2)$, pure $s(n) = O(n^\varepsilon) < \sqrt{n}$ with $p(n) = O(n^{D(\varepsilon)})$.
- **Theorem 2** (via Li's `ECCC TR15-125` Rev. 2, June 2017, Theorem 1.17 — extending `FOCS 2016` via Gabizon–Shaltiel `RANDOM 2012` — zero-error affine disperser for polylogarithmic entropy with almost-full output length $m = k - (\log r)^C$): for **every** explicit integer $D \ge 3$, $p(n) = 2^D n^D + 1 = O(n^D)$ and $s(n) = n^{1/D + o(1)} < \sqrt{n}$ — giving explicit cubic $p(n) = 8n^3 + 1$ at $s(n) = n^{1/3 + o(1)}$, and independently yielding $s(n) = o(n^\varepsilon)$ for every $\varepsilon \in (0, 1/2)$ by taking $D = \lfloor 1/\varepsilon \rfloor + 1$.

---

## 2. Main Results

**Theorem 1 (Arbitrary Polynomial Exponent $s(n) = O(n^\varepsilon)$).**  
*For every constant $\varepsilon \in (0, 1/2)$, there exist a constant integer $D = D(\varepsilon) \ge 3$, a threshold $n_0 = n_0(\varepsilon) \in \mathbb{N}$, and a deterministic polynomial-time computable family of functions $\phi_n : \{0,1\}^n \to [n]$ ($n \ge n_0$) satisfying Conditions 1 and 2 of Savický–Žák (`ECCC TR96-036`, §4) with*
$$s(n) = \left\lceil D \cdot 2^{\varepsilon \lceil \log_2(n+1) \rceil} \right\rceil \le D (2n)^\varepsilon + 1 < \sqrt{n} \qquad \text{and} \qquad p(n) = 2^D n^D + 1.$$

**Theorem 2 (Explicit Small Polynomial Degree $p(n) = O(n^D)$ for Every $D \ge 3$).**  
*There exists a universal constant $C \ge 1$ such that for every fixed integer $D \ge 3$, there exist a threshold $n_0 = n_0(D) \in \mathbb{N}$ and a deterministic polynomial-time computable family of functions $\phi_n : \{0,1\}^n \to [n]$ ($n \ge n_0$) satisfying Conditions 1 and 2 of Savický–Žák (`ECCC TR96-036`, §4) with*
$$p(n) = 2^D n^D + 1$$
*and, setting $m = \lceil \log_2(n + 1) \rceil$,*
$$s(n) = \left\lceil D \cdot 2^{\frac{m + \lceil (\log_2(Dm))^C \rceil}{D}} \right\rceil = O\!\left(n^{1/D} \cdot 2^{\frac{1}{D}(\log_2(D \lceil \log_2(n+1) \rceil))^C}\right) = n^{1/D + o(1)} < \sqrt{n}.$$
*In particular:*
1. *(Cubic subfunction bound)* For $D = 3$, $\phi_n$ satisfies Conditions 1 and 2 with $p(n) = 8n^3 + 1$ and $s(n) = n^{1/3 + o(1)} < \sqrt{n}$.
2. *(Independent proof of $s(n) < n^\varepsilon$)* For any fixed $\varepsilon \in (0, 1/2)$, choosing $D = \lfloor 1/\varepsilon \rfloor + 1 \ge 3$ gives $1/D < \varepsilon$ and hence $s(n) = n^{1/D + o(1)} < n^\varepsilon < \sqrt{n}$ for all sufficiently large $n$.

**Corollary (Read-Once Branching Program Lower Bound).**  
*By Savický–Žák (`ECCC TR96-036`, §4, p. 6), for every fixed $\varepsilon \in (0, 1/2)$ and the explicit family $\phi_n$ of Theorem 1 (or Theorem 2), the explicit Boolean function $f_n(x) = x_{\phi_n(x)}$ requires every `1-BP` to have size at least $2^{n - O(n^\varepsilon)} / \operatorname{poly}(n)$ (and at least $2^{n - n^{1/3 + o(1)}} / (8n^3 + 1)$ for $D = 3$).*

---

## 3. Self-Contained Algebraic and Combinatorial Lemmas

### Lemma 1 (Canonical Explicit Construction of $\mathbb{F}_{2^m}$)

*For every integer $n \ge 1$, let $m := \lceil \log_2(n + 1) \rceil$ and $q := 2^m$. Then:*
1. $n + 1 \le q \le 2n$.
2. *There exists at least one monic irreducible polynomial of degree $m$ in $\mathbb{F}_2[T]$.*
3. *The lexicographically first monic irreducible polynomial $P_m(T) \in \mathbb{F}_2[T]$ of degree $m$ (ordering $T^m + \sum_{j=0}^{m-1} c_j T^j$ by the integer $\sum_{j=0}^{m-1} c_j 2^j \in \{0, \dots, 2^m - 1\}$) can be found deterministically in time $O(n^{3/2} \log^2 n)$ (and in time $O(n \log^3 n)$ using Rabin's irreducibility test).*

**Proof.**
1. By definition of ceiling, $m \ge \log_2(n + 1) > m - 1$, so $2^m \ge n + 1$ and $2^{m-1} < n + 1$. Since $m \ge 1$, both $2^{m-1}$ and $n + 1$ are integers, whence $2^{m-1} \le n$ and therefore $q = 2^m \le 2n$.
2. For $m = 1$, $T \in \mathbb{F}_2[T]$ is monic and irreducible. For $m \ge 2$, fix an algebraic closure $\overline{\mathbb{F}}_2$ and let $\mathbb{F}_{2^m} \subset \overline{\mathbb{F}}_2$ be the splitting field of $T^{2^m} - T$. Every element of $\mathbb{F}_{2^m}$ whose minimal polynomial over $\mathbb{F}_2$ has degree strictly less than $m$ lies in a proper subfield $\mathbb{F}_{2^d}$ with $d \mid m$ and $1 \le d \le \lfloor m/2 \rfloor$. The total number of such elements is at most
   $$\sum_{\substack{d \mid m \\ d < m}} 2^d \le \sum_{j=1}^{\lfloor m/2 \rfloor} 2^j = 2^{\lfloor m/2 \rfloor + 1} - 2 < 2^m,$$
   because $\lfloor m/2 \rfloor + 1 \le m$ for every integer $m \ge 2$. Hence at least $2^m - (2^{\lfloor m/2 \rfloor + 1} - 2) \ge 2$ elements of $\mathbb{F}_{2^m}$ have degree $m$ over $\mathbb{F}_2$; the minimal polynomial of any such element is monic and irreducible of degree $m$ in $\mathbb{F}_2[T]$.
3. Enumerate all $2^m \le 2n$ monic polynomials $P(T) \in \mathbb{F}_2[T]$ of degree $m$ in lexicographic order. A monic polynomial $P(T)$ of degree $m \ge 2$ is reducible over $\mathbb{F}_2$ if and only if it is divisible by some monic polynomial $Q(T) \in \mathbb{F}_2[T]$ of degree $1 \le \deg(Q) \le \lfloor m/2 \rfloor$. There are
   $$\sum_{d=1}^{\lfloor m/2 \rfloor} 2^d = 2^{\lfloor m/2 \rfloor + 1} - 2 < 2 \cdot 2^{m/2} \le 2\sqrt{2n}$$
   such candidate divisors $Q(T)$. Testing $Q(T) \mid P(T)$ by polynomial long division in $\mathbb{F}_2[T]$ takes $O(m^2) = O(\log^2 n)$ bit operations. Thus the lexicographically first irreducible polynomial $P_m(T)$ is found deterministically in time $O(n \cdot \sqrt{n} \cdot \log^2 n) = O(n^{3/2} \log^2 n) = \operatorname{poly}(n)$. (Alternatively, testing irreducibility via Rabin's test — verifying $T^{2^m} \equiv T \pmod{P}$ and $\gcd(T^{2^{m/p'}} - T \bmod P, P) = 1$ for every prime divisor $p' \mid m$ — takes $O(m^3)$ bit operations per candidate, reducing the search to $O(n \log^3 n)$.) $\square$

---

### Definition of the BCH Odd-Power Linear Map $L$

Fix integers $n \ge 1$ and $D \ge 1$. Let $m := \lceil \log_2(n + 1) \rceil$, $q := 2^m$, and $r := D m$. Let $P_m(T) \in \mathbb{F}_2[T]$ be the canonical monic irreducible polynomial of degree $m$ from Lemma 1, and identify $\mathbb{F}_q := \mathbb{F}_2[T]/(P_m(T))$ with $\mathbb{F}_2^m$ via the standard polynomial basis $(1, T, \dots, T^{m-1})$, and $\mathbb{F}_q^D$ with $\mathbb{F}_2^{Dm} = \mathbb{F}_2^r$ by concatenating the $D$ length-$m$ bit vectors.

For each $i \in \{1, 2, \dots, n\}$, since $1 \le i \le n < 2^m$, let $\alpha_i \in \mathbb{F}_q^*$ be the unique nonzero field element whose coordinate vector in the polynomial basis is the $m$-bit binary expansion of $i$. Thus $\alpha_1, \dots, \alpha_n \in \mathbb{F}_q^*$ are **pairwise distinct and nonzero**. Define
$$v_i := \bigl(\alpha_i,\; \alpha_i^3,\; \alpha_i^5,\; \dots,\; \alpha_i^{2D - 1}\bigr) \in \mathbb{F}_q^D \cong \mathbb{F}_2^r \qquad (i \in [n]),$$
and define the $\mathbb{F}_2$-linear map $L : \{0,1\}^n \to \mathbb{F}_2^r$ by
$$L(x) := \sum_{i=1}^n x_i v_i \qquad (\text{addition in } \mathbb{F}_2^r = \mathbb{F}_q^D).$$

---

### Lemma 2 (BCH Linear Independence, Subspace Dimension Bound, and Exact Affine Image)

*With $L : \{0,1\}^n \to \mathbb{F}_2^r$ as defined above, the following hold for every $n \ge 1$ and $D \ge 1$:*
- **(a) ($2D$-wise $\mathbb{F}_2$-linear independence.)** *For every nonempty subset $S \subseteq [n]$ with $1 \le |S| \le 2D$, $\sum_{i \in S} v_i \neq 0$ in $\mathbb{F}_2^r$.*
- **(b) (Subspace dimension lower bound.)** *For every subset $J \subseteq [n]$ with $|J| \ge s \ge D$, let $W_J := \operatorname{span}_{\mathbb{F}_2}\{v_j : j \in J\} \subseteq \mathbb{F}_2^r$. Then*
  $$|W_J| \ge \binom{|J|}{D} \ge \binom{s}{D} \ge \left(\frac{s}{D}\right)^D,$$
  *and consequently*
  $$\dim_{\mathbb{F}_2}(W_J) \ge \left\lceil \log_2 \binom{s}{D} \right\rceil \ge D \log_2\!\left(\frac{s}{D}\right).$$
- **(c) (Exact affine source under restrictions.)** *For every $I \subseteq [n]$, every $\alpha \in \{0,1\}^I$, and $J := [n] \setminus I$, define $g_\alpha := \sum_{i \in I} \alpha_i v_i \in \mathbb{F}_2^r$ and $A_{\alpha, J} := g_\alpha + W_J \subseteq \mathbb{F}_2^r$. Then $\{L(\alpha, y) : y \in \{0,1\}^J\} = A_{\alpha, J}$, and if $Y \sim U(\{0,1\}^J)$ is uniform, then $L(\alpha, Y)$ is uniformly distributed on the $\dim_{\mathbb{F}_2}(W_J)$-dimensional affine subspace $A_{\alpha, J} \subseteq \mathbb{F}_2^r$.*

**Proof.**
- **(a)** Suppose for contradiction that $S \subseteq [n]$ is nonempty, $t := |S| \le 2D$, and $\sum_{i \in S} v_i = 0$ in $\mathbb{F}_q^D$. By definition of $v_i$,
  $$\sum_{i \in S} \alpha_i^{2j - 1} = 0 \qquad \text{for every } j \in \{1, 2, \dots, D\}.$$
  Consider any integer $k \in \{1, 2, \dots, 2D\}$. Factor $k = 2^e \cdot u$ with $e \ge 0$ and $u \ge 1$ odd. Since $u \le k \le 2D$ and $u$ is odd while $2D$ is even, we have $u \le 2D - 1$, so $u = 2j - 1$ for some $j \in \{1, \dots, D\}$. Because $\operatorname{char}(\mathbb{F}_q) = 2$, the Frobenius map $z \mapsto z^2$ is additive on $\mathbb{F}_q$, and by induction on $e \ge 0$,
  $$\sum_{i \in S} \alpha_i^k = \sum_{i \in S} \bigl(\alpha_i^{2j - 1}\bigr)^{2^e} = \left(\sum_{i \in S} \alpha_i^{2j - 1}\right)^{2^e} = 0.$$
  In particular, since $t \le 2D$, the equations $\sum_{i \in S} \alpha_i^k = 0$ hold for all $k = 1, 2, \dots, t$. Writing $S = \{i_1, \dots, i_t\}$, the $t \times t$ matrix $A = (\alpha_{i_\ell}^k)_{1 \le k, \ell \le t}$ over $\mathbb{F}_q$ satisfies $A \cdot (1, 1, \dots, 1)^\top = 0$, where $(1, \dots, 1)^\top \neq 0$. Yet $A$ is a scaled Vandermonde matrix with determinant
  $$\det(A) = \left(\prod_{\ell=1}^t \alpha_{i_\ell}\right) \prod_{1 \le a < b \le t} (\alpha_{i_b} - \alpha_{i_a}) \neq 0,$$
  since $\alpha_{i_1}, \dots, \alpha_{i_t} \in \mathbb{F}_q^*$ are nonzero and pairwise distinct. This contradicts $A \cdot (1, \dots, 1)^\top = 0$.

- **(b)** Consider the map $\Phi : \binom{J}{D} \to W_J$ defined by $\Phi(B) := \sum_{j \in B} v_j$. If $B, B' \in \binom{J}{D}$ satisfy $\Phi(B) = \Phi(B')$, then over $\mathbb{F}_2$ (where $v + v = 0$),
  $$0 = \Phi(B) + \Phi(B') = \sum_{j \in B \triangle B'} v_j,$$
  where $B \triangle B' = (B \setminus B') \cup (B' \setminus B)$ has size $|B \triangle B'| \le |B| + |B'| = 2D$. By part (a), $B \triangle B' = \emptyset$, i.e., $B = B'$. Hence $\Phi$ is injective, giving
  $$2^{\dim_{\mathbb{F}_2}(W_J)} = |W_J| \ge \left|\binom{J}{D}\right| = \binom{|J|}{D} \ge \binom{s}{D}.$$
  Moreover, for all integers $s \ge D \ge 1$ and $0 \le j \le D - 1$, we have $(s - j) D = s D - j D \ge s D - j s = s(D - j)$, so $\frac{s - j}{D - j} \ge \frac{s}{D}$. Multiplying over $j = 0, 1, \dots, D - 1$ yields
  $$\binom{s}{D} = \prod_{j=0}^{D-1} \frac{s - j}{D - j} \ge \left(\frac{s}{D}\right)^D.$$
  Since $\dim_{\mathbb{F}_2}(W_J)$ is an integer and $2^{\dim_{\mathbb{F}_2}(W_J)} \ge \binom{s}{D} \ge (s/D)^D$, taking $\log_2$ gives $\dim_{\mathbb{F}_2}(W_J) \ge \lceil \log_2 \binom{s}{D} \rceil \ge D \log_2(s/D)$.

- **(c)** Define $\Lambda_J : \mathbb{F}_2^J \to W_J$ by $\Lambda_J(y) := \sum_{j \in J} y_j v_j$. By definition of $W_J$, $\Lambda_J$ is a surjective $\mathbb{F}_2$-linear homomorphism, so for every $w \in W_J$ the fiber $\Lambda_J^{-1}(w)$ is a coset of $\ker(\Lambda_J)$ and hence has size $|\ker(\Lambda_J)| = 2^{|J| - \dim_{\mathbb{F}_2}(W_J)}$. Since $L(\alpha, y) = g_\alpha + \Lambda_J(y)$, the image of $L(\alpha, \cdot)$ is $g_\alpha + W_J = A_{\alpha, J}$, and every $z \in A_{\alpha, J}$ is attained by exactly $2^{|J| - \dim_{\mathbb{F}_2}(W_J)}$ assignments $y \in \{0,1\}^J$. Thus $L(\alpha, Y)$ is uniform on $A_{\alpha, J}$. $\square$

---

### Lemma 3 (Composition Principle: Zero-Error Affine Disperser $\implies$ Conditions 1 and 2)

*Let $n \ge 1$, $D \ge 1$, $m = \lceil \log_2(n + 1) \rceil$, $r = D m$, and let $L : \{0,1\}^n \to \mathbb{F}_2^r$ be the BCH map of Lemma 2. Define the canonical clamping surjection $\tau : \{0,1\}^m \to [n]$ by interpreting $u \in \{0,1\}^m$ as an integer $\operatorname{int}(u) \in \{0, 1, \dots, 2^m - 1\}$ in binary and setting*
$$\tau(u) := \begin{cases} \operatorname{int}(u) & \text{if } 1 \le \operatorname{int}(u) \le n, \\ 1 & \text{otherwise.} \end{cases}$$
*Suppose $k \in \mathbb{Z}_{\ge 0}$ and $\Psi : \mathbb{F}_2^r \to \{0,1\}^m$ is a zero-error affine disperser for min-entropy $k$ (meaning that $\Psi(A) = \{0,1\}^m$ for every affine subspace $A \subseteq \mathbb{F}_2^r$ of dimension at least $k$), and define*
$$\phi_n(x) := \tau\bigl(\Psi(L(x))\bigr).$$
*Then for any integer $s \in [D, n]$ satisfying $s \ge D \cdot 2^{k / D}$ (more generally, satisfying $\binom{s}{D} > 2^{k - 1}$):*
1. *$\phi_n$ satisfies Condition 1 of Savický–Žák with parameter $s$.*
2. *$\phi_n$ satisfies Condition 2 of Savický–Žák with the polynomial $p(n) := 2^D n^D + 1$.*
3. *If $\Psi$ is deterministically computable in time $T_\Psi(r)$, then $\phi_n(x)$ is deterministically computable in time $O(n^{3/2} \log^2 n + D n \log^2 n + T_\Psi(D \lceil \log_2(n + 1) \rceil))$ (and $O(n \log^3 n + D n \log^2 n + T_\Psi(D \lceil \log_2(n + 1) \rceil))$ with Rabin's irreducibility test).*

**Proof.**
1. *(Condition 1.)* Let $I \subseteq [n]$ have $|I| \le n - s$, let $\alpha \in \{0,1\}^I$, and set $J := [n] \setminus I$, so $|J| = n - |I| \ge s \ge D$. By Lemma 2(b),
   $$2^{\dim_{\mathbb{F}_2}(W_J)} = |W_J| \ge \binom{s}{D}.$$
   If $s \ge D \cdot 2^{k/D}$, then $\binom{s}{D} \ge (s/D)^D \ge 2^k > 2^{k - 1}$. In either case, since both $\dim_{\mathbb{F}_2}(W_J)$ and $k$ are integers, $2^{\dim_{\mathbb{F}_2}(W_J)} > 2^{k-1}$ implies $\dim_{\mathbb{F}_2}(W_J) \ge k$. By Lemma 2(c), the image of $L|_{\alpha}$ on $\{0,1\}^J$ is the affine subspace $A_{\alpha, J} = g_\alpha + W_J \subseteq \mathbb{F}_2^r$ of dimension $\dim_{\mathbb{F}_2}(W_J) \ge k$. Since $\Psi$ is a zero-error affine disperser for min-entropy $k$, $\Psi(A_{\alpha, J}) = \{0,1\}^m$. Finally, by Lemma 1(1), $2^m \ge n + 1 > n$, so every integer $t \in [n]$ has an $m$-bit binary representation $u_t \in \{0,1\}^m$ with $\tau(u_t) = t$; thus $\tau(\{0,1\}^m) = [n]$ and
   $$\phi_n|_{\alpha}(\{0,1\}^J) = \tau\bigl(\Psi(A_{\alpha, J})\bigr) = \tau(\{0,1\}^m) = [n].$$

2. *(Condition 2.)* Let $I \subseteq [n]$ be any subset (in particular $|I| = n - s$) and let $J := [n] \setminus I$. For every $\alpha \in \{0,1\}^I$ and $y \in \{0,1\}^J$,
   $$\phi_n|_{\alpha}(y) = \tau\!\left(\Psi\!\left(g_\alpha + \sum_{j \in J} y_j v_j\right)\right), \qquad \text{where } g_\alpha := \sum_{i \in I} \alpha_i v_i \in \mathbb{F}_2^r.$$
   Hence the subfunction $\phi_n|_{\alpha} : \{0,1\}^J \to [n]$ depends on $\alpha$ solely through the vector $g_\alpha \in \mathbb{F}_2^r$. Therefore, by Lemma 1(1) ($2^m \le 2n$),
   $$\left|\left\{\phi_n|_{\alpha} : \alpha \in \{0,1\}^I\right\}\right| \le \left|\mathbb{F}_2^r\right| = 2^{Dm} = (2^m)^D \le (2n)^D = 2^D n^D = p(n) - 1.$$

3. *(Explicitness / Running Time.)* Given $x \in \{0,1\}^n$: compute $m = \lceil \log_2(n+1) \rceil$ and construct the canonical irreducible polynomial $P_m(T)$ via Lemma 1 in time $O(n^{3/2} \log^2 n)$ (or $O(n \log^3 n)$ with Rabin's test). For each $i \in [n]$ with $x_i = 1$, compute $\alpha_i^2, \alpha_i^3, \dots, \alpha_i^{2D - 1}$ in $\mathbb{F}_2[T]/(P_m(T))$ using $2D - 2$ field multiplications (each taking $O(m^2) = O(\log^2 n)$ bit operations) and XOR the $D$ resulting $m$-bit words into the accumulator $L(x) \in \mathbb{F}_2^r$, taking total time $O(D n \log^2 n)$. Evaluate $\Psi(L(x)) \in \{0,1\}^m$ in time $T_\Psi(r)$, and apply $\tau$ in time $O(\log n)$. $\square$

---

### Lemma 4 (From Exponential-Error Affine Extractor to Zero-Error Affine Disperser)

*Let $\mathsf{AExt} : \mathbb{F}_2^r \to \{0,1\}^M$ be a deterministic $(k, \varepsilon)$-affine extractor over $\mathbb{F}_2$, meaning that for every affine subspace $A \subseteq \mathbb{F}_2^r$ of dimension at least $k$ and $U_A$ uniform on $A$,*
$$\mathrm{TV}\bigl(\mathsf{AExt}(U_A), U_M\bigr) := \frac{1}{2} \sum_{z \in \{0,1\}^M} \left|\Pr[\mathsf{AExt}(U_A) = z] - 2^{-M}\right| \le \varepsilon.$$
*Suppose $1 \le m \le M$ and $\varepsilon < 2^{-m}$. Let $\Pi_m : \{0,1\}^M \to \{0,1\}^m$ be projection onto the first $m$ coordinates, and set $\Psi := \Pi_m \circ \mathsf{AExt}$. Then $\Psi : \mathbb{F}_2^r \to \{0,1\}^m$ is a zero-error affine disperser for min-entropy $k$.*

**Proof.** Let $A \subseteq \mathbb{F}_2^r$ be any affine subspace of dimension at least $k$, and fix an arbitrary target string $y \in \{0,1\}^m$. Let $E_y := \{y\} \times \{0,1\}^{M - m} \subseteq \{0,1\}^M$. Then $\Pr[\Psi(U_A) = y] = \Pr[\mathsf{AExt}(U_A) \in E_y]$ and $\Pr[U_M \in E_y] = |E_y|/2^M = 2^{-m}$. For any two distributions $P, Q$ on $\{0,1\}^M$ and any event $E \subseteq \{0,1\}^M$,
$$|P(E) - Q(E)| = \frac{1}{2}\bigl(|P(E) - Q(E)| + |P(E^c) - Q(E^c)|\bigr) \le \frac{1}{2} \sum_{z \in \{0,1\}^M} |P(z) - Q(z)| = \mathrm{TV}(P, Q).$$
Applying this with $P = \mathsf{AExt}(U_A)$, $Q = U_M$, and $E = E_y$ yields
$$\left|\Pr[\Psi(U_A) = y] - 2^{-m}\right| \le \mathrm{TV}\bigl(\mathsf{AExt}(U_A), U_M\bigr) \le \varepsilon < 2^{-m}.$$
Hence $\Pr[\Psi(U_A) = y] \ge 2^{-m} - \varepsilon > 0$, so there exists $a \in A$ with $\Psi(a) = y$. Since $y \in \{0,1\}^m$ was arbitrary, $\Psi(A) = \{0,1\}^m$. $\square$

---

## 4. Proofs of Theorems 1 and 2

### 4.1 Proof of Theorem 1

We invoke the explicit linear-entropy affine extractor over $\mathbb{F}_2$ with linear output length and exponentially small statistical distance due to Bourgain:

> **Fact A (Bourgain, *GAFA* 17(1):33–57, 2007, DOI `10.1007/s00039-007-0593-z`; multi-bit linear-output / exponential-error formulation as recorded in Cheraghchi–Didier–Shokrollahi, `arXiv:0901.2120v2` / *IEEE Trans. Inform. Theory* 2012, Theorem 12; Li, *FOCS 2016* / `ECCC TR15-125` Rev. 2, Table 1; and Cheraghchi, `arXiv:1808.02974`, Lemma 5).**  
> *For every constant $\delta \in (0, 1]$, there exist constants $c_1 = c_1(\delta) > 0$, $c_2 = c_2(\delta) > 0$, and $r_0 = r_0(\delta) \in \mathbb{N}$ such that for every integer $r \ge r_0$, there is a deterministic $\operatorname{poly}(r)$-time computable $(\delta r, 2^{-c_2 r})$-affine extractor $\mathsf{AExt}_r : \mathbb{F}_2^r \to \{0,1\}^{M(r)}$ with output length $M(r) = \lfloor c_1 r \rfloor$.*

*(Remark: Alternative constructions achieving linear output and exponentially small error for any constant entropy rate $\delta > 0$ were subsequently given by Yehudayoff, Combinatorica 31(2):245–256, 2011, DOI `10.1007/s00493-011-2604-9`, and Li, CCC 2011 / ECCC TR10-064; moreover, Theorem 2 below gives a completely independent proof of $s(n) < n^\varepsilon$ using only Li's `ECCC TR15-125` Rev. 2 Theorem 1.17 zero-error affine disperser.)*

**Proof of Theorem 1.**
Fix any constant $\varepsilon \in (0, 1/2)$ and apply Fact A with $\delta := \varepsilon$, obtaining constants $c_1, c_2 > 0$ and $r_0 \in \mathbb{N}$. Define the constant integer
$$D := \max\!\left(3,\; \left\lceil \frac{2}{c_1} \right\rceil,\; \left\lceil \frac{2}{c_2} \right\rceil\right).$$
For $n \ge 1$, set $m := \lceil \log_2(n + 1) \rceil$, $r := D m$, and
$$s(n) := \left\lceil D \cdot 2^{\varepsilon m} \right\rceil, \qquad p(n) := 2^D n^D + 1.$$
By Lemma 1(1), $2^m \le 2n$, so $s(n) \le D (2n)^\varepsilon + 1$. Since $\varepsilon < 1/2$, we have $\frac{D(2n)^\varepsilon + 1}{\sqrt{n}} \to 0$ as $n \to \infty$, and $r = D m \to \infty$ as $n \to \infty$. Choose $n_0 = n_0(\varepsilon) \ge 4$ sufficiently large so that for every $n \ge n_0$:
1. $r = D m \ge r_0$;
2. $s(n) < \sqrt{n}$ (which also implies $D \le s(n) < \sqrt{n} \le n$).

Now fix any $n \ge n_0$. Since $c_1 D \ge 2$ and $m \ge 1$, we have
$$M(r) = \lfloor c_1 D m \rfloor \ge \lfloor 2 m \rfloor = 2 m \ge m.$$
Since $c_2 D \ge 2$ and $m \ge 1$, the statistical-distance error of $\mathsf{AExt}_r$ satisfies
$$\varepsilon_r := 2^{-c_2 r} = 2^{-c_2 D m} \le 2^{-2 m} < 2^{-m}.$$
By Lemma 4, the truncated function $\Psi_r := \Pi_m \circ \mathsf{AExt}_r : \mathbb{F}_2^r \to \{0,1\}^m$ is a zero-error affine disperser for integer min-entropy $k := \lceil \varepsilon r \rceil = \lceil \varepsilon D m \rceil$ (since any affine subspace of integer dimension $\ge k$ has dimension $\ge \varepsilon r$). Note that
$$s(n) = \left\lceil D \cdot 2^{\varepsilon m} \right\rceil \ge D \cdot 2^{\varepsilon m} = D \cdot 2^{(\varepsilon r)/D}.$$
Hence by Lemma 2(b), for every $J \subseteq [n]$ with $|J| \ge s(n)$,
$$\binom{s(n)}{D} \ge \left(\frac{s(n)}{D}\right)^D \ge 2^{\varepsilon r} > 2^{\lceil \varepsilon r \rceil - 1} = 2^{k - 1}$$
(since $\lceil x \rceil - 1 < x$ holds for every real $x \in \mathbb{R}$, immediately forcing the integer $\dim_{\mathbb{F}_2}(W_J) \ge k = \lceil \varepsilon r \rceil \ge \varepsilon r$).
Therefore, setting $\phi_n(x) := \tau(\Psi_r(L(x)))$, Lemma 3 immediately establishes:
- Condition 1 with $s(n) \le D (2n)^\varepsilon + 1 < \sqrt{n}$;
- Condition 2 with $p(n) = 2^D n^D + 1 = O(n^D)$;
- Deterministic running time $O(n^{3/2} \log^2 n + D n \log^2 n + \operatorname{poly}(D \log n)) = \operatorname{poly}(n)$ (and $O(n \log^3 n)$ with Rabin's irreducibility test, since $\operatorname{poly}(D \log n) = \operatorname{polylog}(n) = o(n)$). $\square$

---

### 4.2 Proof of Theorem 2

We invoke the explicit polylogarithmic-entropy zero-error affine disperser of Li (`ECCC TR15-125` Rev. 2, June 2017 — the extended version of `FOCS 2016` — Theorem 1.17), obtained by combining Li's polylogarithmic-entropy affine extractor with the affine output-length amplification theorem of Gabizon and Shaltiel (`RANDOM 2012`):

> **Fact B (Li, `ECCC TR15-125` Rev. 2, June 2017, Theorem 1.17 — extended version of *57th IEEE FOCS* 2016, pp. 168–177, DOI `10.1109/focs.2016.26`; combining Li's affine extractor with Gabizon–Shaltiel, *"Invertible zero-error dispersers and defective memory with stuck-at errors"*, *16th RANDOM 2012*, LNCS 7408, pp. 553–564, DOI `10.1007/978-3-642-32512-0_47`).**  
> *There exist universal constants $C \ge 1$ and $r_0 \in \mathbb{N}$ such that for all integers $r \ge r_0$ and $k \in \mathbb{N}$ with $\lceil (\log_2 r)^C \rceil \le k \le r$, there is a deterministic $\operatorname{poly}(r)$-time computable zero-error affine disperser $\mathcal{D}_{r, k} : \mathbb{F}_2^r \to \{0,1\}^{m_{\mathrm{out}}}$ for min-entropy $k$ with output length $m_{\mathrm{out}} = k - \lceil (\log_2 r)^C \rceil$.*

*(Note: Theorem 1.17 in `ECCC TR15-125` Rev. 2 writes $k \ge \log^C r$ and $m = k - \log^C r$; taking $\lceil (\log_2 r)^C \rceil$ ensures integer parameters and we may truncate to the first $m$ bits if $m_{\mathrm{out}} > m$.)*

**Proof of Theorem 2.**
Fix any integer $D \ge 3$. Let $C \ge 1$ and $r_0 \in \mathbb{N}$ be the universal constants of Fact B. For $n \ge 1$, set $m := \lceil \log_2(n + 1) \rceil$, $r := D m$,
$$k := m + \left\lceil (\log_2 r)^C \right\rceil, \qquad s(n) := \left\lceil D \cdot 2^{k / D} \right\rceil, \qquad p(n) := 2^D n^D + 1.$$
By Lemma 1(1), $2^m \le 2n$, so
$$s(n) \le D \cdot 2^{m / D} \cdot 2^{\frac{\lceil (\log_2(D m))^C \rceil}{D}} + 1 \le D (2n)^{1/D} \cdot 2^{\frac{1 + (\log_2(D m))^C}{D}} + 1.$$
Since $D \ge 3$, we have $\frac{1}{D} \le \frac{1}{3} < \frac{1}{2}$, while $m = O(\log n)$ implies $(\log_2(D m))^C = O((\log \log n)^C) = o(\log n)$, hence
$$2^{\frac{1 + (\log_2(D m))^C}{D}} = n^{o(1)} \qquad \text{and} \qquad s(n) = n^{1/D + o(1)} = o(\sqrt{n}).$$
Moreover, $\lceil (\log_2(Dm))^C \rceil = o(m)$, so for all sufficiently large $n$ we have $\lceil (\log_2 r)^C \rceil \le (D - 1) m$, i.e., $k \le D m = r$.

Choose $n_0 = n_0(D) \ge 4$ sufficiently large so that for every $n \ge n_0$:
1. $r = D m \ge r_0$;
2. $\lceil (\log_2 r)^C \rceil \le (D - 1) m$, so $\lceil (\log_2 r)^C \rceil \le k \le r$;
3. $s(n) < \sqrt{n}$ (which also implies $D \le s(n) < \sqrt{n} \le n$).

Fix any $n \ge n_0$. By Fact B, $\mathcal{D}_{r, k} : \mathbb{F}_2^r \to \{0,1\}^m$ is a deterministic $\operatorname{poly}(r)$-time zero-error affine disperser for min-entropy $k$ with output length $m_{\mathrm{out}} = k - \lceil (\log_2 r)^C \rceil = m$. Define $\phi_n(x) := \tau(\mathcal{D}_{r, k}(L(x)))$. Since $s(n) = \lceil D \cdot 2^{k/D} \rceil \ge D \cdot 2^{k/D}$, Lemma 3 yields:
- Condition 1 with $s(n) = n^{1/D + o(1)} < \sqrt{n}$;
- Condition 2 with $p(n) = 2^D n^D + 1$;
- Deterministic running time $O(n^{3/2} \log^2 n + D n \log^2 n + \operatorname{poly}(D \log n)) = \operatorname{poly}(n)$ (and $O(n \log^3 n)$ with Rabin's irreducibility test).

Specializing to $D = 3$ gives $p(n) = 8n^3 + 1$ and $s(n) = n^{1/3 + o(1)} < \sqrt{n}$. Specializing to $D = \lfloor 1/\varepsilon \rfloor + 1 \ge 3$ for any fixed $\varepsilon \in (0, 1/2)$ gives $1/D < \varepsilon$ and therefore $s(n) = n^{1/D + o(1)} < n^\varepsilon < \sqrt{n}$ for all sufficiently large $n$. $\square$

---

## 5. Remarks on Optimality and Remaining Frontier

1. **Existential baseline ($s = O(\log n)$):** Condition 1 trivially requires $s \ge \lceil \log_2 n \rceil$. Conversely, by a standard probabilistic union bound over $\binom{n}{s}$ subsets $J$ of size $s = 9m$ ($m = \lceil \log_2 n \rceil$) and all $(k-1)$-dimensional subspaces of $\mathbb{F}_2^r$ with $r = 4m$ and $k = 2m$, a random binary $r \times n$ matrix $M$ satisfies $\dim_{\mathbb{F}_2}(W_J) \ge 2m$ for **all** $s$-subsets $J \subseteq [n]$ simultaneously (failure probability $\le 2^{(k-1)r + s(m - r + k - 1)} < 2^{8m^2 - 9m^2} = 2^{-m^2} < 1$). Composing such a linear map with Fact B yields non-explicit $\phi_n$ satisfying Conditions 1 and 2 with $s(n) = O(\log n)$ and $p(n) = O(n^4)$.
2. **Why our explicit construction reaches $s(n) = O(n^\varepsilon)$:** In Lemma 3, the bottleneck on $s(n)$ is no longer the extractor/disperser $\Psi$ (Fact B works down to polylogarithmic entropy $(\log \log n)^C$), but rather the **BCH rank bound** $\dim_{\mathbb{F}_2}(W_J) \ge D \log_2(s/D)$, which requires $s = \Omega(n^{1/D})$ whenever $r = D m = O(\log n)$ with constant $D$. Further improving explicit $s(n)$ from $O(n^\varepsilon)$ to $n^{o(1)}$ or $\operatorname{polylog}(n)$ while preserving $p(n) = \operatorname{poly}(n)$ via the composition $\Psi \circ L$ reduces directly to explicitly constructing a binary $r \times n$ matrix ($r = O(\log n)$) whose every $s$ columns have $\mathbb{F}_2$-rank at least $(1 + \Omega(1)) \log_2 n$ (i.e., an explicit linear binary subspace-evasive set of size $n$ in $\mathbb{F}_2^{O(\log n)}$).

---

## 6. Exact Computational Verification

The standalone pure-Python exact-arithmetic script `verify.py` (using only standard-library integer and `Fraction` arithmetic, with zero floating-point operations) mechanically checks:
1. **Lemma 1:** Exact inequality $n + 1 \le 2^{\lceil \log_2(n+1) \rceil} \le 2n$ for $1 \le n \le 10000$; exact Gauss irreducibility counts and canonical irreducible polynomials $P_m(T)$ for $m = 1, \dots, 12$; full finite-field axioms and Frobenius additivity on $\mathbb{F}_2[T]/(P_m(T))$ for $m = 1, \dots, 8$; and the impossibility threshold $2^s < n$ for all $3 \le n \le 25$ and $s < \sqrt{n}$.
2. **Lemma 2(a):** Exact verification that every $k \in \{1, \dots, 2D\}$ factors as $2^e(2j - 1)$ with $1 \le j \le D$ ($1 \le D \le 50$), and **exhaustive** verification of $2D$-wise $\mathbb{F}_2$-linear independence of $v_1, \dots, v_n$ (checking every nonempty subset $S \subseteq [n]$ of size $1 \le |S| \le 2D$ has nonzero XOR sum $\sum_{i \in S} v_i \ne 0$) for $(m, D) \in \{(4, 1), (4, 2), (4, 3), (5, 1), (5, 2)\}$.
3. **Lemma 2(b) & 2(c):** Exact integer verification of $D^D \binom{s}{D} \ge s^D$ for all $1 \le D \le 20$ and $D \le s \le 200$; exhaustive injectivity of $\Phi : \binom{J}{D} \to W_J$, exact $\mathbb{F}_2$-rank bounds (including adversarial subfield subsets $J = \mathbb{F}_{2^{m/2}}^*$ for $m = 6, 8$!), and exact uniform fiber counts $|\Lambda_J^{-1}(w)| = 2^{|J| - \dim W_J}$ over all $2^{|J|}$ assignments.
4. **Lemma 3 & Lemma 4:** Exact surjectivity of $\tau : \{0,1\}^m \to [n]$ ($1 \le n \le 500$); exact `Fraction` TV-distance-to-zero-error disperser verification for Lemma 4; **exhaustive end-to-end verification** of Savický–Žák Conditions 1 and 2 on a concrete BCH + explicit affine-disperser composition (checking every subset $I$ of size $n - s$ and every assignment $\alpha \in \{0,1\}^I$); and exact integer parameter / threshold checks for Theorems 1 and 2.

---

## 7. References

- **P. Savický and S. Žák** (1996/2000), *"A large lower bound for 1-branching programs"*, `ECCC TR96-036` (28 May 1996), §4, pp. 5–6; merged journal version *"A read-once lower bound and a $(1,+k)$-hierarchy for branching programs"* (combining `TR96-036` and `TR96-050`), *Theoretical Computer Science* **238**(1–2):347–362 (2000), DOI `10.1016/S0304-3975(98)00219-9`.
- **J. Bourgain** (2007), *"On the construction of affine extractors"*, *Geometric and Functional Analysis (GAFA)* **17**(1):33–57 (2007), DOI `10.1007/s00039-007-0593-z`.
- **A. Yehudayoff** (2011), *"Affine extractors over prime fields"*, *Combinatorica* **31**(2):245–256 (2011), DOI `10.1007/s00493-011-2604-9`.
- **X. Li** (2011), *"A new approach to affine extractors and dispersers"*, *Proceedings of the 26th Annual IEEE Conference on Computational Complexity (CCC 2011)*, pp. 137–147 (`ECCC TR10-064`).
- **M. Cheraghchi, F. Didier, and A. Shokrollahi** (2009/2012), *"Invertible extractors and wiretap protocols"*, *IEEE Trans. Inform. Theory* (preliminary version *ISIT 2009*, DOI `10.1109/isit.2009.5205583`; `arXiv:0901.2120v2`, Theorem 12).
- **A. Gabizon and R. Shaltiel** (2012), *"Invertible zero-error dispersers and defective memory with stuck-at errors"*, *Proceedings of the 16th International Workshop on Randomization and Computation (RANDOM 2012)*, LNCS 7408, pp. 553–564, DOI `10.1007/978-3-642-32512-0_47`.
- **X. Li** (2016/2017), *"Improved two-source extractors, and affine extractors for polylogarithmic entropy"*, *Proceedings of the 57th Annual IEEE Symposium on Foundations of Computer Science (FOCS 2016)*, pp. 168–177, DOI `10.1109/focs.2016.26`; extended version `ECCC TR15-125` Rev. 2 (June 2017), Theorem 1.17.
