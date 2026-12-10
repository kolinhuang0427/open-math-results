# Unconditional Disproof of Zhang–Shi Conjecture 1: Optimal Exponential Separation Between Nondeterministic Communication Complexity and $1$-Parity Certificate Complexity of XOR Functions

## 1. Problem Statement and Primary Source

### Primary Source

- **Zhiqiang Zhang and Yaoyun Shi**, *"On the parity complexity measures of Boolean functions"*, *Theoretical Computer Science* **411**(26–28):2612–2618 (2010), `DOI:10.1016/j.tcs.2010.03.027`; preprint `arXiv:1004.0436v1` (`parity-complexity-tcs__1_.tex`, Section 5, `\label{conj:parity_optimal}`, lines 581–585; the first conjecture of §5 and of the paper, rendered as Conjecture 5.4 under the paper's shared section-theorem counter).

Verbatim statement (`parity-complexity-tcs__1_.tex`, L581–585):

> "The following conjecture, if true, would imply that $\mathrm{DC}(F)$ is polynomially related to $D_\oplus(f)$ (as well as $C_\oplus(f)$), by the Aho-Ullman-Yannakakis Theorem and Theorem~\ref{thm:dc}.
>
> **Conjecture 1 (`\label{conj:parity_optimal}`, rendered as Conjecture 5.4).** For any XOR function $F$ based on $f$, $N^1(F) = \Omega(C^1_\oplus(f))$."

### Definitions and Conventions

View $\{0,1\}^n$ as the $n$-dimensional vector space $\mathbb{F}_2^n$ over $\mathbb{F}_2$, with addition $+$ denoting bitwise XOR $\oplus$. For $z \in \mathbb{F}_2^n$, write $\operatorname{wt}(z) = |\{i \in [n] : z_i = 1\}|$ for its Hamming weight, $O(z) = \{i \in [n] : z_i = 1\}$ for its support, $Z(z) = \{i \in [n] : z_i = 0\}$ for its zero set, and $B(0, m) = \{z \in \mathbb{F}_2^n : \operatorname{wt}(z) \le m\}$ for the Hamming ball of radius $m$. For subsets $A, B \subseteq \mathbb{F}_2^n$, write $A + B = \{a + b : a \in A,\, b \in B\}$, and define the normalized convolution
$$(1_A * 1_B)(z) := \Pr_{X \sim \mathrm{Unif}(\mathbb{F}_2^n)}[X \in A \text{ and } X + z \in B] = \frac{|A \cap (B + z)|}{2^n}.$$

Following Zhang and Shi (`parity-complexity-tcs__1_.tex`, Definition 2.1 `\label{def:cert}` L270–284, and Section 5 L501–531):

1. **XOR function:** For a total Boolean function $f : \mathbb{F}_2^n \to \{0,1\}$, its associated two-party XOR function $F : \mathbb{F}_2^n \times \mathbb{F}_2^n \to \{0,1\}$ is $F(x, y) = f(x + y)$. Let $S := f^{-1}(1) \subseteq \mathbb{F}_2^n$.
2. **$1$-parity certificate complexity $C^1_\oplus(f)$:** For $x \in S$, a *$1$-parity certificate* of $f$ on $x$ is an affine subspace (coset) $b + V \subseteq \mathbb{F}_2^n$ such that $x \in b + V \subseteq S$; its size is $\operatorname{codim}(V) = n - \dim(V)$. Let $C_\oplus(f, x)$ be the minimum size of a $1$-parity certificate of $f$ on $x$, and for $f \not\equiv 0$ define
   $$C^1_\oplus(f) := \max_{x \in f^{-1}(1)} C_\oplus(f, x).$$
   (Per Zhang–Shi L284, $C^1_\oplus(f)$ is not defined when $f \equiv 0$; when $f \equiv 1$, $S = \mathbb{F}_2^n$ is a coset of codimension $0$, so $C^1_\oplus(1) = 0$.)
3. **Nondeterministic communication complexity $N^1(F)$ and $1$-rectangle cover number $C^1(F)$:** In a nondeterministic two-party protocol for $F$, Alice and Bob may make nondeterministic choices and exchange bits; the protocol computes $F$ if $F(x,y) = 1$ iff some nondeterministic execution accepts (outputs $1$). A combinatorial rectangle $A \times B \subseteq \mathbb{F}_2^n \times \mathbb{F}_2^n$ is *$1$-monochromatic* for $F$ iff $A \times B \subseteq F^{-1}(1)$, equivalently $A + B \subseteq S$. Let $C^1(F)$ be the minimum number of $1$-monochromatic rectangles whose union equals $F^{-1}(1)$.

   By the standard rectangle property of communication protocols (cf. Kushilevitz–Nisan, Ch. 2), each accepting transcript $\tau$ of a prefix-free cost-$k$ nondeterministic protocol induces a $1$-monochromatic rectangle $A_\tau \times B_\tau \subseteq F^{-1}(1)$ (where $A_\tau$ is the set of inputs $x$ for which Alice has a nondeterministic choice consistent with $\tau$, and similarly $B_\tau$ for Bob). Because a binary transcript tree of depth $\le k$ has at most $2^k$ leaves, we have $C^1(F) \le 2^{N^1(F)}$, i.e. $N^1(F) \ge \lceil \log_2 C^1(F) \rceil$. Conversely, given a cover $F^{-1}(1) = \bigcup_{i=1}^K (A_i \times B_i)$ with $K = C^1(F)$, Alice nondeterministically selects $i \in [K]$ with $x \in A_i$ (or a special reject symbol $0$ if no such $i$ exists) and sends $i$ in $\lceil \log_2(K + 1) \rceil$ bits, and Bob accepts iff $i \ge 1$ and $y \in B_i$ (matching Zhang–Shi L525–528 for one-sided output by Bob; sending $1$ additional bit if both players must learn the output). Thus, under both one-sided and two-sided output conventions,
   $$\lceil \log_2 C^1(F) \rceil \;\le\; N^1(F) \;\le\; \lceil \log_2(C^1(F) + 1) \rceil + 1. \tag{1}$$
4. **Fractional cover number $\operatorname{cov}^*_1(F)$ and diagonal independence parameter $k_{\mathrm{diag}}(f)$:** The LP relaxation of $C^1(F)$ (symmetrized over diagonal shifts $(x, y) \mapsto (x+s, y+s)$) is
   $$\operatorname{cov}^*_1(F) := \min\left\{\sum_i w_i : w_i \ge 0,\ A_i + B_i \subseteq S,\ \forall z \in S\ \sum_i w_i (1_{A_i} * 1_{B_i})(z) \ge 1\right\},$$
   which governs the amortized nondeterministic complexity $\lim_{m\to\infty} N^1(F^{\wedge m})/m = \log_2 \operatorname{cov}^*_1(F)$ (while $C^1_\oplus(f^{\wedge m}) = m \cdot C^1_\oplus(f)$). Restricting the dual of $\operatorname{cov}^*_1(F)$ to point masses $\delta_z$ ($z \in S$) yields the lower bound
   $$k_{\mathrm{diag}}(f) := \max_{z \in S} \min_{\substack{C \subseteq \mathbb{F}_2^n \\ z + C + C \subseteq S}} \log_2 \frac{2^n}{|C|} = \max_{z \in S} \log_2 \frac{2^n}{\alpha(\operatorname{Cay}(\mathbb{F}_2^n, (\mathbb{F}_2^n \setminus S) + z))} \;\le\; \log_2 \operatorname{cov}^*_1(F) \;\le\; \log_2 C^1(F) \;\le\; N^1(F). \tag{2}$$

---

## 2. Main Results

We **disprove** Zhang–Shi Conjecture 1 unconditionally, showing that $N^1(F)$ and $C^1_\oplus(f)$ are not even polynomially related: $C^1_\oplus(f)$ can be **exponentially** larger than $N^1(F)$, which is optimal up to the constant in the exponent.

> **Theorem 1 (Optimal Exponential Separation; Disproof of Zhang–Shi Conjecture 1).**
> For every fixed $\alpha \in (0, 1/2)$ and every integer $t > \frac{9(1-\alpha)}{2(1-2\alpha)}$, there exists $n_0(\alpha, t)$ such that for every integer $n \ge n_0(\alpha, t)$, there exists a total Boolean function $f_n : \mathbb{F}_2^n \to \{0,1\}$ with XOR-lift $F_n(x, y) = f_n(x + y)$ satisfying
> $$N^1(F_n) \;\le\; \left(\frac{t}{2} + 1\right)\log_2 n + 2t + 7 \qquad \text{and} \qquad C^1_\oplus(f_n) \;\ge\; C_\oplus(f_n, 0^n) \;\ge\; \left\lfloor \frac{\lfloor n^\alpha \rfloor}{5} \right\rfloor + 1 \;=\; \Omega(n^\alpha).$$
> In particular:
> 1. Taking $\alpha = 1/4$ and $t = 8$: for all sufficiently large $n$ (and verified in exact rational arithmetic for $n \in \{10^{14}, 10^{16}, 10^{20}\}$),
>    $$N^1(F_n) \;\le\; 5\log_2 n + 23 \qquad \text{and} \qquad C^1_\oplus(f_n) \;\ge\; \left\lfloor \frac{\lfloor n^{1/4} \rfloor}{5} \right\rfloor + 1 \;=\; \Omega\!\left(2^{\frac{1}{20} N^1(F_n)}\right).$$
>    Concretely, at $n = 10^{14}$, $N^1(F_n) \le 244$ while $C^1_\oplus(f_n) \ge 633$; at $n = 10^{20}$, $N^1(F_n) \le 344$ while $C^1_\oplus(f_n) \ge 20{,}001$.
> 2. Taking $\alpha = 1/4$ and $t = 7$: for all sufficiently large $n$ (verified concretely at $n = 10^{72}$, where $N^1(F_n) \le 1087$ vs. $C^1_\oplus(f_n) \ge 2 \cdot 10^{17} + 1$),
>    $$N^1(F_n) \;\le\; \frac{9}{2}\log_2 n + 21 \qquad \text{and} \qquad C^1_\oplus(f_n) \;\ge\; \left\lfloor \frac{\lfloor n^{1/4} \rfloor}{5} \right\rfloor + 1 \;=\; \Omega\!\left(2^{\frac{1}{18} N^1(F_n)}\right).$$

> **Corollary 1 (Fractional, Amortized, and Diagonal Separations).**
> By (2), the functions $f_n$ of Theorem 1 also satisfy $k_{\mathrm{diag}}(f_n) \le \log_2 \operatorname{cov}^*_1(F_n) = O_\alpha(\log n)$ while $C^1_\oplus(f_n) = \Omega(n^\alpha)$. Thus even the fractional cover number $\log_2 \operatorname{cov}^*_1(F)$ and the diagonal Cayley independence parameter $k_{\mathrm{diag}}(f)$ are exponentially separated from $C^1_\oplus(f)$.

> **Theorem 2 (Polylogarithmic vs. $\sqrt{n \log n}$ Tradeoff).**
> For all sufficiently large $n$ (and verified concretely at $n = 2^{26}$, where $N^1(F_n) \le 1847$ vs. $C^1_\oplus(f_n) \ge 10{,}443$, and at $n = 2^{30}$, where $N^1(F_n) \le 2472$ vs. $C^1_\oplus(f_n) \ge 44{,}870$), there exists a total Boolean function $f_n : \mathbb{F}_2^n \to \{0,1\}$ with
> $$N^1(F_n) \;\le\; 3\log_2^2 n + O(\log n) \;=\; O(\log^2 n) \qquad \text{and} \qquad C^1_\oplus(f_n) \;\ge\; \left\lfloor \frac{1}{4}\sqrt{n\log_2 n} \right\rfloor + 1 \;=\; \Omega(\sqrt{n \log n}).$$

> **Theorem 3 (Tight Matching Universal Upper Bound).**
> For every non-identically-zero total Boolean function $f : \mathbb{F}_2^n \to \{0,1\}$ with $S = f^{-1}(1)$ and stabilizer subspace $\operatorname{Stab}(S) := \{p \in \mathbb{F}_2^n : S + p = S\}$,
> $$C^1_\oplus(f) \;\le\; \operatorname{codim}(\operatorname{Stab}(S)) \;\le\; C^1(F) - 1 \;\le\; 2^{N^1(F)} - 1 \;<\; 2^{N^1(F)}.$$
> In particular, the exponential separation $C^1_\oplus(f_n) = 2^{\Theta(N^1(F_n))}$ of Theorem 1 is optimal up to the constant in the exponent.

---

## 3. Construction and Core Lemmas

### Intuition Behind the Construction

Green's classical Hamming-ball example (Green 2004; cf. Hatami–Hosseini–Lovett 2018, Example 1.4) exhibits a dense set $A = B(0, \lfloor n/2 \rfloor - r) \subseteq \mathbb{F}_2^n$ ($r = \lfloor \frac{1}{2}\sqrt{n} \rfloor$) whose sumset $A + A \subseteq B(0, n - 2r)$ contains no linear subspace of codimension $< 2r$. Taking $f = \mathbf{1}_{B(0, n - 2r)}$ directly fails as a counterexample to Zhang–Shi Conjecture 1 because its boundary $\{z : \operatorname{wt}(z) = n - 2r\}$ embeds set disjointness $\mathrm{DISJ}_{n, r}$, forcing $N^1(F) = \Omega(r)$.

Our construction overcomes this boundary obstruction by **patching the outer shell** $\{z : \lfloor n/2 \rfloor < \operatorname{wt}(z) \le n - 2r\}$ with a sparse probabilistic union $E = \bigcup_{j=1}^M H_{I_j, p_j}$ of codimension-$(t+1)$ affine subspaces
$$H_{I, p} := \{z \in \mathbb{F}_2^n : z_i = 0 \text{ for all } i \in I,\text{ and } z_p = 1\} \qquad \left(I \in \binom{[n]}{t},\ p \in [n] \setminus I\right),$$
none of which contains $0^n$, and defining
$$S := B(0, n - 2r) \cup E, \qquad f := \mathbf{1}_S, \qquad F(x, y) := f(x + y). \tag{3}$$
The heart of the proof is a sharp asymmetry between **covering** the outer shell and **destroying** linear subspaces through $0^n$:
- Every $z \in B(0, \lfloor n/2 \rfloor)$ has large convolution $(1_A * 1_A)(z)$ (Lemma 3.2), so $L = O(n)$ diagonal translates $(s_\ell + A) \times (s_\ell + A) \subseteq F^{-1}(1)$ cover all pairs $(x, y)$ with $\operatorname{wt}(x + y) \le \lfloor n/2 \rfloor$.
- Every $z$ in the outer shell $\lfloor n/2 \rfloor < \operatorname{wt}(z) \le n - 2r$ has at least $2r$ zeros and $> n/2$ ones, so $M = \Theta\!\left(n \binom{n}{t}/\binom{2r}{t}\right)$ random $H_{I_j, p_j}$ cover the entire outer shell, and each $H_{I_j, p_j}$ contributes only $2^{t+1}$ monochromatic $1$-rectangles.
- Conversely, if a linear subspace $W_0 \le \mathbb{F}_2^n$ of codimension $d$ lies inside $S = B(0, n - 2r) \cup E$, then **iterative RREF pivot elimination** (Lemma 3.3) forces $s$ *distinct* sets $I_{j_1}, \dots, I_{j_s}$ to lie inside a *single* coordinate set $U \subseteq [n]$ of size $u = d + s - 1 \ll 2r$. Since $\binom{u}{t}/\binom{2r}{t} \le (u/(2r))^t$ decays as $t$-th power of $u/(2r)$, a union bound over all $\binom{n}{u}$ sets $U$ rules this out with high probability!

---

### Lemma 3.1 (Elementary Binomial and Rational Inequalities)

We collect four elementary inequalities with complete self-contained proofs:

1. **(Central binomial lower bound)** For every integer $\ell \ge 1$,
   $$\binom{\ell}{\lfloor \ell/2 \rfloor} 2^{-\ell} \;\ge\; \frac{1}{2\sqrt{\ell}}.$$
2. **(Base-$2$ exponential lower bound)** For every real $x \in [0, 1/2]$,
   $$1 - x \;\ge\; 2^{-3x}.$$
3. **(Factorial and binomial upper bound)** For all integers $1 \le k \le N$,
   $$k! \;>\; \left(\frac{k}{3}\right)^k \qquad \text{and} \qquad \binom{N}{k} \;<\; \left(\frac{3N}{k}\right)^k.$$
4. **(Rational Bernoulli covering bound)** For any real $p \in (0, 1]$, letting $k := \lceil 1/p \rceil$, for every integer $m \ge 1$ we have
   $$(1 - p)^{m k} \;\le\; 2^{-m}.$$

**Proof.**
1. First we show by induction on $a \ge 1$ that $\binom{2a}{a} 2^{-2a} \ge \frac{1}{2\sqrt{a}}$. For $a = 1$, $\binom{2}{1} 2^{-2} = \frac{1}{2} = \frac{1}{2\sqrt{1}}$. For the inductive step $a \to a+1$,
   $$\frac{\binom{2a+2}{a+1} 2^{-(2a+2)}}{\binom{2a}{a} 2^{-2a}} = \frac{2a+1}{2a+2} \ge \sqrt{\frac{a}{a+1}},$$
   since squaring yields $(2a+1)^2(a+1) - 4a(a+1)^2 = (a+1)(4a^2 + 4a + 1 - 4a^2 - 4a) = a + 1 > 0$.
   Now if $\ell = 2a$ ($a \ge 1$), then $\binom{2a}{a} 2^{-2a} \ge \frac{1}{2\sqrt{a}} = \frac{1}{\sqrt{2\ell}} \ge \frac{1}{2\sqrt{\ell}}$. If $\ell = 1$, $\binom{1}{0} 2^{-1} = \frac{1}{2} = \frac{1}{2\sqrt{1}}$. If $\ell = 2a + 1$ ($a \ge 1$), then
   $$\binom{2a+1}{a} 2^{-(2a+1)} = \frac{2a+1}{2a+2}\binom{2a}{a} 2^{-2a} \ge \frac{2a+1}{4(a+1)\sqrt{a}} \ge \frac{1}{2\sqrt{2a+1}},$$
   where the last inequality squares to $(2a+1)^3 - 4a(a+1)^2 = 4a^3 + 4a^2 + 2a + 1 > 0$.

2. Let $\phi(x) := 2^{-3x} - (1 - x)$ on $[0, 1/2]$. Then $\phi''(x) = (3 \ln 2)^2 2^{-3x} > 0$, so $\phi$ is strictly convex on $[0, 1/2]$. At the endpoints, $\phi(0) = 0$ and $\phi(1/2) = 2^{-3/2} - \frac{1}{2} = \frac{1}{2\sqrt{2}} - \frac{1}{2} < 0$. By convexity, $\phi(x) \le 0$ for all $x \in [0, 1/2]$.

3. By induction on $k \ge 1$: for $k = 1$, $1! = 1 > \frac{1}{3}$. For $k \to k + 1$, using the finite binomial expansion and $\frac{1}{j!} \le \frac{1}{j(j-1)}$ for $j \ge 2$,
   $$\left(1 + \frac{1}{k}\right)^k = 1 + 1 + \sum_{j=2}^k \frac{1}{j!}\prod_{i=0}^{j-1}\left(1 - \frac{i}{k}\right) \le 2 + \sum_{j=2}^k \left(\frac{1}{j-1} - \frac{1}{j}\right) = 3 - \frac{1}{k} < 3.$$
   Hence $(k+1)! = (k+1) k! > (k+1)(k/3)^k = \left(\frac{k+1}{3}\right)^{k+1} \cdot 3\left(\frac{k}{k+1}\right)^k > \left(\frac{k+1}{3}\right)^{k+1}$. Consequently, $\binom{N}{k} \le \frac{N^k}{k!} < \left(\frac{3N}{k}\right)^k$.

4. Since $1 - p^2 \le 1$, we have $1 - p \le \frac{1}{1+p}$. By Bernoulli's inequality, $(1 + p)^k \ge 1 + k p \ge 2$, so $(1 - p)^k \le (1 + p)^{-k} \le \frac{1}{2}$. Raising to the $m$-th power gives $(1 - p)^{m k} \le 2^{-m}$. $\square$

---

### Lemma 3.2 (Hamming-Ball Convolution Lower Bound and Diagonal Shift Cover)

Let $n \ge 64$, let $r \ge 1$ be an integer, set $R := \lfloor n/2 \rfloor - r$, and define the Hamming ball $A := B(0, R) \subseteq \mathbb{F}_2^n$. Suppose $R \ge 0$, and define
$$j_{\max}(n, r) := r + \left\lceil \frac{\sqrt{n}}{2} \right\rceil + \left\lfloor \frac{\sqrt{n}}{2} \right\rfloor.$$
Suppose $j_{\max}(n, r) \le \frac{\lceil n/2 \rceil}{8}$. Then:

1. **(Sumset inclusion)** $A + A \subseteq B(0, n - 2r)$.
2. **(Uniform convolution lower bound)** For every $z \in B(0, \lfloor n/2 \rfloor)$, writing $\ell := n - \operatorname{wt}(z) \ge \lceil n/2 \rceil \ge 32$,
   $$(1_A * 1_A)(z) \;\ge\; \frac{1}{16} \cdot 2^{-\frac{6\, j_{\max}(n, r)(j_{\max}(n, r) + 1)}{\ell}}.$$
   In particular:
   - If $r = \lfloor \frac{1}{2}\sqrt{n} \rfloor$ and $n \ge 10^4$, then $j_{\max}(n, r) \le \frac{\lceil n/2 \rceil}{8}$ and $\frac{6\, j_{\max}(j_{\max}+1)}{\lceil n/2 \rceil} \le 28$, whence $(1_A * 1_A)(z) \ge 2^{-32}$ for all $z \in B(0, \lfloor n/2 \rfloor)$.
   - If $r = \lfloor \frac{1}{2}\sqrt{n\log_2 n} \rfloor$ and $n \ge 2000$, then $j_{\max}(n, r) \le \frac{\lceil n/2 \rceil}{8}$ and $\frac{6\, j_{\max}(j_{\max}+1)}{\lceil n/2 \rceil} \le 13 \log_2 n$, whence $(1_A * 1_A)(z) \ge \frac{1}{16} n^{-13}$ for all $z \in B(0, \lfloor n/2 \rfloor)$.
3. **(Diagonal shift cover)** If $(1_A * 1_A)(z) \ge c_0 > 0$ for every $z \in B(0, \lfloor n/2 \rfloor)$, then setting $L := (2n + 1)\lceil 1/c_0 \rceil$, there exist shifts $s_1, \dots, s_L \in \mathbb{F}_2^n$ such that every $(x, y) \in \mathbb{F}_2^n \times \mathbb{F}_2^n$ with $\operatorname{wt}(x + y) \le \lfloor n/2 \rfloor$ belongs to $\bigcup_{\ell=1}^L (s_\ell + A) \times (s_\ell + A)$, and every rectangle $(s_\ell + A) \times (s_\ell + A)$ satisfies $(s_\ell + A) + (s_\ell + A) = A + A \subseteq B(0, n - 2r)$.

**Proof.**
1. For any $a_1, a_2 \in A$, $\operatorname{wt}(a_1 + a_2) \le \operatorname{wt}(a_1) + \operatorname{wt}(a_2) \le 2R = 2\lfloor n/2 \rfloor - 2r \le n - 2r$.

2. Fix $z \in B(0, \lfloor n/2 \rfloor)$ and set $m := \operatorname{wt}(z) \le \lfloor n/2 \rfloor$ and $\ell := n - m \ge \lceil n/2 \rceil \ge n/2 \ge 32$. For $X \sim \mathrm{Unif}(\mathbb{F}_2^n)$, the coordinate sums
   $$U := \sum_{i \in Z(z)} X_i \sim \operatorname{Bin}(\ell, 1/2), \qquad V := \sum_{i \in O(z)} X_i \sim \operatorname{Bin}(m, 1/2)$$
   are independent, and satisfy $\operatorname{wt}(X) = U + V$ and $\operatorname{wt}(X + z) = U + (m - V)$. Thus $X \in A$ and $X + z \in A$ hold simultaneously if and only if
   $$U + \max(V, m - V) \le R \iff U + \left|V - \frac{m}{2}\right| \le R - \frac{m}{2} = \lfloor n/2 \rfloor - r - \frac{m}{2}.$$
   Since $\lfloor n/2 \rfloor \ge \frac{n-1}{2} = \frac{\ell + m - 1}{2}$, we have $R - \frac{m}{2} \ge \frac{\ell - 1}{2} - r$. Define the two independent events
   $$\mathcal{E}_V := \left\{\left|V - \frac{m}{2}\right| \le \frac{\sqrt{n}}{2}\right\}, \qquad \mathcal{E}_U := \left\{U \le \frac{\ell - 1}{2} - r - \frac{\sqrt{n}}{2}\right\}.$$
   Clearly $\mathcal{E}_V \cap \mathcal{E}_U \subseteq \{X \in A \text{ and } X + z \in A\}$, so $(1_A * 1_A)(z) \ge \Pr[\mathcal{E}_V] \cdot \Pr[\mathcal{E}_U]$.

   *Lower bound on $\Pr[\mathcal{E}_V]$:* If $m = 0$, $V = 0$ deterministically and $\Pr[\mathcal{E}_V] = 1 \ge \frac{1}{2}$. If $m \ge 1$, $\mathbb{E}[V] = m/2$ and $\operatorname{Var}(V) = m/4$; Chebyshev's inequality gives
   $$\Pr\left[\left|V - \frac{m}{2}\right| > \frac{\sqrt{n}}{2}\right] \le \Pr\left[\left|V - \frac{m}{2}\right| \ge \frac{\sqrt{n}}{2}\right] \le \frac{m/4}{n/4} = \frac{m}{n} \le \frac{1}{2},$$
   so $\Pr[\mathcal{E}_V] \ge \frac{1}{2}$.

   *Lower bound on $\Pr[\mathcal{E}_U]$:* Set $k_0 := \lfloor \ell/2 \rfloor$, $j_0 := r + \lceil \frac{\sqrt{n}}{2} \rceil + 1$, and $w := \lfloor \frac{\sqrt{\ell}}{2} \rfloor$. Since $\ell \le n$, we have $w \le \lfloor \frac{\sqrt{n}}{2} \rfloor$, so every integer $j \in \{j_0, j_0 + 1, \dots, j_0 + w - 1\}$ satisfies
   $$1 \;\le\; j \;\le\; j_0 + w - 1 \;\le\; j_{\max}(n, r) \;\le\; \frac{\lceil n/2 \rceil}{8} \;\le\; \frac{\ell}{8}$$
   and
   $$k_0 - j \;\le\; \frac{\ell}{2} - j_0 \;=\; \frac{\ell}{2} - r - \left\lceil \frac{\sqrt{n}}{2} \right\rceil - 1 \;<\; \frac{\ell - 1}{2} - r - \frac{\sqrt{n}}{2},$$
   so $\{U = k_0 - j\} \subseteq \mathcal{E}_U$ (and $k_0 - j \ge \frac{\ell - 1}{2} - \frac{\ell}{8} > 0$). For each such $j$, since $k_0 \ge \frac{\ell-1}{2}$ and $\ell - k_0 \le \frac{\ell+1}{2}$,
   $$\frac{\binom{\ell}{k_0 - j}}{\binom{\ell}{k_0}} = \prod_{i=0}^{j-1} \frac{k_0 - i}{\ell - k_0 + 1 + i} \ge \prod_{i=0}^{j-1} \frac{\ell - 1 - 2i}{\ell + 3 + 2i} = \prod_{i=0}^{j-1}\left(1 - \frac{4(i+1)}{\ell + 3 + 2i}\right) \ge \prod_{i=0}^{j-1}\left(1 - \frac{4(i+1)}{\ell}\right).$$
   For $0 \le i \le j - 1 < \ell/8$, we have $x_i := \frac{4(i+1)}{\ell} \in (0, 1/2]$. Applying Lemma 3.1(2) ($1 - x_i \ge 2^{-3 x_i}$) yields
   $$\frac{\binom{\ell}{k_0 - j}}{\binom{\ell}{k_0}} \;\ge\; 2^{-\frac{12}{\ell}\sum_{i=0}^{j-1}(i+1)} \;=\; 2^{-\frac{6 j(j+1)}{\ell}} \;\ge\; 2^{-\frac{6 j_{\max}(j_{\max}+1)}{\ell}}.$$
   Summing over the $w$ values $j \in \{j_0, \dots, j_0 + w - 1\}$ and applying Lemma 3.1(1) ($\binom{\ell}{k_0}2^{-\ell} \ge \frac{1}{2\sqrt{\ell}}$), together with $w = \lfloor \sqrt{\ell}/2 \rfloor \ge \frac{1}{4}\sqrt{\ell}$ (valid for all $\ell \ge 16$, since $\sqrt{\ell}/4 \ge 1$):
   $$\Pr[\mathcal{E}_U] \;\ge\; \sum_{j=j_0}^{j_0+w-1} \binom{\ell}{k_0 - j} 2^{-\ell} \;\ge\; \frac{w}{2\sqrt{\ell}} \cdot 2^{-\frac{6 j_{\max}(j_{\max}+1)}{\ell}} \;\ge\; \frac{1}{8} \cdot 2^{-\frac{6 j_{\max}(j_{\max}+1)}{\ell}}.$$
   Multiplying by $\Pr[\mathcal{E}_V] \ge \frac{1}{2}$ yields the claimed lower bound on $(1_A * 1_A)(z)$.

   *Specializations:*
   - For $r = \lfloor \frac{1}{2}\sqrt{n} \rfloor$ and $n \ge 10^4$: $j_{\max} \le \frac{3}{2}\sqrt{n} + 1 \le 1.51\sqrt{n}$, so $j_{\max} \le \frac{n}{16} \le \frac{\lceil n/2 \rceil}{8}$ and $6 j_{\max}(j_{\max}+1) \le 6 \cdot 1.51 \cdot 1.52\, n < 13.8\, n \le 28 \lceil n/2 \rceil \le 28 \ell$, giving $(1_A * 1_A)(z) \ge \frac{1}{16} 2^{-28} = 2^{-32}$.
   - For $r = \lfloor \frac{1}{2}\sqrt{n\log_2 n} \rfloor$ and $n \ge 2000$: since $\log_2 n > 10.96$, $\sqrt{n} < 0.303\sqrt{n\log_2 n}$, so $j_{\max} \le \frac{1}{2}\sqrt{n\log_2 n} + \sqrt{n} + 1 \le 0.81\sqrt{n\log_2 n}$. Check $j_{\max} \le \frac{n}{16}$ (at $n = 2000$, $0.81\sqrt{2000 \cdot 11} \approx 120.1 < 125 = 2000/16$, and $\sqrt{\log_2 n / n}$ decreases for $n \ge 3$), and $6 j_{\max}(j_{\max} + 1) \le 6 \cdot 0.81 \cdot 0.82\, n \log_2 n < 4 n \log_2 n \le 8 \ell \log_2 n < 13 \ell \log_2 n$, giving $(1_A * 1_A)(z) \ge \frac{1}{16} n^{-13}$.

3. Draw $L = (2n + 1)\lceil 1/c_0 \rceil$ shifts $s_1, \dots, s_L \in \mathbb{F}_2^n$ independently and uniformly at random. For any fixed $(x, y) \in \mathbb{F}_2^n \times \mathbb{F}_2^n$ with $z := x + y \in B(0, \lfloor n/2 \rfloor)$ and a single uniform $s \in \mathbb{F}_2^n$, the random vector $X := s + x$ is uniform in $\mathbb{F}_2^n$, so
   $$\Pr_s\bigl[(x, y) \in (s + A) \times (s + A)\bigr] = \Pr_X[X \in A \text{ and } X + z \in A] = (1_A * 1_A)(z) \ge c_0.$$
   By independence and Lemma 3.1(4), the probability that $(x, y)$ misses all $L$ translates is at most $(1 - c_0)^L \le 2^{-(2n + 1)}$. Union-bounding over all $\le 2^{2n}$ pairs $(x, y)$ with $\operatorname{wt}(x + y) \le \lfloor n/2 \rfloor$, the probability that any such pair is uncovered is at most $2^{2n} \cdot 2^{-(2n+1)} = \frac{1}{2} < 1$. Hence there exists a deterministic tuple $(s_1, \dots, s_L)$ covering all such pairs. Finally, $(s_\ell + A) + (s_\ell + A) = A + A \subseteq B(0, n - 2r)$ because $s_\ell + s_\ell = 0$ in $\mathbb{F}_2^n$. $\square$

---

### Lemma 3.3 (Iterative RREF Pivot-Elimination Lower Bound on $C_\oplus(f, 0^n)$)

Let $r, t, d, s, M$ be positive integers satisfying $u := d + s - 1 \le 2r - 1 < n$. Let $\{(I_j, p_j)\}_{j=1}^M$ be any collection of pairs with $I_j \in \binom{[n]}{t}$ and $p_j \in [n] \setminus I_j$, and define
$$E := \bigcup_{j=1}^M H_{I_j, p_j}, \qquad S := B(0, n - 2r) \cup E, \qquad f := \mathbf{1}_S.$$
If $C_\oplus(f, 0^n) \le d$, then there exist a $u$-element subset $U \in \binom{[n]}{u}$ and an $s$-element subset of indices $J \in \binom{[M]}{s}$ such that $I_j \subseteq U$ for every $j \in J$.

**Proof.**
Since $0^n \in B(0, n - 2r) \subseteq S$ (as $2r \le n$, so $n - 2r \ge 0$), the assumption $C_\oplus(f, 0^n) \le d$ gives a linear subspace $W_0 \le \mathbb{F}_2^n$ of codimension $d_0 \le d$ such that $W_0 \subseteq S$. By passing to an arbitrary linear subspace of $W_0$ of codimension $d$ if $d_0 < d$, we may assume $\operatorname{codim}(W_0) = d$, i.e., $\dim(W_0) = n - d$.

We construct recursively for $m = 0, 1, \dots, s$:
- a chain of linear subspaces $W_0 \supset W_1 \supset \dots \supset W_s$ with $\operatorname{codim}(W_m) = d + m$,
- nested pivot sets $P_0 \supset P_1 \supset \dots \supset P_s$ with $|P_m| = n - (d + m)$ and complementary non-pivot sets $F_m := [n] \setminus P_m$ ($F_0 \subset F_1 \subset \dots \subset F_s$, $|F_m| = d + m$) such that the coordinate projection $\pi_{P_m} : W_m \to \mathbb{F}_2^{P_m}$ is a bijection (equivalently, $W_m$ has a unique reduced-row-echelon basis $\{r^{(m)}_q : q \in P_m\}$ satisfying $(r^{(m)}_q)_{q'} = \delta_{q, q'}$ for all $q, q' \in P_m$), and
- for $m \ge 1$, indices $j_1, \dots, j_m \in [M]$ such that:
  - **(I1)** $I_{j_a} \subseteq F_{a - 1}$ for every $1 \le a \le m$,
  - **(I2)** $u_{p_{j_a}} = 0$ for every $u \in W_m$ and every $1 \le a \le m$, and
  - **(I3)** $p_{j_1}, \dots, p_{j_m}$ (and hence $j_1, \dots, j_m$) are pairwise distinct.

*Base case ($m = 0$):* Put any basis of $W_0$ in reduced row echelon form over $\mathbb{F}_2$; its $n - d$ pivot columns form $P_0$, giving $F_0 = [n] \setminus P_0$ of size $d$ and the unique RREF basis $\{r^{(0)}_q : q \in P_0\}$. Conditions (I1)–(I3) hold vacuously.

*Inductive step ($m \to m + 1$, for $0 \le m \le s - 1$):*
1. Define $u_m := \sum_{q \in P_m} r^{(m)}_q \in W_m$. By the RREF property, $(u_m)_{q'} = 1$ for every $q' \in P_m$, so its zero set satisfies $Z(u_m) \subseteq [n] \setminus P_m = F_m$. Hence
   $$\operatorname{wt}(u_m) = n - |Z(u_m)| \ge n - |F_m| = n - (d + m) \ge n - (d + s - 1) = n - u \ge n - (2r - 1) > n - 2r,$$
   so $u_m \notin B(0, n - 2r)$.
2. Since $u_m \in W_m \subseteq W_0 \subseteq S = B(0, n - 2r) \cup E$, we must have $u_m \in E$. Pick an index $j_{m+1} \in [M]$ such that $u_m \in H_{I_{j_{m+1}}, p_{j_{m+1}}}$. By definition of $H_{I, p}$:
   - $I_{j_{m+1}} \subseteq Z(u_m) \subseteq F_m$ (establishing (I1) for $a = m + 1$), and
   - $(u_m)_{p_{j_{m+1}}} = 1$.
3. By (I2) at step $m$, for every $1 \le a \le m$ we have $(u_m)_{p_{j_a}} = 0 \neq 1 = (u_m)_{p_{j_{m+1}}}$, so $p_{j_{m+1}} \notin \{p_{j_1}, \dots, p_{j_m}\}$, establishing (I3) for $m + 1$ (and in particular $j_{m+1} \notin \{j_1, \dots, j_m\}$).
4. Set $p := p_{j_{m+1}}$ and define $W_{m+1} := \{u \in W_m : u_p = 0\}$. Because the linear functional $u \mapsto u_p$ evaluates to $1$ on $u_m \in W_m$, it is not identically zero on $W_m$, so $\operatorname{codim}(W_{m+1}) = \operatorname{codim}(W_m) + 1 = d + m + 1$, and (I2) holds for $m + 1$.
5. Because $u \mapsto u_p$ is nonzero on $W_m = \operatorname{span}\{r^{(m)}_q : q \in P_m\}$, there exists $q^* \in P_m$ with $(r^{(m)}_{q^*})_p = 1$. Define $P_{m+1} := P_m \setminus \{q^*\}$ (so $F_{m+1} = F_m \cup \{q^*\}$ has size $d + m + 1$) and, for each $q \in P_{m+1}$,
   $$r^{(m+1)}_q := r^{(m)}_q + (r^{(m)}_q)_p \cdot r^{(m)}_{q^*}.$$
   Then $(r^{(m+1)}_q)_p = (r^{(m)}_q)_p + (r^{(m)}_q)_p \cdot 1 = 0$, so $r^{(m+1)}_q \in W_{m+1}$; and for all $q, q' \in P_{m+1}$ (since $q' \neq q^*$),
   $$(r^{(m+1)}_q)_{q'} = (r^{(m)}_q)_{q'} + (r^{(m)}_q)_p (r^{(m)}_{q^*})_{q'} = \delta_{q, q'} + 0 = \delta_{q, q'}.$$
   Hence $\{r^{(m+1)}_q : q \in P_{m+1}\}$ is a basis of $W_{m+1}$ witnessing that $\pi_{P_{m+1}} : W_{m+1} \to \mathbb{F}_2^{P_{m+1}}$ is a bijection.

After completing $s$ steps, set $U := F_{s-1} \in \binom{[n]}{u}$ (where $|U| = d + s - 1 = u$) and $J := \{j_1, \dots, j_s\} \in \binom{[M]}{s}$ (of size $s$ by (I3)). By (I1) and the nesting $F_0 \subset F_1 \subset \dots \subset F_{s-1} = U$, we have $I_{j_a} \subseteq F_{a-1} \subseteq U$ for all $1 \le a \le s$. $\square$

---

### Lemma 3.4 (Unified Probabilistic Existence and Rectangle Cover Lemma)

Let $n \ge 64$, and let $r, t, d, s$ be positive integers such that $s \ge 2$, $1 \le t \le u := d + s - 1 \le 2r - 1 < n$, and $j_{\max}(n, r) \le \frac{\lceil n/2 \rceil}{8}$. Define:
$$p_{\mathrm{cov}} := \frac{\binom{2r}{t}}{2\binom{n}{t}}, \qquad k_{\mathrm{block}} := \left\lceil \frac{1}{p_{\mathrm{cov}}} \right\rceil, \qquad M := (n + 2) k_{\mathrm{block}}, \qquad q := \frac{\binom{u}{t}}{\binom{n}{t}}.$$
Suppose that
$$\left(\frac{3n}{u}\right)^{u/s} \cdot \frac{3 M q}{s} \;<\; \frac{1}{2}. \tag{4}$$
Then there exists a total Boolean function $f : \mathbb{F}_2^n \to \{0,1\}$ of the form (3) such that:
1. $C^1_\oplus(f) \ge C_\oplus(f, 0^n) \ge d + 1$, and
2. for any constant $c_0 > 0$ satisfying $(1_A * 1_A)(z) \ge c_0$ for all $z \in B(0, \lfloor n/2 \rfloor)$ (where $A = B(0, \lfloor n/2 \rfloor - r)$), setting $L := (2n + 1)\lceil 1/c_0 \rceil$, the XOR-lift $F(x, y) = f(x + y)$ satisfies
   $$C^1(F) \;\le\; L + M \cdot 2^{t+1}, \qquad N^1(F) \;\le\; \lceil \log_2(L + M \cdot 2^{t+1} + 1) \rceil + 1.$$

**Proof.**
Draw $(I_1, p_1), \dots, (I_M, p_M)$ independently and uniformly at random from $\Omega := \{(I, p) : I \in \binom{[n]}{t},\ p \in [n] \setminus I\}$, and set $E := \bigcup_{j=1}^M H_{I_j, p_j}$. Consider two bad events:

- **Event $\mathcal{B}_1$ (Outer-shell covering failure):** There exists $z \in \mathbb{F}_2^n$ with $\lfloor n/2 \rfloor < \operatorname{wt}(z) \le n - 2r$ such that $z \notin E$.
  Fix any such $z$. Then $|Z(z)| = n - \operatorname{wt}(z) \ge 2r$ and $|O(z)| = \operatorname{wt}(z) \ge \lfloor n/2 \rfloor + 1 > \frac{n}{2}$. For a single uniform $(I, p) \in \Omega$, whenever $I \subseteq Z(z)$ we have $O(z) \subseteq [n] \setminus I$, so
  $$\Pr[z \in H_{I, p}] = \Pr[I \subseteq Z(z)] \cdot \Pr[p \in O(z) \mid I \subseteq Z(z)] = \frac{\binom{|Z(z)|}{t}}{\binom{n}{t}} \cdot \frac{|O(z)|}{n - t} > \frac{\binom{2r}{t}}{\binom{n}{t}} \cdot \frac{n/2}{n} = p_{\mathrm{cov}}.$$
  By independence and Lemma 3.1(4) with $m = n + 2$, $\Pr[z \notin E] \le (1 - p_{\mathrm{cov}})^M \le 2^{-(n+2)}$. Since there are at most $2^n$ vectors $z \in \mathbb{F}_2^n$, the union bound yields $\Pr[\mathcal{B}_1] \le 2^n \cdot 2^{-(n+2)} = \frac{1}{4}$.

- **Event $\mathcal{B}_2$ (Subspace-clustering failure):** There exist $U \in \binom{[n]}{u}$ and $J \in \binom{[M]}{s}$ such that $I_j \subseteq U$ for all $j \in J$.
  For fixed $U \in \binom{[n]}{u}$ and $J \in \binom{[M]}{s}$, by independence $\Pr[\forall j \in J,\ I_j \subseteq U] = q^s$. Union-bounding over all pairs $(U, J)$ and applying Lemma 3.1(3) (noting $s \le u < n < M$) and equation (4) (with $s \ge 2$):
  $$\Pr[\mathcal{B}_2] \;\le\; \binom{n}{u} \binom{M}{s} q^s \;\le\; \left(\frac{3n}{u}\right)^u \left(\frac{3 M q}{s}\right)^s = \left[\left(\frac{3n}{u}\right)^{u/s} \cdot \frac{3 M q}{s}\right]^s < \left(\frac{1}{2}\right)^s \le \frac{1}{4}.$$

Therefore $\Pr[\mathcal{B}_1 \cup \mathcal{B}_2] \le \frac{1}{4} + \frac{1}{4} = \frac{1}{2} < 1$, so there exists a deterministic choice of $\{(I_j, p_j)\}_{j=1}^M$ avoiding both $\mathcal{B}_1$ and $\mathcal{B}_2$. Let $S := B(0, n - 2r) \cup E$ and $f := \mathbf{1}_S$.

1. **Lower bound on $C^1_\oplus(f)$:** Since $\mathcal{B}_2$ does not occur, the contrapositive of Lemma 3.3 yields $C_\oplus(f, 0^n) \ge d + 1$, hence $C^1_\oplus(f) \ge C_\oplus(f, 0^n) \ge d + 1$.
2. **Upper bound on $C^1(F)$ and $N^1(F)$:** Construct the family $\mathcal{R} = \mathcal{R}_A \cup \mathcal{R}_E$ of $L + M \cdot 2^{t+1}$ combinatorial rectangles as follows:
   - $\mathcal{R}_A := \{(s_\ell + A) \times (s_\ell + A) : 1 \le \ell \le L\}$, where $s_1, \dots, s_L$ are the $L$ shifts guaranteed by Lemma 3.2(3).
   - $\mathcal{R}_E := \{A_{j, v} \times B_{j, v} : 1 \le j \le M,\ v \in \{0,1\}^{I_j \cup \{p_j\}}\}$, where
     $$A_{j, v} := \{x \in \mathbb{F}_2^n : x|_{I_j \cup \{p_j\}} = v\}, \qquad B_{j, v} := \{y \in \mathbb{F}_2^n : y|_{I_j} = v|_{I_j},\ y_{p_j} = 1 - v_{p_j}\}.$$

   *Soundness ($\bigcup \mathcal{R} \subseteq F^{-1}(1)$):*
   - For $(x, y) \in (s_\ell + A) \times (s_\ell + A)$, Lemma 3.2(1) gives $x + y \in A + A \subseteq B(0, n - 2r) \subseteq S$, so $F(x, y) = 1$.
   - For $(x, y) \in A_{j, v} \times B_{j, v}$, $(x + y)|_{I_j} = 0^t$ and $(x + y)_{p_j} = 1$, so $x + y \in H_{I_j, p_j} \subseteq E \subseteq S$, hence $F(x, y) = 1$.

   *Completeness ($F^{-1}(1) \subseteq \bigcup \mathcal{R}$):* Fix any $(x, y) \in F^{-1}(1)$ and set $z := x + y \in S = B(0, n - 2r) \cup E$. Partition into all three weight regions:
   - *Region 1 ($\operatorname{wt}(z) \le \lfloor n/2 \rfloor$):* By Lemma 3.2(3), $(x, y) \in (s_\ell + A) \times (s_\ell + A) \in \mathcal{R}_A$ for some $\ell \in [L]$.
   - *Region 2 ($\lfloor n/2 \rfloor < \operatorname{wt}(z) \le n - 2r$):* Since $\mathcal{B}_1$ does not occur, $z \in E$.
   - *Region 3 ($\operatorname{wt}(z) > n - 2r$):* Since $z \in S = B(0, n - 2r) \cup E$ and $z \notin B(0, n - 2r)$, we necessarily have $z \in E$.

   In both Regions 2 and 3, $z \in H_{I_j, p_j}$ for some $j \in [M]$. Letting $v := x|_{I_j \cup \{p_j\}}$, we have $x \in A_{j, v}$, $y|_{I_j} = (x + z)|_{I_j} = v|_{I_j}$, and $y_{p_j} = x_{p_j} + z_{p_j} = v_{p_j} + 1 = 1 - v_{p_j}$, so $(x, y) \in A_{j, v} \times B_{j, v} \in \mathcal{R}_E$.

   Thus $C^1(F) \le |\mathcal{R}| \le L + M \cdot 2^{t+1}$, and (1) gives $N^1(F) \le \lceil \log_2(L + M \cdot 2^{t+1} + 1) \rceil + 1$. $\square$

---

## 4. Proofs of Theorems 1, 2, Corollary 1, and Theorem 3

### Proof of Theorem 1

Fix $\alpha \in (0, 1/2)$ and an integer $t > \frac{9(1-\alpha)}{2(1-2\alpha)}$. Note that since $\alpha \in (0, 1/2)$, $\frac{9(1-\alpha)}{2(1-2\alpha)} > \frac{9}{2}$, so $t \ge 5$. For $n \ge \max(10^4, 4(t+2)^2)$ large enough that $t \le u := \lfloor n^\alpha \rfloor \le 2r - 1$ (where $r := \lfloor \frac{1}{2}\sqrt{n} \rfloor$), set
$$d := \left\lfloor \frac{u}{5} \right\rfloor, \qquad s := u - d + 1.$$
Note that $d + s - 1 = u$, $s \ge \frac{4}{5} u$ (so $u/s \le \frac{5}{4}$), and for $n \ge \max(10^4, 4(t+2)^2)$ we have $2r \ge \sqrt{n} - 2 \ge \frac{1}{2}\sqrt{n}$ and $2r - t \ge \sqrt{n} - (t + 2) \ge \frac{1}{2}\sqrt{n}$.

*Checking (4) of Lemma 3.4:* Since $2\binom{n}{t}/\binom{2r}{t} \ge 2$, we have $k_{\mathrm{block}} = \lceil 2\binom{n}{t}/\binom{2r}{t} \rceil \le 3\binom{n}{t}/\binom{2r}{t}$. Using $n + 2 \le \frac{4}{3} n$ and the exact inequality $\frac{\binom{u}{t}}{\binom{2r}{t}} = \prod_{i=0}^{t-1}\frac{u-i}{2r-i} \le \left(\frac{u}{2r}\right)^t$ (valid since $t \le u \le 2r$):
$$M q = (n + 2) k_{\mathrm{block}} \frac{\binom{u}{t}}{\binom{n}{t}} \le 3(n + 2)\frac{\binom{u}{t}}{\binom{2r}{t}} \le 4n \left(\frac{u}{2r}\right)^t \le 4n \left(2 n^{\alpha - 1/2}\right)^t.$$
Since $u \ge \frac{1}{2} n^\alpha$ (for $n^\alpha \ge 2$), $s \ge \frac{4}{5} u \ge \frac{2}{5} n^\alpha$, and $u/s \le \frac{5}{4}$, the left-hand side of (4) is bounded by
$$\left(\frac{3n}{u}\right)^{u/s} \cdot \frac{3 M q}{s} \;\le\; \left(6 n^{1 - \alpha}\right)^{5/4} \cdot \frac{12 n}{\frac{2}{5} n^\alpha} \cdot 2^t n^{-t(\frac{1}{2} - \alpha)} \;=\; \left(30 \cdot 6^{5/4} \cdot 2^t\right) \cdot n^{\frac{9}{4}(1 - \alpha) - t(\frac{1}{2} - \alpha)}.$$
By our choice $t > \frac{9(1-\alpha)}{2(1-2\alpha)}$, the exponent $\delta := t(\frac{1}{2} - \alpha) - \frac{9}{4}(1-\alpha)$ is strictly positive. Hence there exists $n_0(\alpha, t) \ge \max(10^4, 4(t+2)^2)$ such that for all $n \ge n_0(\alpha, t)$, $s \ge 2$, $t \le u \le 2r - 1$, and the right-hand side is strictly less than $\frac{1}{2}$.

*Communication upper bound:* By Lemma 3.2(2), $(1_A * 1_A)(z) \ge 2^{-32}$ for all $z \in B(0, \lfloor n/2 \rfloor)$ (since $n \ge 10^4$), so $L = (2n+1) 2^{32} \le 3 \cdot 2^{32} n$. Meanwhile, since $2r \le \sqrt{n}$, $\binom{n}{t}/\binom{2r}{t} \ge (n/(2r))^t \ge n^{t/2}$, so for $t \ge 5$ and $n \ge 10^4$:
$$M \cdot 2^{t+1} \ge 4 n \cdot 2^t \cdot n^{t/2} \ge 128 \cdot 10^{10} n > 3 \cdot 2^{32} n \ge L.$$
On the other hand, since $2r - t \ge \frac{1}{2}\sqrt{n}$, $\binom{n}{t}/\binom{2r}{t} \le \left(\frac{n}{2r-t}\right)^t \le 2^t n^{t/2}$, giving $k_{\mathrm{block}} \le 3 \cdot 2^t n^{t/2}$, $M = (n+2) k_{\mathrm{block}} \le 4 \cdot 2^t n^{1+t/2}$, and $M \cdot 2^{t+1} \le 8 \cdot 4^t n^{1+t/2}$. Thus
$$C^1(F_n) + 1 \;\le\; L + M \cdot 2^{t+1} + 1 \;\le\; 2 M \cdot 2^{t+1} + 1 \;\le\; 17 \cdot 4^t n^{1 + t/2} \;<\; 2^{2t + 5} n^{1 + t/2}.$$
By Lemma 3.4,
$$N^1(F_n) \;\le\; \lceil \log_2(C^1(F_n) + 1) \rceil + 1 \;\le\; \left(\frac{t}{2} + 1\right)\log_2 n + 2t + 7,$$
while $C^1_\oplus(f_n) \ge d + 1 = \lfloor \lfloor n^\alpha \rfloor / 5 \rfloor + 1 = \Omega(n^\alpha)$.

*Explicit specializations:* At $\alpha = 1/4$, $\frac{9(3/4)}{2(1/2)} = 6.75 < 7$, so both $t = 8$ ($N^1(F_n) \le 5\log_2 n + 23$) and $t = 7$ ($N^1(F_n) \le \frac{9}{2}\log_2 n + 21$) are valid. Writing $k := N^1(F_n)$, for $t = 8$ we have $n \ge 2^{(k - 23)/5}$, so $C^1_\oplus(f_n) \ge \frac{1}{5} n^{1/4} - 1 = \Omega(2^{k/20})$; for $t = 7$, $C^1_\oplus(f_n) = \Omega(2^{k/18})$. The concrete finite-$n$ inequalities in Theorem 1(1)–(2) are certified in exact rational arithmetic by `verify.py` (Suite 4). $\square$

### Proof of Corollary 1

Immediate from (2) and Theorem 1: for the functions $f_n$ of Theorem 1, $k_{\mathrm{diag}}(f_n) \le \log_2 \operatorname{cov}^*_1(F_n) \le \log_2 C^1(F_n) \le N^1(F_n) = O_\alpha(\log n)$ while $C^1_\oplus(f_n) = \Omega(n^\alpha)$. $\square$

### Proof of Theorem 2

For $n \ge 2000$, set
$$r := \left\lfloor \frac{1}{2}\sqrt{n \log_2 n} \right\rfloor, \qquad t := \lceil 6 \log_2 n \rceil, \qquad d := \left\lfloor \frac{r}{2} \right\rfloor, \qquad s := r, \qquad u := d + s - 1.$$
Check the hypotheses of Lemma 3.4: since $\sqrt{n} / \sqrt{\log_2 n}$ is strictly increasing for $n \ge 3$ and at $n = 2000$ we have $r = 74 > 66 = t$ and $\frac{1}{2}\sqrt{2000} - 6\sqrt{\log_2 2000} > 2.49$, every $n \ge 2000$ satisfies
$$r - t \;\ge\; \sqrt{\log_2 n}\!\left(\frac{1}{2}\sqrt{n} - 6\sqrt{\log_2 n}\right) - 2 \;>\; 0,$$
whence $1 \le t < r \le u \le \lfloor \frac{3}{2} r \rfloor \le 2r - 1$ (with $r \ge 74$ and $s = r \ge 2$), $u/s \le \frac{3}{2}$, and by Lemma 3.2(2) we have $j_{\max}(n, r) \le \frac{\lceil n/2 \rceil}{8}$ and $(1_A * 1_A)(z) \ge \frac{1}{16} n^{-13}$ for all $z \in B(0, \lfloor n/2 \rfloor)$.

*Checking (4):* Since $u \le \frac{3}{2} r$, we have $\frac{u}{2r} \le \frac{3}{4}$ and hence $M q \le 4n (3/4)^t$. Since $4^5 = 1024 > 972 = 4 \cdot 3^5$, we have $(3/4)^5 < 2^{-2}$, so for all $t \ge 6 \log_2 n$:
$$\left(\frac{3}{4}\right)^t \;\le\; \left(\frac{3}{4}\right)^{5 \cdot (t/5)} \;<\; 2^{-2t/5} \;\le\; 2^{-\frac{12}{5}\log_2 n} \;=\; n^{-12/5}.$$
Also $r \ge \frac{1}{4}\sqrt{n\log_2 n} \ge \frac{1}{4}\sqrt{n}$ (as $n \ge 2000$), so $\frac{n}{r} \le 4\sqrt{n}$ and $u \ge r$. Hence
$$\left(\frac{3n}{u}\right)^{u/s} \cdot \frac{3 M q}{s} \;\le\; \left(\frac{3n}{r}\right)^{3/2} \cdot \frac{12 n}{r} \cdot \left(\frac{3}{4}\right)^t \;<\; 12 \cdot 3^{3/2} \cdot (4\sqrt{n})^{5/2} \cdot n^{-12/5} \;=\; 384 \cdot 3^{3/2} \cdot n^{5/4 - 12/5}.$$
Since $\frac{5}{4} - \frac{12}{5} = -\frac{23}{20} < -1$ and $384 \cdot 3^{3/2} < 2000$, for all $n \ge 2000$ the right-hand side is $< 2000 \cdot 2000^{-23/20} = 2000^{-3/20} < \frac{1}{2}$ (in fact $< 0.32$), so (4) holds for all $n \ge 2000$.

*Communication upper bound:* By Lemma 3.2(2), $L = (2n+1)\lceil 16 n^{13} \rceil \le 33 n^{14} = 2^{O(\log n)}$. For $M \cdot 2^{t+1}$, since $t < r$ and $\log_2 2000 > 10.96 > 4$, we have $2r - t > r \ge \frac{1}{4}\sqrt{n\log_2 n} > \frac{1}{2}\sqrt{n}$ for all $n \ge 2000$, giving $M \le 4n \left(\frac{n}{2r-t}\right)^t \le 4n (2\sqrt{n})^t$, so
$$M \cdot 2^{t+1} \;\le\; 8n \cdot (4\sqrt{n})^t \;=\; 8n \cdot 2^{t(\frac{1}{2}\log_2 n + 2)} \;\le\; 2^{3\log_2^2 n + O(\log n)}.$$
Since $L = 2^{O(\log n)}$ is dominated by $M \cdot 2^{t+1}$, Lemma 3.4 gives $N^1(F_n) \le 3 \log_2^2 n + O(\log n)$ and $C^1_\oplus(f_n) \ge \lfloor r/2 \rfloor + 1 = \Omega(\sqrt{n \log n})$. (The concrete finite-$n$ certificates at $n = 2^{26}$ and $n = 2^{30}$ are verified in exact rational arithmetic in `verify.py`, Suite 5.) $\square$

### Proof of Theorem 3

Let $f : \mathbb{F}_2^n \to \{0,1\}$ be non-identically-zero, $S := f^{-1}(1) \neq \emptyset$, and $K := C^1(F) \ge 1$. Let $F^{-1}(1) = \bigcup_{i=1}^K (A_i \times B_i)$ be an optimal cover by $K$ monochromatic $1$-rectangles.

1. **First inequality ($C^1_\oplus(f) \le \operatorname{codim}(\operatorname{Stab}(S))$):** The stabilizer $P := \operatorname{Stab}(S) = \{p \in \mathbb{F}_2^n : S + p = S\}$ is a linear subspace of $\mathbb{F}_2^n$ (clearly $0 \in P$, and if $S + p_1 = S$ and $S + p_2 = S$, then $S + (p_1 + p_2) = (S + p_1) + p_2 = S$). For every $z \in S$ and every $p \in P$, we have $z + p \in S + p = S$, so the affine subspace $z + P$ lies inside $S$. Hence $C_\oplus(f, z) \le \operatorname{codim}(P)$ for all $z \in S$, giving $C^1_\oplus(f) \le \operatorname{codim}(P)$.

2. **Second inequality ($\operatorname{codim}(P) \le K - 1$):** For each $x \in \mathbb{F}_2^n$, define its $K$-bit membership profile
   $$a(x) := \bigl(\mathbf{1}[x \in A_1],\, \dots,\, \mathbf{1}[x \in A_K]\bigr) \in \{0,1\}^K.$$
   - *Nonzero profiles:* Because $S \neq \emptyset$, pick any $z_0 \in S$. For every $x \in \mathbb{F}_2^n$, the pair $(x, x + z_0)$ satisfies $F(x, x + z_0) = f(z_0) = 1$, so $(x, x + z_0) \in A_i \times B_i$ for some $i \in [K]$; thus $a(x) \neq 0^K$.
   - *Injectivity on cosets of $P$:* Suppose $a(x_1) = a(x_2)$. Then for every $y \in \mathbb{F}_2^n$,
     $$x_1 + y \in S \iff \exists i \in [K]\ (x_1 \in A_i \text{ and } y \in B_i) \iff \exists i \in [K]\ (x_2 \in A_i \text{ and } y \in B_i) \iff x_2 + y \in S.$$
     Writing $z := x_1 + y$ (so $x_2 + y = z + (x_1 + x_2)$), as $y$ ranges over $\mathbb{F}_2^n$ so does $z$, whence $S + (x_1 + x_2) = S$, i.e. $x_1 + x_2 \in P$. Equivalently, distinct cosets of $P$ in $\mathbb{F}_2^n / P$ have pairwise disjoint nonempty images under $a$ in $\{0,1\}^K \setminus \{0^K\}$ (picking one representative per coset gives an injection $\mathbb{F}_2^n / P \hookrightarrow \{0,1\}^K \setminus \{0^K\}$).

   Therefore
   $$2^{\operatorname{codim}(P)} \;=\; |\mathbb{F}_2^n / P| \;\le\; |\{0,1\}^K \setminus \{0^K\}| \;=\; 2^K - 1.$$
   Since $2^{\operatorname{codim}(P)}$ is a power of $2$ and $2^K - 1 < 2^K$, we must have $2^{\operatorname{codim}(P)} \le 2^{K - 1}$, i.e., $\operatorname{codim}(P) \le K - 1 = C^1(F) - 1$.

3. **Final inequalities and boundary cases:** By (1), $C^1(F) \le 2^{N^1(F)}$, so $C^1(F) - 1 \le 2^{N^1(F)} - 1 < 2^{N^1(F)}$. When $f \equiv 1$ ($S = \mathbb{F}_2^n$), $P = \mathbb{F}_2^n$, $\operatorname{codim}(P) = 0$, $C^1(F) = 1$, and $N^1(F) = 0$ (or $1$ if an output bit is sent), so $0 = C^1_\oplus(1) = \operatorname{codim}(P) = C^1(F) - 1 \le 2^{N^1(F)} - 1 < 2^{N^1(F)}$ holds (with equality up to $2^{N^1(F)} - 1$ when $N^1(1) = 0$, and strict inequality $0 < 1$ in the final step). (When $f \equiv 0$, $C^1_\oplus(f)$ is undefined per Zhang–Shi Definition 2.1.) $\square$

---

## 5. Context, Literature Comparison, and Scope Boundary

- **Consistency with Deterministic XOR Lifting (Hatami–Hosseini–Lovett 2018):** Hatami, Hosseini, and Lovett (`ECCC TR16-044`, 2016 / *SIAM J. Comput.* **47**(1):208–217, 2018, `DOI:10.1137/17M1136869`) proved that deterministic parity decision tree depth and deterministic XOR communication complexity are polynomially equivalent: $D_\oplus(f) = O(\mathrm{DC}(F)^6)$. Combining this with Aho–Ullman–Yannakakis ($\mathrm{DC}(F) = O(N^0(F) N^1(F))$) yields $C^1_\oplus(f) \le D_\oplus(f) = O((N^0(F) N^1(F))^6)$. Theorem 1 shows that the **two-sided** hypothesis (control of *both* $N^0(F)$ and $N^1(F)$) is indispensable: on our counterexample $f_n$, $f_n^{-1}(0) = B(1^n, 2r - 1) \setminus E$ is exponentially sparse in $\mathbb{F}_2^n$, so $N^0(F_n)$ is large ($C^0_\oplus(f_n) = \Omega(n)$), while $N^1(F_n) = O(\log n)$ and $C^1_\oplus(f_n) = \Omega(n^{1/2 - \varepsilon})$. In particular, the route suggested by Zhang and Shi (Section 5, L581–582) — deducing $\mathrm{DC}(F) = \operatorname{poly}(D_\oplus(f))$ via a one-sided bound $N^1(F) = \Omega(C^1_\oplus(f))$ — is unconditionally impossible, explaining conceptually why Hatami–Hosseini–Lovett had to exploit the global structure of a *partition* of $\mathbb{F}_2^n \times \mathbb{F}_2^n$ (both $0$- and $1$-rectangles, together with Sanders 2012 and Tsang–Wong–Xie–Zhang 2013) rather than a one-sided rectangle cover.
- **Additive Combinatorics Perspective:** Theorem 1 and Corollary 1 also show that even if every $z \in S \subseteq \mathbb{F}_2^n$ satisfies $z + C_z + C_z \subseteq S$ for a set $C_z$ of density $n^{-O(1)}$ (and even if $S$ admits a $1$-rectangle cover of size $n^{O(1)}$), $S$ need not contain an affine subspace through $0^n$ of codimension $o(n^{1/2 - \varepsilon})$. This contrasts sharply with the $4$-party XOR setting of Yao (*Chic. J. Theoret. Comput. Sci.* 2016, Art. 12), where Sanders' Bogolyubov–Ruzsa lemma (`San12`) applied to a single $4$-cylinder $A_1 \times A_2 \times A_3 \times A_4$ immediately yields $C^1_\oplus(f) = O(N^1(F_4)^4)$.
- **Explicit Scope Boundary:**
  1. Zhang–Shi **Conjecture 2** (`parity-complexity-tcs__1_.tex` L601–605, `\label{conj:fd}`: polynomial equivalence of $D_\oplus(f), C_\oplus(f)$ with $\log \|\hat f\|_0$, which would imply the Log-Rank Conjecture for XOR functions) is a separate open problem and is **not** affected by this disproof of Conjecture 1.
  2. Determining the exact supremum $c^* := \sup_{n, f} \frac{\log_2 C^1_\oplus(f)}{N^1(F)} \in [\frac{1}{18}, 1]$ (note that optimizing $\alpha \approx 0.317$ and small $\beta := d / u$, set to $1/5$ in Theorem 1, yields $c^* \ge \frac{2}{33} > \frac{1}{18}$) and constructing a fully explicit (derandomized) family achieving $C^1_\oplus(f_n) = 2^{\Omega(N^1(F_n))}$ remain natural follow-up questions.

---

## 6. Independent Computational Verification

The companion pure-stdlib Python script `verify.py` (exact `int`/`Fraction` arithmetic only, AST-audited for zero `float`/`complex`/`ast.Div`/negative exponents/`random`) independently verifies:

1. **Suite 1:** All elementary inequalities of Lemma 3.1 (central binomial bound for $\ell \in [1, 400]$, $1 - x \ge 2^{-3x}$ on a rational grid in $[0, 1/2]$, $k! > (k/3)^k$ for $k \in [1, 200]$, $(4/3)^5 > 4$, and exact binomial ratios in Lemma 3.2 for $\ell \in \{32, 64, 100, 150, 200\}$).
2. **Suite 2:** Exact Hamming-ball convolution $(1_A * 1_A)(z)$ cross-checked against brute-force enumeration on $\mathbb{F}_2^{10}$, exact Chebyshev tail verification for $n \in \{16, 32, 64, 100\}$, exact verification of Lemma 3.2 lower bounds on $n \in \{64, 100, 200\}$, and exact universal exponent check $6 j_{\max}(j_{\max}+1) \le 28 \lceil n/2 \rceil$ up to $n = 10^{20}$.
3. **Suite 3:** Step-by-step exact verification of the RREF pivot-elimination construction (Lemma 3.3) on concrete subspaces over $\mathbb{F}_2^{12}$ (testing both pivot and non-pivot choices of $p$), plus exhaustive subspace verification over all codimension-$2$ subspaces of $\mathbb{F}_2^6$.
4. **Suite 4:** Exact integer/rational finite-$n$ existence certificates for Theorem 1: $t = 8$ at $n = 10^{14}$ ($N^1 \le 244$ vs. $C^1_\oplus \ge 633$), $n = 10^{16}$ ($N^1 \le 277$ vs. $C^1_\oplus \ge 2001$), $n = 10^{20}$ ($N^1 \le 344$ vs. $C^1_\oplus \ge 20{,}001$); and $t = 7$ at $n = 10^{72}$ ($N^1 \le 1087$ vs. $C^1_\oplus \ge 2 \cdot 10^{17} + 1$).
5. **Suite 5:** Exact integer/rational finite-$n$ existence certificates for Theorem 2: $r = \lfloor \frac{1}{2}\sqrt{n} \rfloor$ at $n = 2^{28}$ ($N^1 \le 2132$ vs. $C^1_\oplus \ge 4097$) and $n = 2^{32}$ ($N^1 \le 2756$ vs. $C^1_\oplus \ge 16{,}385$); and $r = \lfloor \frac{1}{2}\sqrt{n \log_2 n} \rfloor$ at $n = 2^{26}$ ($N^1 \le 1847$ vs. $C^1_\oplus \ge 10{,}443$) and $n = 2^{30}$ ($N^1 \le 2472$ vs. $C^1_\oplus \ge 44{,}870$).
6. **Suite 6:** Exhaustive verification of Theorem 3 ($C^1_\oplus(f) \le \operatorname{codim}(\operatorname{Stab}(S)) \le C^1(F) - 1$) across all $255$ non-zero Boolean functions on $\mathbb{F}_2^3$ (explicitly checking $f \equiv 1$, $\mathrm{AND}_3$, and $\mathrm{OR}_3$ where $C^1(\mathrm{NEQ}_3) = 5$).
7. **Suite 7:** Self-AST purity audit.

Executed via `.venv/bin/python -B -W error -u targets/zhang-1004.0436-xor-n1-parity-cert/verify.py`: exit code `0`, `ALL 7 VERIFICATION SUITES PASSED: PASS`.
