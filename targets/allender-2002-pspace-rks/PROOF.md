# Resolution of the Existential Universal-Machine Question $\mathrm{PSPACE} = \mathrm{P}^{R_{KS_U}}$, Sharp $\Theta(\log n)$ Adaptivity Threshold, Query-Hit Equivalence, and Failure of Symmetry of Information for $KS$

**Target:** `targets/allender-2002-pspace-rks`  
**Source Problem:** E. Allender, H. Buhrman, M. Koucký, D. van Melkebeek, and D. Ronneburger (*"Power from Random Strings"*, FOCS 2002 / ECCC TR02-028 / *SIAM J. Comput.* 35(6):1467–1493, 2006, §5 Open Problems): *"Is $\mathrm{PSPACE} \subseteq \mathrm{P}^{R_{KS}}$?"*  
**Related Open Question Resolved:** D. Ronneburger (*"Kolmogorov Complexity and Derandomization"*, PhD Thesis, Rutgers University, 2004, §5.5, p. 77): whether Symmetry of Information or the logarithmic block-extension property holds for $KS$.

---

## 1. Main Results and Exact Scope

In Allender et al. (2006, §2.2, Definitions 6, 12, and 15), space-bounded Kolmogorov complexity $KS_U(x \mid y)$ is defined relative to a 2-worktape universal Turing machine $U$ (satisfying Proposition 5 / Definition 6) with space measured as the number of read-write tape cells visited during the computation, and $R_{KS_U} := \{x \in \{0,1\}^* : KS_U(x) \ge |x|/2\}$. Allender et al. proved that $\mathrm{PSPACE} = \mathrm{ZPP}^{R_{KS_U}}$ for every universal $U$ and $\mathrm{PSPACE} \subseteq \mathrm{P}^{R_{C_U}}$ for plain Kolmogorov complexity $C_U$, and asked in Section 5 whether $\mathrm{PSPACE} \subseteq \mathrm{P}^{R_{KS}}$.

We establish four unconditional theorems that resolve the existential universal-machine question affirmatively, pinpoint its exact adaptive round complexity down to $\Theta(\log n)$ vs. $o(\log n)$, characterize $\mathrm{PSPACE} = \mathrm{P}^{R_{KS_U}}$ for every universal $U$, and refute Symmetry of Information and Ronneburger's block-extension property for $KS_U$:

- **Theorem 1 (Existential Affirmative Resolution in $O(\log n)$ Adaptive Rounds).**  
  Under the exact machine model and definitions of Allender et al. (2006, Proposition 5 / Definition 6, Definition 12, and Definition 15), there exists a 2-worktape universal Turing machine $U$ (with a fixed finite tape alphabet $\Gamma_U$) such that unconditionally:
  $$\mathrm{PSPACE} = \mathrm{P}^{R_{KS_U}}_{O(\log n)\text{-}tt} = \mathrm{P}^{R_{KS_U}}.$$
  More precisely:
  1. The canonical $\mathrm{DSPACE}(n)$-complete language $Q$ (defined in Section 3) is decided on inputs of length $n$ by a deterministic polynomial-time oracle machine with access to $R_{KS_U}$ making at most $\lceil \log_2 n \rceil$ adaptive rounds of parallel queries, fewer than $16n$ total queries, and maximum query length $< 24n + 2$. Consequently, every language $L \in \mathrm{DSPACE}(n)$ is decided in $\log_2 n + O_L(1)$ adaptive rounds, $O_L(n)$ total queries, and $O_L(n)$ maximum query length, and every $L \in \mathrm{DSPACE}(n^d) \subseteq \mathrm{PSPACE}$ uses $d \log_2 n + O_L(1)$ adaptive rounds.
  2. There is a deterministic polynomial-time oracle machine that, on input $0^n$, outputs a string $\omega_{1..n} \in R_{KS_U} \cap \{0,1\}^n$ for all sufficiently large $n$ in at most $\lceil \log_2 n \rceil$ adaptive rounds.
  3. The construction extends with explicit integer parameters to $R_{KS_U, \alpha} := \{x \in \{0,1\}^* : KS_U(x) \ge \alpha |x|\}$ for every fixed rational threshold $\alpha = p/q \in (0, 1)$, yielding $\mathrm{PSPACE} = \mathrm{P}^{R_{KS_U, \alpha}}_{O(\log n)\text{-}tt}$ ($\log_2 n + O_{L, \alpha}(1)$ rounds for every $L \in \mathrm{DSPACE}(n)$) and deterministic $\mathrm{FP}^{R_{KS_U, \alpha}}$ generation of length-$n$ strings in $R_{KS_U, \alpha}$.

- **Theorem 2 (Matching Sub-Logarithmic Adaptivity Barrier for All Universal Machines).**  
  Let $U$ be **any** universal Turing machine satisfying Allender et al. (2006, Definition 6) (with any fixed finite tape alphabet $\Gamma_U$, including the machine of Theorem 1). Let $r : \mathbb{N} \to \mathbb{N}$ satisfy $r(n) = o(\log n)$. If
  $$\mathrm{DSPACE}(n) \subseteq \mathrm{P}^{R_{KS_U}}_{r(n)\text{-}tt}$$
  (i.e., polynomial-time reductions with at most $r(n)$ rounds of parallel queries—in particular, non-adaptive truth-table reductions $\mathrm{P}^{R_{KS_U}}_{tt}$ or $O(\log n)$-query adaptive reductions $\mathrm{P}^{R_{KS_U}[O(\log n)]}$), then
  $$\mathrm{P} \not\subseteq \bigcap_{\epsilon > 0} \mathrm{DSPACE}(n^\epsilon)$$
  (and in particular $\mathrm{P} \neq \mathrm{L}$ and $\mathrm{P} \not\subseteq \mathrm{PolyL}$). Likewise, if $\mathrm{DSPACE}(\log^2 n) \subseteq \mathrm{P}^{R_{KS_U}}_{o(\log \log n)\text{-}tt}$, then $\mathrm{P} \neq \mathrm{L}$.  
  Consequently, the $\Theta(\log n)$ adaptive round complexity of Theorem 1 is **asymptotically optimal** for any unconditional proof (without separating $\mathrm{P}$ from $\bigcap_{\epsilon > 0} \mathrm{DSPACE}(n^\epsilon)$), and tape-alphabet compression alone cannot achieve $o(\log n)$ rounds unconditionally.

- **Theorem 3 (Exact Query-Hit / Deterministic-Search Characterization for All Universal Machines).**  
  For **every** universal Turing machine $U$ (including strictly binary bit-space universal machines), the following four conditions are equivalent:
  1. $\mathrm{PSPACE} = \mathrm{P}^{R_{KS_U}}$ (equivalently, $\mathrm{PSPACE} \subseteq \mathrm{P}^{R_{KS_U}}$);
  2. $\mathrm{ZPP}^{R_{KS_U}} = \mathrm{P}^{R_{KS_U}}$ (equivalently, $\mathrm{BPP}^{R_{KS_U}} = \mathrm{P}^{R_{KS_U}}$);
  3. For every integer $c \ge 1$, there exists a deterministic polynomial-time oracle machine $M^{R_{KS_U}}$ such that for all sufficiently large $n$, $M^{R_{KS_U}}(0^n)$ makes at least one `YES`-answered query $q \in R_{KS_U}$ of length $|q| \ge n^c$;
  4. There exists $f \in \mathrm{FP}^{R_{KS_U}}$ such that $f(0^n) \in R_{KS_U} \cap \{0,1\}^n$ for all sufficiently large $n$.

