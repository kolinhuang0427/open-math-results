# Non-Constructive Best-Case Equipartition Separation of the $k$-Party NOF Hierarchy Beyond $k = O(\log n)$

## Problem Statement and Model

In Thomas P. Hayes, *Separating the $k$-party communication complexity hierarchy: an application of the Zarankiewicz problem*, *Discrete Mathematics and Theoretical Computer Science* (*DMTCS*) vol. **13:4**, 2011, pp. 15–22 (Section 3, p. 21), the author asks:

> For the question of separating the $k$-party communication hierarchy, we do not even know of a non-constructive proof that the $k$-player versus $(k+1)$-player separation extends beyond $k = O(\log n)$ players, in either the best-case or the worst-case partition models. An answer to this question would be welcome.

We recall the deterministic Number-on-Forehead (NOF) best-case equipartition model from Hayes (2011, pp. 15–16). Let $n \ge 1$ and $k \ge 2$ be integers, and let $f : \{0,1\}^n \to \{0,1\}$ be a Boolean function on input coordinates $[n] := \{1, \dots, n\}$.

- An *(ordered) equipartition* of $[n]$ into $k$ parts is a tuple $W = (W_1, \dots, W_k)$ of pairwise disjoint subsets of $[n]$ with $\bigcup_{j=1}^k W_j = [n]$ and $\bigl||W_j| - |W_{j'}|\bigr| \le 1$ for all $j, j' \in [k]$. Equivalently, every part satisfies $|W_j| \in \{\lfloor n/k \rfloor, \lceil n/k \rceil\}$.
- Given $W$, player $P_j$ receives the input projection $x_{-W_j} := (x_v)_{v \in [n] \setminus W_j}$ (all input bits except those in $W_j$). A deterministic $k$-party NOF protocol $\Pi$ specifies a sequence of broadcast bits where at each step the next speaker $j \in [k]$ (possibly depending on the transcript broadcast so far) broadcasts a bit determined by $x_{-W_j}$ and the transcript so far, and at termination all players know $f(x)$. The cost of $\Pi$ is the maximum over all $x \in \{0,1\}^n$ of the total number of bits broadcast. (Allowing a speaker to broadcast a multi-bit string in one turn is identical in bit cost to broadcasting those bits sequentially by the same speaker.)
- Let $C_k(f; W)$ denote the minimum cost of a deterministic $k$-party NOF protocol computing $f$ under $W$. The *best-case equipartition* $k$-party NOF communication complexity of $f$ is
  $$C_k^{\mathrm{best}}(f) := \min_{W} C_k(f; W),$$
  where the minimum runs over all equipartitions $W$ of $[n]$ into $k$ parts.

(By the observation in Hayes, p. 16, requiring part sizes to differ by at most $1$ is essential because unrestricted partitions always allow complexity $0$.)

## Main Result

**Theorem 1.** Let $n \ge 16$ and $k$ be integers such that $2 \le k \le n$ and $k \le 2^{\lceil n/(k+1) \rceil}$. Put $S := \lfloor n/k \rfloor$ and $M := \lceil n/(k+1) \rceil$. Then there exists a Boolean function $f : \{0,1\}^n \to \{0,1\}$ satisfying
$$C_{k+1}^{\mathrm{best}}(f) \le k + 1$$
and
$$C_k^{\mathrm{best}}(f) \ge S - M + \lfloor \log_2(k+1) \rfloor - 2 > \frac{n}{k(k+1)} + \log_2(k+1) - 5.$$
In particular, whenever $n = k(k+1)t$ for an integer $t \ge 1$ (with $n \ge 16$ and $k \ge 2$), the hypothesis $k \le 2^{kt}$ holds automatically, and there exists $f : \{0,1\}^n \to \{0,1\}$ with
$$C_{k+1}^{\mathrm{best}}(f) \le k + 1 \qquad \text{and} \qquad C_k^{\mathrm{best}}(f) \ge t + \lfloor \log_2(k+1) \rfloor - 2.$$

Note that the upper bound $C_{k+1}^{\mathrm{best}}(f) \le k + 1$ matches the exact $(k+1)$-party upper bound of Hayes (2011, Theorem 19).

**Corollary 2 (Super-logarithmic regimes).** For every integer function $k = k(n)$ satisfying $2 \le k(n) = o(n^{1/3})$, for all sufficiently large $n$ there exists $f_n : \{0,1\}^n \to \{0,1\}$ such that
$$C_{k+1}^{\mathrm{best}}(f_n) \le k + 1 \qquad \text{and} \qquad C_k^{\mathrm{best}}(f_n) \ge \frac{n}{k(k+1)} + \log_2(k+1) - 5 = \Omega\!\left(\frac{n}{k^2}\right) = \omega(k).$$
Concrete examples include:
- $k(n) = \lfloor (\log_2 n)^2 \rfloor$: $C_{k+1}^{\mathrm{best}}(f_n) = O((\log n)^2)$ versus $C_k^{\mathrm{best}}(f_n) = \Omega(n/(\log n)^4)$.
- $k(n) = \lfloor n^{1/4} \rfloor$: $C_{k+1}^{\mathrm{best}}(f_n) \le n^{1/4} + 1$ versus $C_k^{\mathrm{best}}(f_n) = \Omega(n^{1/2})$.
- $k(n) = \lfloor (n/10)^{1/3} \rfloor$: $C_{k+1}^{\mathrm{best}}(f_n) \le k + 1$ versus $C_k^{\mathrm{best}}(f_n) \ge (10 - o(1))k$ (strict constant-factor separation at $k = \Theta(n^{1/3})$).

Equivalently, in the $kn$-variable notation of Hayes (Section 3, p. 21), writing $N = kn$ total variables turns $k = o(N^{1/3})$ into $k = o(\sqrt{n})$, with $C_{k+1}^{\mathrm{best}} \le k + 1$ versus $C_k^{\mathrm{best}} = \Omega(n/k) = \omega(k)$, extending far beyond $k = O(\log N) = O(\log n)$.

## Proof

We fix an arbitrary equipartition $V = (V_1, \dots, V_{k+1})$ of $[n]$ into $k+1$ parts, so that $|V_i| \le M := \lceil n/(k+1) \rceil$ for every $i \in [k+1]$. Let $\mathcal{F}$ denote the family of all Boolean functions $f : \{0,1\}^n \to \{0,1\}$ expressible in the form
$$f(x) = \sum_{i=1}^{k+1} g_i(x_{-V_i}) \pmod 2$$
for some functions $g_i : \{0,1\}^{[n] \setminus V_i} \to \{0,1\}$ ($i = 1, \dots, k+1$).

### Lemma 1 (Upper bound and exact cardinality of $\mathcal{F}$)

Every $f \in \mathcal{F}$ satisfies $C_{k+1}^{\mathrm{best}}(f) \le k + 1$. Moreover, $|\mathcal{F}| = 2^d$, where
$$d = 2^n - \prod_{i=1}^{k+1} \bigl(2^{|V_i|} - 1\bigr) = 2^n \left(1 - \prod_{i=1}^{k+1} \bigl(1 - 2^{-|V_i|}\bigr)\right).$$

**Proof.** For the upper bound, write $f(x) = \sum_{i=1}^{k+1} g_i(x_{-V_i}) \pmod 2$ and run the following $(k+1)$-party protocol under the equipartition $V$: for $i = 1, \dots, k$ in turn, player $P_i$ (who sees $x_{-V_i}$) broadcasts the single bit $a_i := g_i(x_{-V_i})$. Finally, player $P_{k+1}$ (who sees $x_{-V_{k+1}}$ and has received $a_1, \dots, a_k$) broadcasts the single bit
$$a_{k+1} := g_{k+1}(x_{-V_{k+1}}) + a_1 + \dots + a_k \pmod 2 = f(x).$$
After these $k+1$ bits, all players have heard $a_{k+1} = f(x)$. Hence $C_{k+1}^{\mathrm{best}}(f) \le C_{k+1}(f; V) \le k + 1$.

For the cardinality, recall (cf. Hayes, p. 17, Remark after Definition 4) that every function $f : \{0,1\}^n \to \{0,1\}$ has a unique representation as a multilinear polynomial over $\mathbb{F}_2$ (algebraic normal form),
$$f(x) = \sum_{A \subseteq [n]} \alpha_A \prod_{v \in A} x_v \pmod 2, \qquad \alpha_A \in \mathbb{F}_2,$$
with the empty product equal to $1$. A function $g_i$ depends only on the coordinates in $[n] \setminus V_i$ if and only if every subset $A$ appearing with coefficient $1$ in its expansion satisfies $A \cap V_i = \emptyset$.

- If $f = \sum_{i=1}^{k+1} g_i(x_{-V_i}) \pmod 2$, summing the expansions of $g_1, \dots, g_{k+1}$ modulo $2$ produces a multilinear polynomial in which every surviving monomial $A$ misses at least one block $V_i$. By uniqueness of the expansion, $\alpha_A = 0$ for every $A \in \mathcal{B}$, where
  $$\mathcal{B} := \bigl\{A \subseteq [n] : A \cap V_i \neq \emptyset \text{ for all } i \in [k+1]\bigr\}.$$
- Conversely, if $\alpha_A = 0$ for every $A \in \mathcal{B}$, then every $A \subseteq [n]$ with $\alpha_A = 1$ misses at least one block $V_i$. Let $i(A) \in [k+1]$ be the smallest index such that $A \cap V_{i(A)} = \emptyset$ (in particular, $i(\emptyset) = 1$), and define
  $$g_i(x_{-V_i}) := \sum_{\substack{A \subseteq [n] : \alpha_A = 1 \\ i(A) = i}} \prod_{v \in A} x_v \pmod 2 \qquad (i = 1, \dots, k+1).$$
  Each $g_i$ depends only on coordinates in $[n] \setminus V_i$, and $\sum_{i=1}^{k+1} g_i(x_{-V_i}) \equiv f(x) \pmod 2$, so $f \in \mathcal{F}$.

Hence $\mathcal{F}$ is in bijection with all choices of coefficients $(\alpha_A)_{A \in 2^{[n]} \setminus \mathcal{B}}$ in $\mathbb{F}_2$, giving $|\mathcal{F}| = 2^d$ with $d = 2^n - |\mathcal{B}|$. Because $V_1, \dots, V_{k+1}$ are pairwise disjoint and partition $[n]$, specifying a subset $A \in \mathcal{B}$ is equivalent to independently specifying a nonempty subset $A \cap V_i \subseteq V_i$ for each $i \in [k+1]$. Thus $|\mathcal{B}| = \prod_{i=1}^{k+1}(2^{|V_i|} - 1)$, completing the proof. $\square$

### Lemma 2 (Bonferroni lower bound on $d$)

If $k \le 2^M$, then
$$d \ge \frac{k+1}{2} \cdot 2^{n - M}.$$

**Proof.** We first verify by induction on $r \ge 1$ that for every real $p \in [0, 1]$,
$$(1 - p)^r \le 1 - rp + \binom{r}{2} p^2.$$
For $r = 1$ this reads $1 - p \le 1 - p$. Assuming the inequality for $r$, multiplying both sides by $1 - p \ge 0$ yields
$$(1 - p)^{r+1} \le 1 - (r+1)p + \left(r + \binom{r}{2}\right)p^2 - \binom{r}{2}p^3 \le 1 - (r+1)p + \binom{r+1}{2}p^2,$$
since $r + \binom{r}{2} = \binom{r+1}{2}$ and $\binom{r}{2}p^3 \ge 0$.

Now set $p := 2^{-M} \in (0, 1)$. For each $i \in [k+1]$ we have $|V_i| \le M$, so $2^{-|V_i|} \ge p$ and $0 \le 1 - 2^{-|V_i|} \le 1 - p$. Multiplying over $i = 1, \dots, k+1$ and applying the inequality above with $r = k + 1$ gives
$$\prod_{i=1}^{k+1} \bigl(1 - 2^{-|V_i|}\bigr) \le (1 - p)^{k+1} \le 1 - (k+1)p + \frac{k(k+1)}{2} p^2.$$
Because $k \le 2^M$, we have $kp \le 1$, hence $1 - kp/2 \ge 1/2$, and therefore
$$d = 2^n \left(1 - \prod_{i=1}^{k+1}\bigl(1 - 2^{-|V_i|}\bigr)\right) \ge 2^n (k+1)p\left(1 - \frac{kp}{2}\right) \ge \frac{k+1}{2} \cdot 2^{n - M}. \quad \square$$

### Lemma 3 (Counting functions with $C_k^{\mathrm{best}}(f) \le c$)

Let $n \ge 16$, $2 \le k \le n$, and $c \ge 0$ be integers, and let $S := \lfloor n/k \rfloor$. Let $N(n, k, c)$ denote the number of Boolean functions $f : \{0,1\}^n \to \{0,1\}$ such that $C_k^{\mathrm{best}}(f) \le c$. Then
$$N(n, k, c) < 2^{2^{c+2} \cdot 2^{n-S}}.$$

**Proof.** Suppose $C_k^{\mathrm{best}}(f) \le c$. Then there exist an ordered equipartition $W = (W_1, \dots, W_k)$ of $[n]$ and a deterministic $k$-party NOF protocol $\Pi$ under $W$ computing $f$ with worst-case cost at most $c$.

We normalize $\Pi$ to a *complete* binary protocol tree $T$ of exact depth $c + 1$ in which the $(c+1)$-th broadcast bit equals $f(x)$ on every input $x \in \{0,1\}^n$:

1. Replace any multi-bit turn by consecutive single-bit turns by the same speaker; this produces a finite prefix-free binary tree of depth at most $c$ in which each internal node $u$ specifies a speaker $j(u) \in [k]$ (possibly depending on the entire prior transcript) and a bit function $b_u : \{0,1\}^{[n] \setminus W_{j(u)}} \to \{0,1\}$.
2. Replace every leaf $v$ of depth $\ell \le c$ by a complete binary subtree of depth $c - \ell$ whose internal nodes all assign speaker $P_1$ and constant bit function $0$. Any execution of $\Pi$ terminating at $v$ then broadcasts $c - \ell$ zeros and reaches the unique depth-$c$ descendant $v'$ obtained from $v$ by following the $0$-branch $c - \ell$ times. Because distinct leaves of $\Pi$ correspond to disjoint root-to-leaf prefixes, the nodes $v'$ are pairwise distinct.
3. At each depth-$c$ node $v'$ corresponding to a leaf $v$ of $\Pi$, since all players know $f(x)$ at the end of $\Pi$, player $P_1$ in particular knows $f(x)$ as a deterministic function of the transcript at $v$ and $P_1$'s view $x_{-W_1}$. Assign node $v'$ speaker $P_1$ and this bit function, so that the $(c+1)$-th bit broadcast equals $f(x)$. At any unreachable depth-$c$ node (created on a nonzero dummy branch in Step 2), assign speaker $P_1$ and constant bit function $0$.

Notice that this normalization accommodates adaptive speaker order, variable-length protocols, and both standard output conventions (whether the last bit of $\Pi$ already gives $f(x)$ or all players compute $f(x)$ locally from the transcript and their own view).

The normalized protocol—and hence the function $f$ it computes—is completely determined by:
- the ordered equipartition $W = (W_1, \dots, W_k)$, which is determined by the map $[n] \to [k]$ sending each coordinate to its block (at most $k^n$ choices); and
- for each of the $2^{c+1} - 1$ internal nodes $u$ of the complete binary tree of depth $c + 1$ (at depths $0, 1, \dots, c$), the speaker $j(u) \in [k]$ ($k$ choices) and the function $b_u : \{0,1\}^{[n] \setminus W_{j(u)}} \to \{0,1\}$.

Since $|W_{j(u)}| \ge S$, player $j(u)$ sees $n - |W_{j(u)}| \le n - S$ bits, so there are $2^{2^{n - |W_{j(u)}|}} \le 2^{2^{n-S}}$ choices for $b_u$. Therefore
$$N(n, k, c) \le k^n \cdot \left(k \cdot 2^{2^{n-S}}\right)^{2^{c+1} - 1} = k^{n + 2^{c+1} - 1} \cdot 2^{(2^{c+1}-1) 2^{n-S}}.$$

Let $r := \lceil \log_2 k \rceil$, so $k \le 2^r$. Since $2 \le k \le n$, we have $r \ge 1$ and $r \le n$ (as $k \le n < 2^n$). Moreover, $S = \lfloor n/k \rfloor \le n/2$, so $n - S \ge n/2$. We claim $n^4 \le 2^n$ for all integers $n \ge 16$: for $n = 16$, $16^4 = 65536 = 2^{16}$, and for every $n \ge 16$,
$$\frac{(n+1)^4}{n^4} = \left(1 + \frac{1}{n}\right)^4 \le \left(\frac{17}{16}\right)^4 = \frac{83521}{65536} < 2.$$
Taking square roots gives $n^2 \le 2^{n/2}$, and hence
$$r n \le n^2 \le 2^{n/2} \le 2^{n - S}.$$
Since $r \ge 1$ and $n \ge 16$, this implies both $r(n-1) < rn \le 2^{n-S}$ and $r \le rn \le 2^{n-S}$. Substituting $k \le 2^r$ into the base-$2$ exponent of our upper bound on $N(n, k, c)$ gives
$$\begin{aligned}
r(n + 2^{c+1} - 1) + (2^{c+1} - 1) 2^{n-S}
&= r(n - 1) + 2^{c+1} r + (2^{c+1} - 1) 2^{n-S} \\
&< 2^{n-S} + 2^{c+1} \cdot 2^{n-S} + (2^{c+1} - 1) 2^{n-S} \\
&= 2^{c+2} \cdot 2^{n-S}.
\end{aligned}$$
Thus $N(n, k, c) < 2^{2^{c+2} \cdot 2^{n-S}}$. $\square$

### Proof of Theorem 1 and Corollary 2

Set
$$c := S - M + \lfloor \log_2(k+1) \rfloor - 3.$$
First observe that
$$c + 1 = \lfloor n/k \rfloor - \lceil n/(k+1) \rceil + \lfloor \log_2(k+1) \rfloor - 2 > \left(\frac{n}{k} - 1\right) - \left(\frac{n}{k+1} + 1\right) + \bigl(\log_2(k+1) - 1\bigr) - 2 = \frac{n}{k(k+1)} + \log_2(k+1) - 5.$$
If $c < 0$, then $c + 1 \le 0$; since $C_k^{\mathrm{best}}(f) \ge 0$ for every Boolean function $f$, any $f \in \mathcal{F}$ satisfies both conclusions of Theorem 1 (using Lemma 1 for $C_{k+1}^{\mathrm{best}}(f) \le k + 1$).

Assume now that $c \ge 0$. Because $2^{\lfloor \log_2(k+1) \rfloor} \le k + 1$, we have
$$2^{c+3} = 2^{S - M} \cdot 2^{\lfloor \log_2(k+1) \rfloor} \le (k+1) \cdot 2^{S - M},$$
and multiplying both sides by $2^{n - S - 1}$ yields
$$2^{c+2} \cdot 2^{n - S} \le \frac{k+1}{2} \cdot 2^{n - M}.$$
Combining Lemmas 3, 2, and 1 (using the hypothesis $k \le 2^M$), we obtain
$$N(n, k, c) < 2^{2^{c+2} \cdot 2^{n - S}} \le 2^{\frac{k+1}{2} \cdot 2^{n - M}} \le 2^d = |\mathcal{F}|.$$
Therefore there exists at least one function $f \in \mathcal{F}$ with $C_k^{\mathrm{best}}(f) \ge c + 1$ and (by Lemma 1) $C_{k+1}^{\mathrm{best}}(f) \le k + 1$.

When $n = k(k+1)t$ with integers $k \ge 2$, $t \ge 1$, and $n \ge 16$, we have $S = (k+1)t$, $M = kt$, $S - M = t$, and $k \le kt \le 2^{kt} = 2^M$ (as $m \le 2^m$ for all integers $m \ge 1$), giving $C_k^{\mathrm{best}}(f) \ge t + \lfloor \log_2(k+1) \rfloor - 2$.

Finally, for Corollary 2, suppose $2 \le k(n) = o(n^{1/3})$. For all sufficiently large $n$ we have $n \ge 16$ and $k(k+1) \le n$, whence $k \le n/(k+1) \le \lceil n/(k+1) \rceil < 2^{\lceil n/(k+1) \rceil}$ and $k \le n$. Applying Theorem 1 gives $f_n$ with $C_{k+1}^{\mathrm{best}}(f_n) \le k + 1$ and
$$C_k^{\mathrm{best}}(f_n) > \frac{n}{k(k+1)} + \log_2(k+1) - 5 = \Omega\!\left(\frac{n}{k^2}\right) = \omega(k).$$
The three concrete regimes follow directly by substituting $k(n) = \lfloor (\log_2 n)^2 \rfloor$, $\lfloor n^{1/4} \rfloor$, and $\lfloor (n/10)^{1/3} \rfloor$ (for the last, $\frac{n}{k(k+1)} \ge \frac{10 k^3}{k(k+1)} = \frac{10 k^2}{k+1} = (10 - o(1))k$). $\square$

## Scope and Non-Claims

- This proof settles Hayes's (2011, Section 3, p. 21) open question for a **non-constructive** $k$-party versus $(k+1)$-party separation beyond $k = O(\log n)$ in the **best-case equipartition deterministic NOF model**, achieving $C_{k+1}^{\mathrm{best}}(f) \le k + 1$ and $C_k^{\mathrm{best}}(f) = \Omega(n/k^2)$ for all $2 \le k(n) = o(n^{1/3})$ (and a constant-factor separation up to $k(n) = \Theta(n^{1/3})$).
- It does **not** settle the **worst-case partition model**, does **not** extend the separation to $k(n) = \omega(n^{1/3})$, does **not** achieve $C_k^{\mathrm{best}} = \Omega(n)$ versus $C_{k+1}^{\mathrm{best}} = O(1)$ for growing $k$, does **not** address randomized or quantum NOF protocols, and does **not** give an explicit (constructive) family of functions (so it makes no claim toward Hayes's separate open challenge of proving $\omega(\log n)$ lower bounds for explicit functions with $k = \omega(\log n)$ players).
- The proof is self-contained above and `verify.py` performs finite pure-integer sanity checks (exact algebraic normal form image/dimension checks, $(k+1)$-party protocol simulation for small instances, cleared-denominator Bonferroni checks, the $n^4 \le 2^n$ check, exponent checks for concrete super-logarithmic regimes, and a negative test at $k = n/2$); this writeup has not been externally peer-reviewed and has not been formalized in Lean 4.