- **Theorem 4 (Catastrophic Failure of Symmetry of Information and Ronneburger's Block-Extension Property for $KS_{U'}$).**  
  For every rational $\epsilon \in (0, 1/20]$, there exists a 2-worktape universal Turing machine $U'$ (satisfying Allender et al. 2006, Definition 6 verbatim) such that for all sufficiently large integers $k$:
  1. *(Multiplicative failure of Symmetry of Information)* For $n_k = 10^k + 1$, there exist strings $x_{n_k}, y_{n_k} \in \{0,1\}^{n_k}$ with $KS_{U'}(x_{n_k}) \ge \frac{9}{10} n_k$ and $KS_{U'}(y_{n_k} \mid x_{n_k}) \ge \frac{9}{10} n_k$, yet $KS_{U'}(x_{n_k} y_{n_k}) \le \epsilon n_k$.
  2. *(Failure of Ronneburger's extension property and non-monotonicity)* For $m_k = 5 \cdot 10^k$, there exists $u_{m_k} \in \{0,1\}^{m_k} \cap R_{KS_{U'}}$ with $KS_{U'}(u_{m_k}) \ge \frac{9}{10} m_k$ such that for **every** integer $b \in [1, \lfloor 0.85 m_k \rfloor]$ and **every** string $y \in \{0,1\}^b$,
     $$KS_{U'}(u_{m_k} y) \le \epsilon m_k + b + O(\log m_k) < \frac{m_k + b}{2},$$
     so $u_{m_k} y \notin R_{KS_{U'}}$ for every extension $y$ of length up to $0.85 m_k$.

### Explicit Statement of Scope and Remaining Open Questions

To be completely transparent about what is proved and what remains open:
1. **Existential vs. universal quantification over $U$:** Theorem 1 resolves $\exists U\text{ universal},\; \mathrm{PSPACE} = \mathrm{P}^{R_{KS_U}}$ unconditionally under Allender et al.'s literal cell-space Definition 6 and Definition 12 (analogous in quantifier structure to Milovanov 2025, arXiv:2409.04448, proving $\exists U,\; H \in \mathrm{P}^{R_{C_U}}$). Whether the **universal** inclusion $\mathrm{PSPACE} \subseteq \bigcap_U \mathrm{P}^{R_{KS_U}}$ holds for *every* universal Turing machine $U$ simultaneously remains **open**.
2. **Bit-weighted space vs. cell-count space:** Theorem 1 and Theorem 4 use a fixed finite worktape alphabet $\Gamma_U$ (Hartmanis–Stearns tape compression in Modes 1–2 while Mode 0 simulates the base universal machine $V$ cell-for-cell), which is explicitly permitted by Allender et al. (2006, §2.2: *"the space used during the computation is the number of read-write tape cells visited during the computation"*). If space is instead weighted by $\lceil \log_2 |\Gamma_U| \rceil$ bits per cell (strictly binary bit-space), then even $\exists U_{\mathrm{bit}},\; \mathrm{PSPACE} = \mathrm{P}^{R_{KS_{U_{\mathrm{bit}}}}}$ remains open (Section 7 analyzes the exact advice-vs.-space barrier encountered there). Note that Theorems 2 and 3 hold unconditionally in **both** cell-space and bit-space models for **every** universal machine $U$.
3. **Impossibility of an unconditional negative universal-machine theorem:** Unlike plain Kolmogorov complexity $R_{C_U}$ where Milovanov (2026, ECCC TR26-034 / arXiv:2605.16261) unconditionally constructs a universal $U$ with $H \notin \mathrm{P}^{R_{C_U}}$ (using $H \notin \mathrm{P}$), proving $\exists U,\; \mathrm{PSPACE} \not\subseteq \mathrm{P}^{R_{KS_U}}$ immediately implies $\mathrm{P} \neq \mathrm{PSPACE}$ (since $\mathrm{P} = \mathrm{PSPACE} \implies \mathrm{PSPACE} = \mathrm{P} \subseteq \mathrm{P}^{R_{KS_U}}$ for every $U$).

---

## 2. Preliminaries and Exact Definitions (ABKMR06)

We follow Allender et al. (2006, §2.2) verbatim.

- **Machine Model.** A multi-tape Turing machine with random access to its input tape (following Barrington–Immerman–Straubing 1990, `[BIS90]`) has one read-only input tape, a constant number of infinite read-write work tapes with a fixed finite tape alphabet $\Gamma$, a read-write input address tape, and for each oracle $A$ (or finite oracle $d, y \in \{0,1\}^*$) one read-write oracle/address tape. On finite oracle $y \in \{0,1\}^*$, querying positive integer $i$ returns $y_i$ if $1 \le i \le |y|$ and `*` otherwise. Running time is the number of steps before halting; **space** is the total number of read-write tape cells visited during the computation.
- **Universal Turing Machines (ABKMR06 Proposition 5 & Definition 6).** A Turing machine $U$ with 2 work tapes is *universal* if for every oracle Turing machine $M$ there is a constant $c_M > 0$ such that for every oracle $A$, every pair of finite oracles $d, y \in \{0,1\}^*$, and every input $x$, there exists a finite oracle $d' \in \{0,1\}^*$ with $|d'| \le |d| + c_M$ such that $U^{A, d', y}(x) = M^{A, d, y}(x)$, running in time at most $c_M t \log t$ (and at most $c_M t$ if $M$ is a two-tape machine) and using space at most $c_M s$, where $M^{A, d, y}(x)$ runs in time $t$ and space $s$.
- **Space-Bounded Kolmogorov Complexity $KS$ (ABKMR06 Definition 12).** With end-of-string marker $x_{|x|+1} = *$, for any Turing machine $U$ and oracle $A$:
  $$KS^A_U(x \mid y) := \min\Big\{ |d| + s : \forall b \in \{0,1,*\}\; \forall i \le |x| + 1,\; U^{A, d, y}(i, b) \text{ accepts in } s \text{ space} \iff x_i = b \Big\}.$$
  Write $KS_U(x \mid y) := KS^\emptyset_U(x \mid y)$ and $KS_U(x) := KS_U(x \mid \lambda)$.
- **Random Strings (ABKMR06 Definition 15).** $R_{KS_U} := \{x \in \{0,1\}^* : KS_U(x) \ge |x|/2\}$, and more generally $R_{KS_U, \alpha} := \{x \in \{0,1\}^* : KS_U(x) \ge \alpha |x|\}$ for $\alpha \in (0, 1)$.
- **Bounded-Round Parallel Reductions.** For $r : \mathbb{N} \to \mathbb{N}$, $\mathrm{P}^O_{r(n)\text{-}tt}$ denotes the class of languages decided by a deterministic polynomial-time oracle machine that on inputs of length $n$ makes at most $r(n)$ adaptive rounds of queries to $O$, where all queries within a single round are generated non-adaptively before any query in that round is answered. Thus $\mathrm{P}^O_{1\text{-}tt} = \mathrm{P}^O_{tt}$ and $\mathrm{P}^{O[c \log n]} \subseteq \mathrm{P}^O_{1\text{-}tt}$.

**Proposition 2.1 (Counting Bound for Unconditional and Conditional $KS_V$).** *For any Turing machine $V$, any auxiliary string $y_{\mathrm{aux}} \in \{0,1\}^*$, and any integer $T \ge 1$, the number of strings $y \in \{0,1\}^*$ satisfying $KS_V(y \mid y_{\mathrm{aux}}) < T$ is at most $2^T - 1$. In particular (taking $y_{\mathrm{aux}} = \lambda$), at most $2^T - 1$ strings $y \in \{0,1\}^*$ satisfy $KS_V(y) < T$.*  
*Proof.* Every $y$ with $KS_V(y \mid y_{\mathrm{aux}}) < T$ has a witnessing pair $(d, s)$ with $|d| + s \le T - 1$, hence $|d| \le T - 1$. We claim that each fixed $d \in \{0,1\}^{\le T - 1}$ determines at most one string $y$ across all space bounds $s$: indeed, if $(d, s_1)$ witnesses $y^{(1)}$ and $(d, s_2)$ witnesses $y^{(2)}$ with $s_1 \le s_2$, then by monotonicity of space bounds every pair $(i, b)$ accepted by $V^{\emptyset, d, y_{\mathrm{aux}}}$ in space $s_1$ is also accepted in space $s_2$; thus for every $i \in \{1, \dots, |y^{(1)}| + 1\}$ the unique symbol $y^{(1)}_i \in \{0, 1, *\}$ accepted in space $s_1$ must also be accepted in space $s_2$, forcing $y^{(2)}_i = y^{(1)}_i$ for all $i \le |y^{(1)}| + 1$ (and in particular $|y^{(2)}| = |y^{(1)}|$ from the end-of-string marker `*`), hence $y^{(1)} = y^{(2)}$. Since $|\{0,1\}^{\le T - 1}| = \sum_{\ell = 0}^{T - 1} 2^\ell = 2^T - 1$, at most $2^T - 1$ strings satisfy $KS_V(y \mid y_{\mathrm{aux}}) < T$. $\square$

---

## 3. Proof of Theorem 1 (Affirmative Resolution in $O(\log n)$ Rounds)

Fix a 2-worktape universal Turing machine $V$ (with finite worktape alphabet $\Gamma_V$, $|\Gamma_V| \ge 3$) satisfying ABKMR06 Proposition 5 (constructed via the Hennie–Stearns `[HS66]` / Fürer `[Für82, Für84]` simulation) whose valid self-delimiting machine-description headers lie in the prefix-free language $\{00, 11\}^* 01$ (standard bit-doubled encoding of $\langle M \rangle$ terminated by `01`, which **never** begins with `10`), and which immediately rejects all inputs on any finite oracle $d$ beginning with `10` (or lacking a valid header). Fix the canonical $\mathrm{DSPACE}(n)$-complete language $Q$ under polynomial-time many-one reductions:
$$Q := \big\{ \langle M, w, 1^s \rangle : \text{deterministic 1-tape binary TM } M \text{ accepts } w \text{ using at most } s \text{ tape cells} \big\},$$
padded so that $|\langle M, w, 1^s \rangle| \ge s + |M| + |w|$. By standard step-counting (an $s$-cell binary TM with $|Q_M|$ states halts or repeats a configuration within $|Q_M|(s+1)3^s$ steps), $Q$ is decided by a fixed deterministic multi-tape binary Turing machine $M_Q$ using at most $c_Q \cdot |z| + c'_Q$ binary tape cells on inputs $z \in \{0,1\}^*$, for explicit constants $c_Q, c'_Q \ge 1$. Moreover, for every $L \in \mathrm{DSPACE}(n^d) \subseteq \mathrm{PSPACE}$ decided by a multi-tape TM $M_L$, converting $M_L$ to a 1-tape binary TM $M'_L$ introduces a fixed constant space factor $C_L \ge 1$ (depending only on $M_L$), yielding the polynomial-time many-one reduction $x \mapsto \langle M'_L, x, 1^{C_L |x|^d} \rangle \in Q$ of length $\Theta_L(|x|^d)$ (in particular, $\Theta_L(|x|)$ for every $L \in \mathrm{DSPACE}(n)$).

### 3.1. The Bad Sets $B_r$ and Exact Cardinality Bound

Set $r_0 := 8$ (so $K_0 := 2^{r_0} = 256$). For every integer $r \ge r_0$, let $K := 2^r$. Let $\mathrm{bin}_r(j) \in \{0,1\}^r$ denote the $r$-bit binary representation of $j \in \{0, \dots, 2^r - 1\}$. Define the set $B_r \subseteq \{0,1\}^K$ of *bad* strings to consist of all $w \in \{0,1\}^K$ satisfying at least one of the following five conditions:
1. $KS_V(w) < \frac{3}{4} K + 2$;
2. $\exists u \in \{0,1\}^r,\; \exists b \in \{0,1\}$ such that $KS_V\big(w \circ u \circ b \circ 0^{K/2 - r}\big) < \frac{3}{4} K + 2$;
3. $\exists z \in \{0,1\}^{\le K/8}$ such that $KS_V\big(w \circ z \circ 1 \circ 0^{K/2 - |z| + 1}\big) < \frac{3}{4} K + 2$;
4. $\exists n \in \{K/2, K/2 + 1, \dots, K\}$ such that $KS_V(w_{1..n}) < \lfloor n/2 \rfloor + 2$;
5. $\exists n \in \{K/2, K/2 + 1, \dots, K\}$ such that $w_{1..n}$ ends with $\lfloor n/4 \rfloor$ consecutive zeros.

Note that for $r \ge 8$, $K = 2^r$ is divisible by $16$, $K/2 - r \ge 120 > 0$, and for $|z| \le K/8$, $K/2 - |z| + 1 \ge \frac{3}{8} K + 1 > 0$, so every concatenation is well-defined.

**Lemma 3.1 (Exact Cardinality Bound).** *For every integer $r \ge 8$ (with $K = 2^r$),*
$$|B_r| < 2^{\frac{15}{16} K} = 2^{K - 2^{r-4}}, \qquad \text{and hence} \qquad \mu_r := \frac{|B_r|}{2^K} < 2^{-2^{r-4}}.$$

*Proof.* We bound the five subsets of $B_r$ using Proposition 2.1:
- **Condition (1):** At most $2^{\frac{3}{4} K + 2} - 1 < 2^{\frac{3}{4} K + 2}$ strings $w \in \{0,1\}^K$.
- **Condition (2):** There are $2 \cdot 2^r = 2K$ pairs $(u, b)$. For each fixed $(u, b)$, the map $w \mapsto w \circ u \circ b \circ 0^{K/2 - r}$ is injective on $\{0,1\}^K$, so at most $2^{\frac{3}{4} K + 2} - 1$ strings $w$ fail for $(u, b)$. Total: $< 2K \cdot 2^{\frac{3}{4} K + 2}$.
- **Condition (3):** There are $\sum_{m=0}^{K/8} 2^m = 2^{K/8 + 1} - 1$ strings $z \in \{0,1\}^{\le K/8}$. For each fixed $z$, the map $w \mapsto w \circ z \circ 1 \circ 0^{K/2 - |z| + 1}$ is injective on $\{0,1\}^K$, giving at most $2^{\frac{3}{4} K + 2} - 1$ failing strings $w$ per $z$. Total: $< 2^{K/8 + 1} \cdot 2^{\frac{3}{4} K + 2} = 2^{\frac{7}{8} K + 3}$.
- **Condition (4):** For each fixed $n \in [K/2, K]$, at most $2^{\lfloor n/2 \rfloor + 2}$ prefixes $p \in \{0,1\}^n$ have $KS_V(p) < \lfloor n/2 \rfloor + 2$, and each extends to $2^{K - n}$ strings $w \in \{0,1\}^K$. Since $K - n + \lfloor n/2 \rfloor = K - \lceil n/2 \rceil \le K - K/4 = \frac{3}{4} K$, summing over the $K/2 + 1 \le K$ choices of $n$ gives $< K \cdot 2^{\frac{3}{4} K + 2}$.
- **Condition (5):** For each fixed $n \in [K/2, K]$, $\lfloor n/4 \rfloor \ge K/8$, so at most $2^{K - \lfloor n/4 \rfloor} \le 2^{\frac{7}{8} K}$ strings $w \in \{0,1\}^K$ have $w_{1..n}$ ending in $\lfloor n/4 \rfloor$ zeros. Summing over $K/2 + 1 \le K$ values of $n$ gives $\le K \cdot 2^{\frac{7}{8} K}$.

Summing all five bounds and factoring out $2^{\frac{3}{4} K}$:
$$|B_r| < \Big( (3K + 1) \cdot 4 + (K + 8) \cdot 2^{K/8} \Big) \cdot 2^{\frac{3}{4} K}.$$
For every $r \ge 8$, $K = 2^r \ge 256$, so $3K + 1 < 4K = 2^{r+2} < 2^{K/8}$ (since $r + 2 < 2^{r-3}$ holds at $r = 8$ as $10 < 32$, and by induction for all $r \ge 8$). Therefore $(3K + 1) \cdot 4 < 4 \cdot 2^{K/8}$, whence
$$(3K + 1) \cdot 4 + (K + 8) \cdot 2^{K/8} < (K + 12) \cdot 2^{K/8} < 2^{r+1} \cdot 2^{K/8} \le 2^{K/16} \cdot 2^{K/8} = 2^{\frac{3}{16} K},$$
where $K + 12 < 2^{r+1}$ and $r + 1 \le 2^{r-4} = K/16$ hold at $r = 8$ ($268 < 512$ and $9 \le 16$) and inductively for all $r \ge 8$. Multiplying by $2^{\frac{3}{4} K}$ yields $|B_r| < 2^{\frac{15}{16} K} = 2^{K - 2^{r-4}}$. $\square$

### 3.2. The Truncated Kraft Supermartingale and Space-$O(K)$ Beacon Sequence $\omega$

For every $r \ge 8$ and every binary string $p \in \{0,1\}^*$, define the exact dyadic martingale
$$W_r(p) := \begin{cases} 1 & \text{if } |p| \ge 2^r \text{ and } p_{1..2^r} \in B_r, \\ 0 & \text{if } |p| \ge 2^r \text{ and } p_{1..2^r} \notin B_r, \\ \dfrac{|\{ w \in B_r : p \text{ is a prefix of } w \}|}{2^{2^r - |p|}} & \text{if } |p| < 2^r. \end{cases}$$
Immediately, $\frac{1}{2}(W_r(p0) + W_r(p1)) = W_r(p)$ for all $p \in \{0,1\}^*$ and all $r \ge 8$, and $W_r(\lambda) = \mu_r < 2^{-2^{r-4}}$. Define the total potential $W(p) := \sum_{r = 8}^\infty W_r(p)$.

For each integer $t \ge 0$, define the truncation horizon $R(t)$ to be the smallest integer $R \ge 8$ such that $2^{R - 4} \ge 2t + 8$.
- **Horizon size:** If $R(t) = 8$, then $2^{R(t)} = 256 \le 64t + 256$; if $R(t) > 8$, minimality gives $2^{R(t) - 5} < 2t + 8$, hence $2^{R(t)} < 32(2t + 8) = 64t + 256$. Thus $2^{R(t)} \le 64t + 256$ for all $t \ge 0$.
- **Tail bound:** For any $p \in \{0,1\}^t$ and any $r \ge R(t) + 1$, we have $2^r > t$ (since $2^{R(t)+1} \ge 32(2t+8) > t$) and $2^{r-4} \ge 2 \cdot 2^{R(t)-4} + (r - R(t) - 1) \ge 4t + 16 + (r - R(t) - 1)$, because $2^{R(t)-4} \ge 8$ implies each subsequent doubling adds at least $16 > 1$. By Lemma 3.1:
  $$W_r(p) \le \frac{|B_r|}{2^{2^r - t}} < 2^{t - 2^{r-4}},$$
  and therefore
  $$\sum_{r = R(t) + 1}^{\infty} W_r(p) < \sum_{j = 0}^{\infty} 2^{t - (4t + 16 + j)} = 2^{-3t - 15} \le 2^{-t - 15}.$$
- **Initial potential:** $W(\lambda) = \sum_{r = 8}^\infty \mu_r < \sum_{j = 0}^\infty 2^{-(16 + j)} = 2^{-15}$.

Now define the infinite binary sequence $\omega = \omega_1 \omega_2 \dots \in \{0,1\}^\infty$ inductively: given $p = \omega_{1..t}$ (starting from $t = 0, p = \lambda$), let
$$\widetilde{W}_t(q) := \sum_{r = 8}^{R(t+1)} W_r(q) \qquad \text{for } q \in \{p0, p1\},$$
and set $\omega_{t+1} := 0$ if $\widetilde{W}_t(p0) \le \widetilde{W}_t(p1)$, and $\omega_{t+1} := 1$ otherwise.

**Lemma 3.2 (Avoidance and Linear-Space Computability of $\omega$).**
1. *For every integer $r \ge 8$, $\omega_{1..2^r} \notin B_r$.*
2. *There exist a deterministic multi-tape binary Turing machine $M_\omega$ and constants $c_0, c_1 \ge 1$ (depending only on $V$) such that on input $K$ (in binary), $M_\omega$ computes the entire prefix $\omega_{1..K}$ using at most $c_0 K + c_1$ binary tape cells.*

*Proof.*
(1) Since each $W_r$ is an exact martingale, $\widetilde{W}_t(p0) + \widetilde{W}_t(p1) = 2 \widetilde{W}_t(p) \le 2 W(p)$, so the chosen bit $b = \omega_{t+1}$ satisfies $\widetilde{W}_t(pb) \le W(p)$. Adding the tail bound at length $|pb| = t + 1$:
$$W(\omega_{1..t+1}) = \widetilde{W}_t(pb) + \sum_{r = R(t+1)+1}^{\infty} W_r(pb) < W(\omega_{1..t}) + 2^{-(t+1) - 15}.$$
By induction on $t \ge 0$,
$$W(\omega_{1..t}) < W(\lambda) + \sum_{s = 1}^{t} 2^{-s - 15} < 2^{-15} + 2^{-15} = 2^{-14} < 1.$$
Hence for every $r \ge 8$, $W_r(\omega_{1..2^r}) \le W(\omega_{1..2^r}) < 1$; since $W_r(\omega_{1..2^r}) \in \{0, 1\}$, we conclude $W_r(\omega_{1..2^r}) = 0$, i.e., $\omega_{1..2^r} \notin B_r$.

(2) To compute $\omega_{1..K}$, $M_\omega$ builds $\omega_{1..t}$ for $t = 0, \dots, K - 1$ on a $K$-bit tape. At step $t$, let $K_{\max} := 2^{R(t+1)} \le 64(t + 1) + 256 \le 64 K + 256$. Every $W_{r'}(q)$ ($8 \le r' \le R(t+1)$) is a dyadic rational with denominator dividing $2^{K_{\max}}$, so $M_\omega$ compares the exact non-negative integers $S(q) := 2^{K_{\max}} \widetilde{W}_t(q) < 2^{K_{\max}}$ for $q \in \{p0, p1\}$ using $K_{\max} + 1$ bits each. For each $r' \in \{8, \dots, R(t+1)\}$ with $K' := 2^{r'} \le K_{\max}$:
- If $K' \le |q| = t + 1$, then $2^{K_{\max}} W_{r'}(q) = 2^{K_{\max}} \cdot \mathbf{1}[q_{1..K'} \in B_{r'}]$ (which is $0$ for $K' \le t$ along $\omega$ and is tested directly on $q$ when $K' = t + 1$).
- If $K' > |q|$, then $M_\omega$ iterates over all $w \in \{0,1\}^{K'}$ extending $q$ ($K'$ bits), counts those $w \in B_{r'}$ ($K' + 1$ bits), and adds the count shifted left by $K_{\max} - K' + |q| \ge 0$ into $S(q)$.

Testing $w \in B_{r'}$ checks conditions (1)–(5) by iterating over the index/string parameter ($u, b, z, n$, at most $K'/8$ bits), all $(d, s)$ with $|d| + s < \frac{3}{4} K' + 2$ ($\le \frac{3}{4} K' + 2$ bits), and simulating $V^{\emptyset, d, \lambda}(i, b)$ in space $s$. In ABKMR06 §2.2, $V^{A, d, y}(i, b)$ has $6$ read-write tapes (2 work tapes, 1 input address tape, and 3 oracle tapes for $A, d, y$, all counted in $s$); hence any space-$s$ computation visits at most $|Q_V|(s+1)^6 |\Gamma_V|^s$ distinct configurations, so a binary step counter of $s \lceil \log_2 |\Gamma_V| \rceil + O(\log s)$ bits detects non-halting runs exactly. Summing all binary registers across all tapes yields total space at most $c_0 K + c_1$ binary cells, where $c_0, c_1$ depend only on $V$. $\square$

### 3.3. Construction of the Universal Turing Machine $U$

Let $k_0$ be the fixed constant number of binary tapes (each with tape alphabet $\{0, 1, \sqcup\}$ of size $3$) used by the combined machine running $M_\omega$ and $M_Q$. Set the block-compression factor
$$B := 200(c_0 + c_Q).$$
By the Hartmanis–Stearns Tape Compression Theorem, folding each of the $k_0$ two-way infinite binary tapes at cell $0$ into $2$ one-way tracks ($2 k_0$ tracks total), storing on each compressed cell a $B$-symbol block in $\{0, 1, \sqcup\}^B$ together with a $1$-bit head-presence indicator per track, and holding the $2 k_0$ intra-block head offsets $\in \{1, \dots, B\}^{2 k_0}$ in finite control, any $k_0$-tape binary Turing machine using at most $S$ binary cells per tape can be simulated by a **1-worktape** Turing machine with worktape alphabet of size $(3^B \cdot 2)^{2 k_0}$ using at most $\lceil S / B \rceil + 2$ cells.

Construct the 2-worktape Turing machine $U$ with fixed finite worktape alphabet $\Gamma_U$ of size $|\Gamma_V| + (3^B \cdot 2)^{2 k_0}$ (containing $\Gamma_V$ as a designated uncompressed sub-alphabet). Choose a constant $r_1 \ge r_0 = 8$ sufficiently large so that for every $r \ge r_1$ (with $K = 2^r$), the explicit space and description-length overheads $O(r)$ in Modes 1 and 2 below satisfy the strict inequalities (M1) and (M2).

On oracle $A$, finite oracles $d, y$, and input $x$ (in particular $x = (i, b)$ for $KS_U$), $U^{A, d, y}(x)$ first queries the first three bits $d_1, d_2, d_3$ of $d$ using only cells $\{1, 2\}$ of its $d$-oracle address tape (writing binary addresses `1`, `10`, `11`, storing the three answers in finite control, erasing cells $\{1, 2\}$ back to blank, and returning the $d$-oracle address-tape head to cell $1$, in a fixed constant $c_{\mathrm{init}} = O(1)$ steps) and dispatches as follows:

- **Mode 0 (Universal Simulation; all $d$ NOT starting with `10`, i.e., $|d| < 2$ or $d_1 d_2 \neq 10$):**  
  $U$ transfers control directly to $V^{A, d, y}(x)$ **verbatim** using the exact same finite oracle $d$ (with **zero address shifting**), running cell-for-cell on the uncompressed sub-alphabet $\Gamma_V \subset \Gamma_U$ and passing $A$, $y$, and $x$ unchanged.

- **Mode 1 (Doubling Beacon; $d = 100 \circ 1^r 0 \circ u$ with $r \ge r_1$ and $|u| = r$):**  
  Let $K := 2^r$, let $t \in \{1, \dots, K\}$ be the integer with $\mathrm{bin}_r(t - 1) = u$, and let $m_1(r) := \frac{3}{2} K + 1 = 3 \cdot 2^{r-1} + 1$.
  $U$ parses $r, u, (i, b)$ onto worktape 2 ($O(r)$ cells), runs the tape-compressed 1-worktape simulation of $M_\omega(2K)$ on worktape 1 to obtain $\omega_{1..2K}$ (using at most $\lceil (2 c_0 K + c_1) / B \rceil + 2 \le 0.01 K + O(1)$ cells), defines
  $$z^*(K, t) := \omega_{1..K} \circ u \circ \omega_{K + t} \circ 0^{K/2 - r} \in \{0,1\}^{m_1(r)},$$
  and accepts $(i, b)$ iff either $1 \le i \le m_1(r)$ and $b = (z^*(K, t))_i$, or $i = m_1(r) + 1$ and $b = *$.

- **Mode 2 ($\mathrm{DSPACE}(n)$-Complete Decider; $d = 101 \circ 1^r 0 \circ z$ with $r \ge r_1$ and $|z| \le K/8$ where $K := 2^r$):**  
  Let $m_2(r) := \frac{3}{2} K + 2 = 3 \cdot 2^{r-1} + 2$. $U$ reads $r$ and $(i, b)$ onto worktape 2 ($O(r)$ cells) and streams $z$ from $d$ directly into compressed $B$-bit blocks on worktape 1 ($\le \lceil (K/8)/B \rceil + 2$ cells). Using the tape-compressed 1-worktape simulation on worktape 1, $U$ runs $M_Q(z)$ to decide $z \in Q$ (at most $\lceil (c_Q (K/8) + c'_Q)/B \rceil + 2 \le 0.001 K + O(1)$ cells).
  - If $z \notin Q$, $U$ rejects immediately.
  - If $z \in Q$, $U$ runs $M_\omega(K)$ on worktape 1 ($\le \lceil (c_0 K + c_1)/B \rceil + 2 \le 0.005 K + O(1)$ cells), defines
    $$q_z^{(r)} := \omega_{1..K} \circ z \circ 1 \circ 0^{K/2 - |z| + 1} \in \{0,1\}^{m_2(r)},$$
    and accepts $(i, b)$ iff either $1 \le i \le m_2(r)$ and $b = (q_z^{(r)})_i$, or $i = m_2(r) + 1$ and $b = *$.

- **Invalid `10`-prefixed $d$:** If $|d| \ge 2$ and $d_1 d_2 = 10$ but $d$ fails the exact syntax of Mode 1 or Mode 2, $U$ rejects all inputs $(i, b)$.

### 3.4. Verification of Universality, Disjointness, and Exact $KS_U$ Bounds

**Lemma 3.3 (Universality and Lower Bound outside Modes 1–2).**
1. *$U$ is a 2-worktape universal Turing machine satisfying ABKMR06 Proposition 5 (Definition 6) verbatim on persistent read-write oracle tapes.*
2. *For every string $x \in \{0,1\}^*$ not produced by any Mode 1 or Mode 2 description (and any auxiliary string $y_{\mathrm{aux}}$), $KS_U(x \mid y_{\mathrm{aux}}) \ge KS_V(x \mid y_{\mathrm{aux}})$; in particular $KS_U(x) \ge KS_V(x)$.*

*Proof.*
(1) Given any oracle TM $M$, let $c_M$ be the constant for $V$ in Proposition 5. For any $A, d, y, x$, let $d'$ ($|d'| \le |d| + c_M$) witness $V^{A, d', y}(x) = M^{A, d, y}(x)$ in time $T_V \le c_M t \log t$ (resp. $c_M t$ for 2-tape $M$) and space $s_V \le c_M s$. Since $V$'s valid machine headers lie in $\{00, 11\}^* 01$, $d'$ never begins with `10`. Therefore $U^{A, d', y}(x)$ (using the **identical** finite oracle $d'$ with $|d'| \le |d| + c_M$) inspects $d'_1, d'_2, d'_3$ in $c_{\mathrm{init}} = O(1)$ steps using cells $\{1, 2\}$ of the $d$-oracle tape, erases them back to blank, and runs $V^{A, d', y}(x)$ verbatim with zero address shifting. Thus $U^{A, d', y}(x) = V^{A, d', y}(x) = M^{A, d, y}(x)$, in time $T_V + c_{\mathrm{init}} \le (c_M + c_{\mathrm{init}}) t \log t$ (resp. $(c_M + c_{\mathrm{init}}) t$ for 2-tape $M$) and space $s_U \le s_V + 2 \le (c_M + 2) s$ (indeed $s_U = s_V$ whenever $V$ itself reads its $\ge 2$-bit header from cells $\{1, 2\}$ of the $d$-oracle tape). Hence $U$ satisfies Definition 6 verbatim.
(2) Let $(d^*, s^*)$ achieve $KS_U(x \mid y_{\mathrm{aux}}) = |d^*| + s^*$. Since no Mode 1 or Mode 2 description produces $x$ (and invalid `10`-prefixed descriptions reject $(|x|+1, *)$), $d^*$ does not begin with `10`, so $U^{\emptyset, d^*, y_{\mathrm{aux}}}$ executes Mode 0, running $V^{\emptyset, d^*, y_{\mathrm{aux}}}$ verbatim on $\Gamma_V \subset \Gamma_U$ after its $O(1)$-step prefix check. Every read-write tape cell visited by $V^{\emptyset, d^*, y_{\mathrm{aux}}}(i, b)$ is also visited by $U^{\emptyset, d^*, y_{\mathrm{aux}}}(i, b)$, so $s_V \le s^*$ for all $i \le |x| + 1, b \in \{0, 1, *\}$. Thus $KS_V(x \mid y_{\mathrm{aux}}) \le |d^*| + s_V \le |d^*| + s^* = KS_U(x \mid y_{\mathrm{aux}})$. $\square$

**Lemma 3.4 (Disjointness and Membership in $R_{KS_U}$).** *For every $r \ge r_1$ (with $K = 2^r$):*
1. *(Mode 1 exact separation)* For every $t \in \{1, \dots, K\}$ (with $u = \mathrm{bin}_r(t - 1)$) and every $b \in \{0, 1\}$, letting $z(K, t, b) := \omega_{1..K} \circ u \circ b \circ 0^{K/2 - r} \in \{0,1\}^{m_1(r)}$:
   $$z(K, t, b) \notin R_{KS_U} \iff b = \omega_{K + t}.$$
2. *(Mode 2 exact separation)* For every $z \in \{0,1\}^{\le K/8}$, letting $q_z^{(r)} := \omega_{1..K} \circ z \circ 1 \circ 0^{K/2 - |z| + 1} \in \{0,1\}^{m_2(r)}$:
   $$q_z^{(r)} \notin R_{KS_U} \iff z \in Q.$$
3. *(Every prefix is in $R_{KS_U}$)* For every integer $n \ge 2^{r_1}$, $\omega_{1..n} \in R_{KS_U} \cap \{0,1\}^n$.

*Proof.*
Observe first that the output lengths of Mode 1 ($m_1(r) = 3 \cdot 2^{r-1} + 1$, odd and strictly increasing in $r \ge r_1$) and Mode 2 ($m_2(r) = 3 \cdot 2^{r-1} + 2 \equiv 2 \pmod 4$, even and strictly increasing in $r \ge r_1$) are completely disjoint.

(1) If $b = \omega_{K + t}$, then $z(K, t, b) = z^*(K, t)$ is computed by Mode 1 on $d = 100 \circ 1^r 0 \circ u$ with $|d| = 2r + 4$ and total visited read-write cells across worktape 1 ($\le 0.01 K + O(1)$), worktape 2 ($O(r)$), and address tapes ($O(\log r)$) bounded by $0.01 K + O(r)$. Thus for $r \ge r_1$:
$$KS_U(z^*(K, t)) \le 0.01 K + O(r) < \frac{3}{4} K + \frac{1}{2} = \frac{m_1(r)}{2} \tag{M1}$$
so $z^*(K, t) \notin R_{KS_U}$. Conversely, if $b \neq \omega_{K + t}$, no Mode 2 description has odd output length $m_1(r)$, and among Mode 1 descriptions only $r' = r$ has length $m_1(r)$, and only $u' = u$ matches bits $K+1 \dots K+r$, where Mode 1 outputs $\omega_{K+t} \neq b$ at bit $K + r + 1$. Thus $z(K, t, b)$ is not produced by Mode 1 or Mode 2. By Lemma 3.3(2) and Lemma 3.2(1) ($\omega_{1..K} \notin B_r$, Condition (2)):
$$KS_U(z(K, t, b)) \ge KS_V(z(K, t, b)) \ge \frac{3}{4} K + 2 > \frac{3}{4} K + \frac{1}{2} = \frac{m_1(r)}{2},$$
so $z(K, t, b) \in R_{KS_U}$.

(2) If $z \in Q$, then Mode 2 on $d = 101 \circ 1^r 0 \circ z$ has $|d| = |z| + r + 4 \le 0.125 K + r + 4$ and total visited cells across worktape 1 ($\le 0.01 K + O(1)$), worktape 2 ($O(r)$), and address tapes ($\le r + O(1)$) bounded by $0.02 K + O(r)$. Hence for $r \ge r_1$:
$$KS_U(q_z^{(r)}) \le 0.145 K + O(r) < \frac{3}{4} K + 1 = \frac{m_2(r)}{2}, \tag{M2}$$
so $q_z^{(r)} \notin R_{KS_U}$. Conversely, if $z \notin Q$, no Mode 1 description has even output length $m_2(r)$. In Mode 2, length $m_2(r)$ uniquely determines $r' = r$, and the **last `1`** in bits $K+1 \dots m_2(r)$ of $q_z^{(r)}$ uniquely locates the delimiter `1`, recovering $z' = z$ injectively! Since $z \notin Q$, Mode 2 rejects on $d = 101 \circ 1^r 0 \circ z$. Thus $q_z^{(r)}$ is not produced by Mode 1 or Mode 2. By Lemma 3.3(2) and Lemma 3.2(1) ($\omega_{1..K} \notin B_r$, Condition (3)):
$$KS_U(q_z^{(r)}) \ge KS_V(q_z^{(r)}) \ge \frac{3}{4} K + 2 > \frac{3}{4} K + 1 = \frac{m_2(r)}{2},$$
so $q_z^{(r)} \in R_{KS_U}$.

(3) Let $n \ge 2^{r_1}$ and choose $r \ge r_1$ with $2^{r-1} \le n \le 2^r$. Since $\omega_{1..2^r} \notin B_r$, Condition (5) guarantees $\omega_{1..n}$ does NOT end with $\lfloor n/4 \rfloor$ consecutive zeros. On the other hand, every Mode 1 output of length $n = m_1(r') = 3 \cdot 2^{r'-1} + 1$ ($r' \ge r_1 \ge 8$) ends with $2^{r'-1} - r'$ zeros, and
$$(2^{r'-1} - r') - \left\lfloor \frac{3 \cdot 2^{r'-1} + 1}{4} \right\rfloor = 2^{r'-3} - r' \ge 32 - 8 = 24 > 0,$$
while every Mode 2 output of length $n = m_2(r') = 3 \cdot 2^{r'-1} + 2$ ($r' \ge r_1 \ge 8$) ends with at least $2^{r'-1} - 2^{r'-3} + 1 = 3 \cdot 2^{r'-3} + 1 > 3 \cdot 2^{r'-3} = \lfloor m_2(r')/4 \rfloor$ zeros. Thus $\omega_{1..n}$ is NEVER produced by Mode 1 or Mode 2! By Lemma 3.3(2) and Condition (4) of $B_r$:
$$KS_U(\omega_{1..n}) \ge KS_V(\omega_{1..n}) \ge \lfloor n/2 \rfloor + 2 > \frac{n}{2},$$
so $\omega_{1..n} \in R_{KS_U} \cap \{0,1\}^n$. $\square$

### 3.5. Proof of Theorem 1 (Deterministic $O(\log n)$-Round Algorithms & General Rational $\alpha$)

- **Deciding $Q$ (and hence all of $\mathrm{PSPACE}$) in $\mathrm{P}^{R_{KS_U}}_{O(\log n)\text{-}tt}$:**  
  Hardwire $Q \cap \{0,1\}^{< 2^{r_1 - 3}}$ and the constant seed prefix $\omega_{1..2^{r_1}}$ into a deterministic oracle machine $M_Q^*$. On input $z \in \{0,1\}^n$ with $n \ge 2^{r_1 - 3}$:
  1. Let $r := \lceil \log_2(8n) \rceil \ge r_1$, so $K := 2^r \in [8n, 16n)$.
  2. Set $p \leftarrow \omega_{1..2^{r_1}}$. For $j = r_1, r_1 + 1, \dots, r - 1$ (let $k = 2^j$), execute one parallel round querying $z(k, t, 0) = p \circ \mathrm{bin}_j(t - 1) \circ 0 \circ 0^{k/2 - j}$ to $R_{KS_U}$ for all $t \in \{1, \dots, k\}$ simultaneously. By Lemma 3.4(1), set bit $k + t$ to `0` if the answer is `NO` ($\notin R_{KS_U}$) and `1` if `YES` ($\in R_{KS_U}$), updating $p \leftarrow \omega_{1..2k}$.
  3. After $r - r_1$ rounds, $p = \omega_{1..K}$. In one final round, query $q_z^{(r)} = p \circ z \circ 1 \circ 0^{K/2 - n + 1}$ to $R_{KS_U}$; accept iff the answer is `NO` (by Lemma 3.4(2)).
  For $Q$ on inputs of length $n$: total rounds $= (r - r_1) + 1 \le \lceil \log_2 n \rceil + 4 - r_1 \le \lceil \log_2 n \rceil$ (since $r_1 \ge 8$); total queries $= \sum_{j=r_1}^{r-1} 2^j + 1 < K < 16 n$; maximum query length $= \frac{3}{2} K + 2 < 24n + 2$; running time $O(n^2)$. Since $R_{KS_U} \in \mathrm{DSPACE}(O(n)) \subseteq \mathrm{PSPACE}$ (ABKMR06 Proposition 20) and every $L \in \mathrm{DSPACE}(n)$ reduces to $Q$ via $x \mapsto \langle M'_L, x, 1^{C_L |x|} \rangle$ of length $|z| = \Theta_L(|x|)$ (resp. $\Theta_L(|x|^d)$ for $L \in \mathrm{DSPACE}(n^d)$), every $L \in \mathrm{DSPACE}(n)$ is decided in $\log_2 n + O_L(1)$ adaptive rounds, $O_L(n)$ total queries, and $O_L(n)$ max query length (and every $L \in \mathrm{DSPACE}(n^d)$ in $d \log_2 n + O_L(1)$ rounds), yielding $\mathrm{PSPACE} = \mathrm{P}^{R_{KS_U}}_{O(\log n)\text{-}tt} = \mathrm{P}^{R_{KS_U}}$.
- **Deterministic generation of $\omega_{1..n} \in R_{KS_U} \cap \{0,1\}^n$:**  
  On input $0^n$ ($n \ge 2^{r_1}$), set $r := \lceil \log_2 n \rceil$, recover $\omega_{1..2^r}$ via Step 2 above in $r - r_1 \le \lceil \log_2 n \rceil$ rounds, and output the prefix $\omega_{1..n}$, which lies in $R_{KS_U}$ by Lemma 3.4(3). (Note that ABKMR06 Theorem 33 + Lemma 35(3) independently yields $\mathrm{PSPACE} = \mathrm{P}^{R_{KS_U}}$ from this generator, while Mode 2 additionally gives the sharp $O(\log n)$-round bound without invoking `[IW01]`/`[TV02]`!)
- **General rational threshold $\alpha = p/q \in (0, 1)$ (exact integer construction for all integers $1 \le p < q$):**  
  Set $\delta := \frac{1 - \alpha}{2} = \frac{q - p}{2q} > 0$, so $\alpha + \delta = \frac{p + q}{2q} < 1$, and define the exact positive rational trailing-zero fraction
  $$c_\alpha := \frac{(q - p)(2q - p)}{4 q (p + q)} \in \left(0, \frac{1}{2}\right).$$
  Let $s_\alpha \ge 4$ be the smallest integer such that $2^{s_\alpha} \ge \frac{16 q (p + q)}{(q - p)(2q - p)}$ (so $2^{-s_\alpha} \le c_\alpha / 4$). For every integer $r \ge r_0(\alpha)$ (with $K := 2^r$, no divisibility condition on $K$ assumed), define exact integers:
  $$m_0(r) := \left\lfloor \frac{(p + q) K}{2p} \right\rfloor, \qquad m_1(r) := 2\left\lfloor \frac{m_0(r)}{2} \right\rfloor + 1, \qquad m_2(r) := 4\left\lfloor \frac{m_0(r)}{4} \right\rfloor + 2,$$
  $$T_\alpha(r) := \left\lfloor \frac{(p + q) K}{2q} \right\rfloor + 3, \qquad Z_\alpha(r) := \left\lfloor \frac{(q - p) K}{4q} \right\rfloor.$$
  Then:
  1. *Disjointness & threshold bracket:* $m_1(r)$ is odd, $m_2(r) \equiv 2 \pmod 4$, and both lie in $\big(\frac{p+q}{2p}K - 3,\; \frac{p+q}{2p}K + 2\big]$ (strictly increasing for $K \ge 8$). Multiplying by $\alpha = p/q < 1$ gives $\frac{p+q}{2q}K - 3 < \alpha m_i(r) \le \frac{p+q}{2q}K + 2 < T_\alpha(r) \le \frac{p+q}{2q}K + 3$ for $i \in \{1, 2\}$.
  2. *Mode 1 & Mode 2 strings and trailing-zero margin:* Mode 1 outputs $z^*(K, t) := \omega_{1..K} \circ u \circ \omega_{K+t} \circ 0^{m_1(r) - K - r - 1} \in \{0,1\}^{m_1(r)}$, ending in $z_1(r) := m_1(r) - K - r - 1 \ge \frac{q-p}{2p}K - r - 4$ zeros; Mode 2 (for $|z| \le Z_\alpha(r)$) outputs $q_z^{(r)} := \omega_{1..K} \circ z \circ 1 \circ 0^{m_2(r) - K - |z| - 1} \in \{0,1\}^{m_2(r)}$, ending in at least $z_2(r) := m_2(r) - K - Z_\alpha(r) - 1 \ge \frac{(q-p)(2q-p)}{4pq}K - 4$ zeros. Since $\lfloor c_\alpha m_i(r) \rfloor \le c_\alpha\big(\frac{p+q}{2p}K + 2\big) = \frac{(q-p)(2q-p)}{8pq}K + 2 c_\alpha$, we have strict factor-of-2 margins:
     $$z_2(r) - \lfloor c_\alpha m_2(r) \rfloor \ge \frac{(q-p)(2q-p)}{8pq} K - 5 > 0, \qquad z_1(r) - \lfloor c_\alpha m_1(r) \rfloor \ge \frac{(q-p)(2q+p)}{8pq} K - r - 5 > 0$$
     for all $r \ge r_0(\alpha)$.
  3. *Bad sets $B_r^{(\alpha)}$ and exact density bound:* Define $B_r^{(\alpha)} \subseteq \{0,1\}^K$ by replacing $\frac{3}{4}K + 2$ in Conditions (1)–(3) with $T_\alpha(r)$ (using the Mode 1/2 strings above), replacing Condition (4) with $\exists n \in [K/2, K],\; KS_V(w_{1..n}) < \lfloor \alpha n \rfloor + 1$, and replacing Condition (5) with $\exists n \in [K/2, K]$ such that $w_{1..n}$ ends in $\lfloor c_\alpha n \rfloor$ consecutive zeros. By Proposition 2.1, Conditions (1)–(5) contribute at most $8 \cdot 2^{(\alpha+\delta)K}$, $16 K \cdot 2^{(\alpha+\delta)K}$, $16 \cdot 2^{(1 - \delta/2)K}$, $2K \cdot 2^{(\alpha+\delta)K}$, and $2K \cdot 2^{(1 - c_\alpha/2)K}$ strings respectively. Because $c_\alpha / 2 < \delta / 2 < \delta$ (as $2q - p < 2(p + q)$) and $c_\alpha / 2 \ge 2 \cdot 2^{-s_\alpha}$, summing gives $|B_r^{(\alpha)}| \le (20K + 24) \cdot 2^{(1 - 2 \cdot 2^{-s_\alpha})K} < 2^{K - 2^{r - s_\alpha}}$ for all $r \ge r_0(\alpha)$ (taking $r_0(\alpha) \ge s_\alpha + 4$ large enough that $20K + 24 < 2^{2^{r - s_\alpha}}$ and the trailing-zero margins above are positive).
  4. *Linear-space beacon & compressed Mode 1/2 costs:* Setting $R_\alpha(t) := \min\{R \ge r_0(\alpha) : 2^{R - s_\alpha} \ge 2t + 8\}$ gives $2^{R_\alpha(t)} \le 2^{s_\alpha + 1}(2t + 8) + 2^{r_0(\alpha)} = O_\alpha(t)$, initial potential $W^{(\alpha)}(\lambda) < 2^{-15}$ (as $2^{r_0(\alpha) - s_\alpha} \ge 16$), tail $< 2^{-t - 15}$, and space $c_0(\alpha) K + c_1(\alpha)$ bits for $M_\omega^{(\alpha)}(K)$. Choosing tape-compression block size $B_\alpha := \lceil 16 q (c_0(\alpha) + c_Q) / p \rceil + 200(c_0(\alpha) + c_Q)$ bounds Mode 1 cost by $\frac{p}{8q}K + O(r) < \frac{p+q}{2q}K - 3 < \alpha m_1(r)$ and Mode 2 cost (when $z \in Q$, $|z| \le Z_\alpha(r)$) by
     $$KS_U(q_z^{(r)}) \le \left(\frac{q - p}{4q} + \frac{p}{8q}\right) K + O(r) = \frac{2q - p}{8q} K + O(r) < \frac{4p + 4q}{8q} K - 3 < \alpha m_2(r)$$
     for all $r \ge r_1(\alpha)$ (with strict linear gap $\frac{5p + 2q}{8q} K - O(r) > \frac{1}{4}K - O(r) > 0$). By Lemma 3.3(2), every non-Mode-1/2 string satisfies $KS_U \ge KS_V$, so Conditions (2), (3), (4) give $KS_U \ge T_\alpha(r) > \alpha m_i(r)$ and $KS_U(\omega_{1..n}) \ge \lfloor \alpha n \rfloor + 1 > \alpha n$ verbatim. Picking minimal $r \ge r_1(\alpha)$ with $Z_\alpha(r) \ge |z|$ decides $Q$ (and every $L \in \mathrm{DSPACE}(n)$) in $\log_2 n + O_{L, \alpha}(1)$ adaptive rounds. $\square$

---

## 4. Proof of Theorem 2 (Matching $o(\log n)$-Round Barrier for All Universal $U$)

Fix **any** universal Turing machine $U$ satisfying ABKMR06 Definition 6 (with arbitrary fixed finite tape alphabet $\Gamma_U$). Because $U$ is fixed, $R_{KS_U}$ is decided in space $c_R \cdot m + c'_R$ on inputs of length $m$ (for constants $c_R, c'_R \ge 1$ depending only on $U$), by enumerating all $(d, \sigma)$ with $|d| + \sigma < m/2$ and simulating $U^d(i, b)$ with a step counter of length $\sigma \lceil \log_2 |\Gamma_U| \rceil + O(\log \sigma)$.

Suppose for contradiction that **both**:
1. $\mathrm{P} \subseteq \bigcap_{\epsilon > 0} \mathrm{DSPACE}(n^\epsilon)$, and
2. $\mathrm{DSPACE}(n) \subseteq \mathrm{P}^{R_{KS_U}}_{r(n)\text{-}tt}$ for some function $r(n) = o(\log n)$ (with $r(n) \ge 1$).

By the Space Hierarchy Theorem on unary inputs, there exists a tally language $T \subseteq \{0\}^*$ such that
$$T \in \mathrm{DSPACE}(n) \setminus \mathrm{DSPACE}(n^{1/2}).$$
By (2), there is a deterministic polynomial-time oracle TM $M$ deciding $T$ that on input $0^n$ runs in time $\le n^k$ (for a fixed integer $k \ge 1$) and makes at most $r(n)$ adaptive rounds of parallel queries to $R_{KS_U}$. Pad each round to ask exactly $n^k$ queries (using dummy query `0`), and let $\vec{a}^{(s)} \in \{0,1\}^{n^k}$ be the vector of oracle answers in round $s \in \{1, \dots, r(n)\}$.

Define three oracle-free polynomial-time languages:
- $L_{\mathrm{bit}} := \big\{ \langle 0^n, s, \vec{a}^{(1)}, \dots, \vec{a}^{(s-1)}, j, i, b \rangle : b \in \{0,1,*\},\; (q^{(s)}_j)_i = b \big\}$, where $q^{(s)}_j$ is the $j$-th query generated by $M(0^n)$ in round $s$ given prior answer vectors $\vec{a}^{(1)}, \dots, \vec{a}^{(s-1)}$ (with $(q^{(s)}_j)_{|q^{(s)}_j|+1} = *$).
- $L_{\mathrm{done}} := \big\{ \langle 0^n, s, \vec{a}^{(1)}, \dots, \vec{a}^{(s)} \rangle : M(0^n) \text{ halts within at most } s \text{ oracle rounds given answer vectors } \vec{a}^{(1)}, \dots, \vec{a}^{(s)} \big\}$.
- $L_{\mathrm{eval}} := \big\{ \langle 0^n, s, \vec{a}^{(1)}, \dots, \vec{a}^{(s)} \rangle : M(0^n) \text{ halts and accepts within } s \text{ oracle rounds given answer vectors } \vec{a}^{(1)}, \dots, \vec{a}^{(s)} \big\}$.

All three inputs have length at most $N \le n^{k + 2}$ (for all large $n$ and $s \le n^k$), and $L_{\mathrm{bit}}, L_{\mathrm{done}}, L_{\mathrm{eval}} \in \mathrm{P}$. Applying hypothesis (1) with $\epsilon := \frac{1}{4(k + 2)}$, there exist three **fixed** deterministic Turing machines $M_{\mathrm{bit}}$, $M_{\mathrm{done}}$, and $M_{\mathrm{eval}}$ deciding $L_{\mathrm{bit}}$, $L_{\mathrm{done}}$, and $L_{\mathrm{eval}}$ in space at most
$$W(n) := C_0 \cdot (n^{k + 2})^{\frac{1}{4(k + 2)}} = C_0 \cdot n^{1/4}$$
for a fixed constant $C_0 \ge 1$.

### Non-Circular Parameterized Recursive Simulation

To avoid any circularity between the cutoff constant and the Proposition-5 simulation constant of $U$, we define a **single fixed** Turing machine $M^*_{\mathrm{rec}}$ (depending only on $k$, $M_{\mathrm{bit}}$, $U$, $c_R$, and $C_0$) that takes two integer parameters $(\kappa, \lambda) \in \mathbb{N}^2$ on its finite oracle $d = \langle n, s, j, \kappa, \lambda \rangle$ and implements two mutually recursive space-reusing procedures $\mathrm{Bit}^*(n, s, j, \kappa, \lambda; i, b)$ and $\mathrm{Ans}^*(n, s, j, \kappa, \lambda)$ via an explicit call stack. Let $\ell := \lceil \log_2(n + 2) \rceil$, and fix a single stack-frame overhead constant $c_1 \ge 1$ (depending only on $k, M_{\mathrm{bit}}, U, c_R, C_0$) large enough that a single frame storing $(n, s, j, i, \sigma)$, loop counters up to $\min(L_s, n^k) + 1$, and parameter words $(\kappa, \lambda)$ fits within $c_1 \ell$ cells whenever $|\mathrm{bin}(\kappa)| + |\mathrm{bin}(\lambda)| \le \ell$ and $\log_2 L_s \le \ell$.

Define the parameter-indexed integer bounds:
$$B_1 := W(n) + c_1 \ell, \qquad L_s := 2 \kappa B_s + \lambda \ell, \qquad R_s := c_R L_s + B_s + c_1 \ell, \qquad B_{s+1} := W(n) + R_s + c_1 \ell.$$

- **Procedure $\mathrm{Bit}^*(n, s, j, \kappa, \lambda; i, b)$:** Simulates $M_{\mathrm{bit}}$ on $\langle 0^n, s, \vec{a}^{(1)}, \dots, \vec{a}^{(s-1)}, j, i, b \rangle$ using at most $W(n)$ worktape cells. Whenever $M_{\mathrm{bit}}$ reads an input bit corresponding to $a^{(s')}_{j'}$ ($s' < s$), $\mathrm{Bit}^*$ saves $M_{\mathrm{bit}}$'s $W(n)$-cell state plus its frame metadata on the stack and invokes $\mathrm{Ans}^*(n, s', j', \kappa, \lambda)$, resuming once the single answer bit returns. Whenever the frame fits in $c_1 \ell$ cells, its peak space is at most $W(n) + \max_{s' < s} \mathrm{Space}(\mathrm{Ans}^*(s')) + c_1 \ell \le B_s$.
- **Procedure $\mathrm{Ans}^*(n, s, j, \kappa, \lambda)$:**
  1. Tests whether $|q^{(s)}_j| \le L_s$ by running $\mathrm{Bit}^*(n, s, j, \kappa, \lambda; i, *)$ for $i = 1, 2, \dots, \min(L_s, n^k) + 1$ in sequence (capping at $n^k + 1$ guarantees $i$ never exceeds the valid query-length range of $M_{\mathrm{bit}}$, since $M(0^n)$ runs in time $\le n^k$). If no $i \le \min(L_s, n^k) + 1$ accepts, then $|q^{(s)}_j| > L_s$ and $\mathrm{Ans}^*$ immediately returns `0` (`NO`).
  2. Otherwise, $|q^{(s)}_j| = m \le L_s$. $\mathrm{Ans}^*$ tests $q^{(s)}_j \in R_{KS_U}$ directly by enumerating all $(d', \sigma)$ with $|d'| + \sigma < m/2$: for each $(i, b)$, it first computes the true symbol $b^* \in \{0,1,*\}$ of $(q^{(s)}_j)_i$ via $\mathrm{Bit}^*(n, s, j, \kappa, \lambda; i, b^*)$ (freeing $\mathrm{Bit}^*$'s stack afterward, keeping only the outer loop state $(d', \sigma, i)$ of $\le L_s/2 + O(\ell)$ bits), and then simulates $U^{d'}(i, b)$ in space $\le c_R L_s$. Whenever the frame fits in $c_1 \ell$ cells, peak space is at most $\max(L_s/2 + B_s, c_R L_s) + c_1 \ell \le c_R L_s + B_s + c_1 \ell = R_s$.

Now $M^*_{\mathrm{rec}}$ and $c_1$ are **completely fixed** (independent of $\kappa, \lambda, n, s, j$). By ABKMR06 Definition 6 (Proposition 5), there exists a **fixed** constant $c^* := c_{M^*_{\mathrm{rec}}} \ge 1$ such that for all inputs $d = \langle n, s, j, \kappa, \lambda \rangle$, $U$ simulates $M^*_{\mathrm{rec}}$ with finite oracle $d'$ of length $|d'| \le |d| + c^*$ and space at most $c^* \cdot \mathrm{Space}(M^*_{\mathrm{rec}})$.

Now **fix** $\kappa := c^*$ and $\lambda := 10 k + 10$ (fixed integers independent of $n, s, j$). Let $A := 2 c_R c^* + 1$ and $C_2 := c_R \lambda + 2 c_1$ (fixed constants). Notice immediately that the pre-fixed $c_1 \ell$ frame-budget hypotheses hold for **all** sufficiently large $n$ and **all** $s \le r(n) = o(\log n) = o(\ell)$:
- $|\mathrm{bin}(c^*)| + |\mathrm{bin}(\lambda)| = O_{c^*, k}(1) \le \ell$;
- From the recurrence $B_{s+1} = A B_s + W(n) + C_2 \ell$, induction on $s \ge 1$ yields $B_s \le (A + 1)^{s - 1}(W(n) + C_2 \ell)$ and $R_s \le (A + 1)^s (W(n) + C_2 \ell)$, hence
  $$\log_2 L_s \le s \log_2(A + 1) + \log_2\big(2 c^*(W(n) + C_2 \ell) + \lambda \ell\big) = \tfrac{1}{4}\ell + o(\ell) < \ell,$$
  and $L_s = n^{1/4 + o(1)} < n^k$ (so $\min(L_s, n^k) = L_s$ for all large $n$).
- Using a standard self-delimiting binary tuple encoding for $d = \langle n, s, j, c^*, \lambda \rangle$ (with $1 \le s, j \le n^k$), we have $|d| \le (4k + 3) \ell + O_{c^*, k}(1)$, whence $2(|d| + c^*) \le (8k + 6)\ell + O_{c^*, k}(1) < (10k + 10)\ell = \lambda \ell$ holds for all sufficiently large $n$. *(Remark: even using only ABKMR06's weaker black-box inequality $KS_U(x) \le c^* KS_{M^*_{\mathrm{rec}}}(x)$ from p. 10 without invoking the $(i, b)$-independence of $d'$ in Proposition 5, setting $\lambda := (10k + 10) c^*$ after obtaining $c^*$ still yields $KS_U(q^{(s)}_j) \le c^*(|d| + B_s) < \frac{\lambda}{2}\ell + c^* B_s = L_s/2$ identically.)*

**Claim 4.1 (Exact Truthfulness by Induction on Round $s$).** *For all sufficiently large $n$ and every $s \in \{1, \dots, r(n)\}$:*
1. *For every $j \in [n^k]$, $i \le |q^{(s)}_j| + 1$, and $b \in \{0,1,*\}$, $\mathrm{Bit}^*(n, s, j, c^*, \lambda; i, b)$ accepts iff $(q^{(s)}_j)_i = b$ (where $q^{(s)}_j$ is the true Round-$s$ query of $M^{R_{KS_U}}(0^n)$), using space $\le B_s$.*
2. *For every $j \in [n^k]$, $\mathrm{Ans}^*(n, s, j, c^*, \lambda)$ returns the true bit $[q^{(s)}_j \in R_{KS_U}]$, using space $\le R_s$.*

*Proof.* By induction on $s$. For $s = 1$, $\mathrm{Bit}^*$ makes no recursive calls to $\mathrm{Ans}^*$, so (1) holds by correctness of $M_{\mathrm{bit}}$ and the $c_1 \ell$ frame check above. Assuming (1) holds at round $s$, the string $q^{(s)}_j$ is computed by the fixed TM $M^*_{\mathrm{rec}}$ with finite oracle $d = \langle n, s, j, c^*, \lambda \rangle$ in space $\le B_s$. By Proposition 5 applied to $M^*_{\mathrm{rec}}$,
$$KS_U(q^{(s)}_j) \le (|d| + c^*) + c^* B_s < \frac{\lambda}{2} \ell + c^* B_s = \frac{L_s}{2}.$$
Hence whenever $|q^{(s)}_j| > L_s = \min(L_s, n^k)$, we strictly have $KS_U(q^{(s)}_j) < L_s/2 < |q^{(s)}_j|/2$, so $q^{(s)}_j \notin R_{KS_U}$ and $\mathrm{Ans}^*$ returning `0` is exact. Whenever $|q^{(s)}_j| \le L_s$, $\mathrm{Ans}^*$ performs an exact decision of $q^{(s)}_j \in R_{KS_U}$. Thus (2) holds at round $s$, which immediately implies (1) at round $s + 1$. $\square$

### Space Bound and Contradiction (Without Requiring Space-Constructibility of $r(n)$)

To decide $0^n \in T$ without assuming that $r(n)$ is space-constructible, iterate $s = 0, 1, 2, \dots$: for each $s$, simulate $M_{\mathrm{done}}$ on $\langle 0^n, s, \vec{a}^{(1)}, \dots, \vec{a}^{(s)} \rangle$ (space $W(n)$), supplying each answer bit $a^{(s')}_j$ ($s' \le s$) on the fly via $\mathrm{Ans}^*(n, s', j, c^*, \lambda)$ (space $\le R_s$). Stop at the first $s = r^*$ for which $M_{\mathrm{done}}$ accepts; by truthfulness of $\mathrm{Ans}^*$ (Claim 4.1) and the round bound of $M$, necessarily $r^* \le r(n)$ is the exact number of oracle rounds made by $M^{R_{KS_U}}(0^n)$. Finally, simulate $M_{\mathrm{eval}}$ on $\langle 0^n, r^*, \vec{a}^{(1)}, \dots, \vec{a}^{(r^*)} \rangle$ using $\mathrm{Ans}^*$ on the fly. The total space is at most:
$$W(n) + R_{r^*} + O(\ell) \le W(n) + R_{r(n)} + O(\ell) \le (A + 1)^{r(n)} \cdot O(n^{1/4}) = (A + 1)^{o(\log n)} \cdot O(n^{1/4}) = n^{1/4 + o(1)} = o(n^{1/2}),$$
contradicting $T \notin \mathrm{DSPACE}(n^{1/2})$! Hence $\mathrm{P} \not\subseteq \bigcap_{\epsilon > 0} \mathrm{DSPACE}(n^\epsilon)$.

*Logspace corollary:* If $\mathrm{P} = \mathrm{L}$ and $\mathrm{DSPACE}(\log^2 n) \subseteq \mathrm{P}^{R_{KS_U}}_{r(n)\text{-}tt}$ with $r(n) = o(\log \log n)$, take a tally language $T \in \mathrm{DSPACE}(\log^2 n) \setminus \mathrm{DSPACE}((\log n)^{3/2})$. Then $W(n) = C_0 \log n$, so for all $s \le r(n) = o(\log \log n)$ we have $\log_2 L_s \le s \log_2(A+1) + O(\log \log n) = O(\log \log n) < \ell$ and $L_s < n^k$ for all large $n$. The identical $L_{\mathrm{done}}$-search and parameterized recurrence yield total space $(A + 1)^{o(\log \log n)} \cdot O(\log n) = (\log n)^{1 + o(1)} = o((\log n)^{3/2})$, contradiction. $\square$

---

## 5. Proof of Theorem 3 (Exact Query-Hit Equivalence for All Universal $U$)

Let $U$ be **any** universal Turing machine (whether in cell-space or bit-space). Recall from ABKMR06 Proposition 20, Theorem 14, Theorem 33, and Lemma 35(2) that for every universal $U$:
$$\mathrm{P}^{R_{KS_U}} \subseteq \mathrm{ZPP}^{R_{KS_U}} = \mathrm{BPP}^{R_{KS_U}} = \mathrm{PSPACE}.$$

- **(1) $\implies$ (4):** For each $n \ge 1$, Proposition 2.1 implies $|R_{KS_U} \cap \{0,1\}^n| \ge 2^n - (2^{\lceil n/2 \rceil} - 1) \ge 1$, so the lexicographically first string $y^*_n \in R_{KS_U} \cap \{0,1\}^n$ is well-defined. The language
  $$L_{\mathrm{lex}}(U) := \{ \langle 0^n, i \rangle : 1 \le i \le n \text{ and } (y^*_n)_i = 1 \}$$
  belongs to $\mathrm{DSPACE}(O(n)) \subseteq \mathrm{PSPACE}$ (iterate over $y \in \{0,1\}^n$ in lexicographic order and test $y \in R_{KS_U}$ in space $O(n)$). If $\mathrm{PSPACE} = \mathrm{P}^{R_{KS_U}}$, then $L_{\mathrm{lex}}(U) \in \mathrm{P}^{R_{KS_U}}$, so on input $0^n$ a deterministic $\mathrm{FP}^{R_{KS_U}}$ machine queries $\langle 0^n, 1 \rangle, \dots, \langle 0^n, n \rangle$ to $L_{\mathrm{lex}}(U)$ and outputs $y^*_n \in R_{KS_U} \cap \{0,1\}^n$.

- **(4) $\implies$ (3):** Given $f \in \mathrm{FP}^{R_{KS_U}}$ with $f(0^m) \in R_{KS_U} \cap \{0,1\}^m$ for all large $m$, for any $c \ge 1$ let $M_c^{R_{KS_U}}(0^n)$ compute $y := f(0^{n^c})$ and query $y$ to $R_{KS_U}$. Then $y$ is a `YES`-answered query of length $n^c$.

- **(3) $\implies$ (2):** Let $L \in \mathrm{BPP}^{R_{KS_U}} = \mathrm{ZPP}^{R_{KS_U}}$ be decided by a randomized oracle machine $N^{R_{KS_U}}$ running in time $n^d$. By ABKMR06 Theorem 14 (with $B$ complete for $\mathrm{DSPACE}(n)$) and Theorem 11, there exists a constant $\delta > 0$ (depending only on $U$) such that every string $q \in R_{KS_U}$ of length $m$ defines a Boolean function $f_q$ on $\lceil \log_2 m \rceil$ variables requiring $R_{KS_U}$-oracle circuits of size $\Omega(m^\delta)$ (since $R_{KS_U} \in \mathrm{P}^B$). Instantiate ABKMR06 Theorem 30 (`[IW97, KvM02]`) with $\epsilon := \delta/2$, obtaining fixed constants $(c_0, c'_0)$ (depending only on $\delta$) such that any truth table $f_q$ of length $m = N^{c_0}$ requiring $R_{KS_U}$-oracle circuits of size $m^{\delta/2}$ yields a pseudorandom generator $G^{\mathrm{IW97}}_{f_q} : \{0,1\}^{c'_0 \log N} \to \{0,1\}^N$ fooling every $R_{KS_U}$-oracle circuit of size $N$. Now fix the integer $c := \lceil 4 d c_0 \rceil + 1$ (which depends only on $d$ and $\delta$). By (3), this fixes a deterministic oracle machine $M_c^{R_{KS_U}}$ running in time $\le n^k$ (for a fixed constant $k \ge c$) that on input $0^n$ (for all large $n$) makes at least one `YES`-answered query $q \in R_{KS_U}$ of length $m = |q| \in [n^c, n^k]$. Setting $N := \lfloor m^{1/c_0} \rfloor$, for all large $n$ we have $N \ge n^{4d} \ge \mathrm{size}(C_x)$ (where $C_x$ is the $R_{KS_U}$-oracle circuit simulating $N^{R_{KS_U}}(x, \cdot)$ on length-$n$ inputs), while the number of seeds is $N^{c'_0} \le m^{c'_0 / c_0} \le n^{k c'_0 / c_0} = \mathrm{poly}(n)$ since $k$ is fixed once $c$ is fixed. On input $x \in \{0,1\}^n$, run $M_c^{R_{KS_U}}(0^n)$ to capture the first `YES`-answered query $q$ of length $\ge n^c$, then take the majority vote of $N^{R_{KS_U}}(x, G^{\mathrm{IW97}}_{f_q}(s))$ over all $N^{c'_0} = \mathrm{poly}(n)$ seeds $s$. This decides $L$ deterministically in $\mathrm{P}^{R_{KS_U}}$. Thus $\mathrm{ZPP}^{R_{KS_U}} = \mathrm{BPP}^{R_{KS_U}} = \mathrm{P}^{R_{KS_U}}$.

- **(2) $\implies$ (1):** Immediate from $\mathrm{PSPACE} = \mathrm{ZPP}^{R_{KS_U}}$ (ABKMR06 Corollary 36). $\square$

---

## 6. Proof of Theorem 4 (Failure of Symmetry of Information & Ronneburger's Extension Property)

Fix any rational $\epsilon \in (0, 1/20]$ and the base 2-worktape universal TM $V$ (Proposition 5, with $\{00, 11\}^* 01$ headers never starting with `10`, as in Section 3). For every integer $k \ge 3$, define four length scales:
$$n_k := 10^k + 1, \qquad 2 n_k = 2 \cdot 10^k + 2, \qquad m_k := 5 \cdot 10^k, \qquad I_k := \big[m_k + 1,\; m_k + \lfloor 0.85 m_k \rfloor\big].$$
Check pairwise disjointness across ALL $k \ge 3$: since $\lfloor 0.85 m_k \rfloor = 4.25 \cdot 10^k$, the maximum element of $I_k$ is $9.25 \cdot 10^k < 10^{k+1} + 1 = n_{k+1}$, so
$$n_k < 2 n_k < m_k < \min I_k \le \max I_k < n_{k+1}.$$
Hence the four families $\{n_k\}$, $\{2 n_k\}$, $\{m_k\}$, and $\bigcup_{k \ge 3} I_k$ are 100% pairwise disjoint!

For each $k \ge 3$:
- Let $(x_{n_k}, y_{n_k}) \in \{0,1\}^{n_k} \times \{0,1\}^{n_k}$ be the lexicographically first pair such that $KS_V(x_{n_k}) \ge \frac{9}{10} n_k$ and $KS_V(y_{n_k} \mid x_{n_k}) \ge \frac{9}{10} n_k$. Both exist by Proposition 2.1 (applied unconditionally and conditionally with $y_{\mathrm{aux}} = x_{n_k}$, since $2^{\lceil 0.9 n_k \rceil} - 1 < 2^{n_k}$ for $n_k \ge 1001$), and a fixed $k_1$-tape binary TM computes $(x_{n_k}, y_{n_k})$ from $k$ in space $c_{\mathrm{pair}} n_k + O(\log n_k)$ bits.
- Let $u_{m_k} \in \{0,1\}^{m_k}$ be the lexicographically first string with $KS_V(u_{m_k}) \ge \frac{9}{10} m_k$. It exists by Proposition 2.1 and is computed from $k$ by a fixed $k_1$-tape binary TM in space $c_{\mathrm{single}} m_k + O(\log m_k)$ bits.

Let $c_{\max} := \max(c_{\mathrm{pair}}, c_{\mathrm{single}})$ and choose tape-compression block size $B := \lceil 4 c_{\max} / \epsilon \rceil$. Construct the 2-worktape universal TM $U'$ with fixed finite alphabet $|\Gamma_{U'}| = |\Gamma_V| + (3^B \cdot 2)^{2 k_1}$ via the identical non-shifting `100`/`101` dispatch of Section 3.3 (inspecting $d_1, d_2, d_3$ using cells $\{1, 2\}$ of the $d$-oracle tape, erasing them, and restoring the head before dispatch):
- **Mode 0 (all $d$ NOT starting with `10`):** Executes $V^{A, d, y_{\mathrm{aux}}}(x)$ verbatim on $\Gamma_V \subset \Gamma_{U'}$ with zero address shifting.
- **Mode 1A ($d = 100 \circ \mathrm{bin}(k)$, $k \ge k_0$):** Computes $(x_{n_k}, y_{n_k})$ on worktape 1 via folded Hartmanis–Stearns tape compression in $\le \frac{\epsilon}{2} n_k + O(1)$ cells and outputs the length-$2 n_k$ string $x_{n_k} y_{n_k}$ (ignoring $A$ and $y_{\mathrm{aux}}$).
- **Mode 1B ($d = 101 \circ 1^k 0 \circ y$, $k \ge k_0$, $1 \le |y| \le \lfloor 0.85 m_k \rfloor$):** Computes $u_{m_k}$ on worktape 1 in $\le \frac{\epsilon}{2} m_k + O(1)$ cells and outputs the length-$(m_k + |y|)$ string $u_{m_k} y$ (reading bit $i > m_k$ directly from $y$ inside $d$ in $O(\log m_k)$ space, ignoring $A$ and $y_{\mathrm{aux}}$).
- **Invalid `10`-prefixed $d$:** Reject all inputs.

By the identical proof of Lemma 3.3, $U'$ is universal (satisfying ABKMR06 Definition 6 verbatim on persistent read-write oracle tapes, and hence also Ronneburger 2004 Definition 3.17 for $KS$-optimality), and for every string $w$ and every auxiliary string $y_{\mathrm{aux}}$ such that $w \notin \mathrm{Im}(\text{Mode 1A} \cup \text{Mode 1B})$, $KS_{U'}(w \mid y_{\mathrm{aux}}) \ge KS_V(w \mid y_{\mathrm{aux}})$.

Now verify both parts for all sufficiently large $k \ge k_0$:
1. **Part (1):** Every output of Mode 1A has length $2 n_{k'}$, and every output of Mode 1B has length in $I_{k'}$. Because $n_k \notin \{2 n_{k'}\} \cup \bigcup_{k'} I_{k'}$, neither $x_{n_k}$ nor $y_{n_k}$ is in $\mathrm{Im}(\text{Mode 1A} \cup \text{Mode 1B})$. Thus $KS_{U'}(x_{n_k}) \ge KS_V(x_{n_k}) \ge \frac{9}{10} n_k$ and $KS_{U'}(y_{n_k} \mid x_{n_k}) \ge KS_V(y_{n_k} \mid x_{n_k}) \ge \frac{9}{10} n_k$. Meanwhile, Mode 1A produces $x_{n_k} y_{n_k}$ with $|d| = 3 + |\mathrm{bin}(k)| = O(\log \log n_k)$ and space $\le \frac{\epsilon}{2} n_k + O(\log n_k)$, so $KS_{U'}(x_{n_k} y_{n_k}) \le \epsilon n_k$ for all sufficiently large $k$.
2. **Part (2):** Since $m_k \notin \{2 n_{k'}\} \cup \bigcup_{k'} I_{k'}$, $KS_{U'}(u_{m_k}) \ge KS_V(u_{m_k}) \ge \frac{9}{10} m_k > m_k / 2$, so $u_{m_k} \in R_{KS_{U'}}$. For every $b \in [1, \lfloor 0.85 m_k \rfloor]$ and every $y \in \{0,1\}^b$, Mode 1B produces $u_{m_k} y$ with $|d| = b + k + 4 = b + O(\log m_k)$ and space $\le \frac{\epsilon}{2} m_k + O(\log m_k)$. Thus for all sufficiently large $k$:
   $$KS_{U'}(u_{m_k} y) \le \epsilon m_k + b + O(\log m_k).$$
   Since $\epsilon \le 1/20$ and $b \le 0.85 m_k$, we have $20(\epsilon m_k + b) \le m_k + 20 b$, while $20 \cdot \frac{m_k + b}{2} = 10 m_k + 10 b$, and $(10 m_k + 10 b) - (m_k + 20 b) = 9 m_k - 10 b \ge 0.5 m_k \gg O(\log m_k)$. Hence $KS_{U'}(u_{m_k} y) < (m_k + b)/2$, so $u_{m_k} y \notin R_{KS_{U'}}$. $\square$

---

## 7. Discussion of Open Boundaries: Bit-Space, Universal Quantification, and Relativization

1. **Bit-Weighted Space Barrier:** If space is defined in exact bits ($s_{\mathrm{bits}} = s_{\mathrm{cells}} \cdot \lceil \log_2 |\Gamma_U| \rceil$), then Tape Compression no longer shrinks the space cost of computing $\omega_{1..K}$. In our beacon architecture, any string $q$ queried by $M$ from a known prefix $p$ of length $k$ has literal Mode-0 description length $k + O(\log |q|)$, forcing $|q|/2 \le k$ (threshold $\le k$). Even if Mode 0 multiplies $V$'s space by a large constant $C$, Mode 1 must compute $\omega_{1..k}$ in binary bit-space $s_1 < k$ while guaranteeing that $\omega_{1..k}$ cannot be computed by $V^d$ with advice $|d| < \frac{3}{4} k$ and space $s_V < \frac{3}{4C} k$—an unconditional separation of $\mathrm{DSPACE}(0.4 \cdot 2^\ell)$ from $\mathrm{DSPACE}(\epsilon \cdot 2^\ell) / (0.75 \cdot 2^\ell)$ that currently lies beyond known diagonalization techniques (since enumerating $0.75 \cdot 2^\ell$-bit advice strings itself uses $0.75 \cdot 2^\ell$ bits of space).
2. **Relativization Subtlety:** In ABKMR06 (§1, p. 3), the authors ask whether $\mathrm{PSPACE} = \mathrm{ZPP}^{R_{KS}}$ relativizes. Our beacon analysis reveals a striking relativization obstruction: relative to a random oracle $A$, the *unrelativized* beacon sequence $\omega$ remains $KS^A_V$-incompressible with probability $1 - 2^{-\Omega(n)}$, allowing $U$ to recover $\omega_{1..10n}$ without querying $A$ and then decide $L_A(x) = \bigoplus_{|y|=n} A(x, y)$ in Mode 2 using only $2n \ll 7.5n$ cells on the oracle tape. Conversely, against an arbitrary oracle $A$ that compresses unrelativized $\mathrm{ESPACE}$ into $O(\log n)$ oracle queries, the oracle tape (whose binary query alphabet cannot be tape-compressed) forces any $KS^A_V$-diagonalization to visit $\Omega(m/2)$ oracle-tape cells. Separating $\mathrm{PSPACE}^A$ from $\mathrm{P}^{A, R_{KS^A_U}}$ (or $\mathrm{BPP}^{A, R_{KS^A_U}}$) for a fixed bit-space universal machine $U$ also runs into the length-$n^k$ exhaustive-scan obstruction: a time-$n^k$ oracle machine can query $R_{KS^A_U}$ at length $m = n^k$, giving $U^A$ space $n^k/2 \gg n$ to exhaustively scan $A$ at length $n$. Resolving whether $\mathrm{PSPACE}^A \subseteq \mathrm{ZPP}^{A, R_{KS^A_U}}$ or $\mathrm{PSPACE} \subseteq \bigcap_U \mathrm{P}^{R_{KS_U}}$ holds remains an attractive open direction.

---

## 8. Mechanical Verification (`verify.py`)

The companion script [verify.py](file:///home/antigravity/kolinhuang0427/open-math/targets/allender-2002-pspace-rks/verify.py) (pure Python standard library, zero `float`/`complex`/`ast.Div`/negative `ast.Pow`, verified under `python -W error`) mechanically certifies:
- **Suite 0:** Self-AST purity and 7 negative AST detection tests.
- **Suite 1 (Theorem 1):** Exact integer cardinality bounds for Lemma 3.1 ($r \in [8, 15]$ by exact big-int shifts and $r \in [8, 500]$ by exact exponent verification), exact trailing-zero and $\bmod\; 4$ length-disjointness for $r \in [8, 500]$, exhaustive delimiter injectivity for $K = 64$, truncation horizon $2^{R(t)} \le 64t + 256$ and telescoping martingale bound for $t \in [0, 1000]$, general rational threshold parameters $\alpha \in \{1/4, 1/3, 1/2, 2/3, 3/4, 9/10\}$, AND a complete end-to-end finite-scale construction on $K = 8 \to 16$ checking exact martingale conservation $\widetilde{W}(p0) + \widetilde{W}(p1) = 2\widetilde{W}(p)$, all 5 conditions of $B_r$, membership of every prefix $\omega_{1..n} \in R_{KS_U}$ ($n \in [8, 16]$), exact doubling-beacon recovery, and 7/7 exact Mode-2 decisions on $Q$ (including trailing-zero collision pairs).
- **Suite 2 (Theorem 2):** Exact parameterized non-circular space recurrence bounds across $(\kappa, c_R, W, \log n)$, exact integer $o(\log n)$ round-bound dominance for $r(n) = \lfloor \log_2 n / \log_2 \log_2 n \rfloor$, and a concrete 3-round adaptive query-pruning simulation.
- **Suite 3 (Theorem 3):** Finite-scale density $\ge 1/2$, lex-first search witness, and exact distinguishing advantage $\ge 1/2$ against a low-space PRG.
- **Suite 4 (Theorem 4):** Exact disjointness and strict threshold-slack inequalities across all $k \in [3, 100]$, plus a finite-scale end-to-end witness certifying both multiplicative Symmetry-of-Information failure and complete Ronneburger block-extension failure across all 30 extensions $b \in \{1, 2, 3, 4\}$.
