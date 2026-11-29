# Resolution of Fortnow–Lutz–Mayordomo (2009/2012) Conjecture 6.6

## 1. Primary Source and Exact Statement

- **Primary Source:** Lance Fortnow, Jack H. Lutz, and Elvira Mayordomo, *"Inseparability and Strong Hypotheses for Disjoint NP Pairs"*, `arXiv:0902.2674v2` (`section6.tex`, ll. 163–180) and `arXiv:0902.2674v4` (`section6short.tex`, ll. 54–70; *STACS 2010*, pp. 395–404); journal version in *Theory of Computing Systems* **51**(2):229–247 (2012), `DOI:10.1007/s00224-011-9326-7`, **Conjecture 6.6**.
- **Exact Verbatim Statement (`arXiv:0902.2674v4/section6short.tex`, ll. 54–70):**

  > **Conjecture.** There exists an oracle $H$ relative to which $\mu(\mathrm{NP}\mid\mathrm{EXP}) \neq 0$ but $\mu(\mathrm{disjNP}\mid\mathrm{disjEXP}) = 0$.
  >
  > *(Followed by their proposed candidate oracle $H = K \oplus R$, where $K$ is $\mathrm{PSPACE}$-complete and $R$ is a random oracle.)*

- **Result Proved Here:** We prove Conjecture 6.6 **affirmatively** for Fortnow, Lutz, and Mayordomo's exact proposed oracle $H = K \oplus R$ (with $K := \mathrm{TQBF}$ and Lebesgue-almost every oracle $R \subseteq \{0, 1\}^*$). In fact, we prove the stronger statement that for almost every $R$:
  1. For every integer $k \ge 2$, $\mathrm{NP}^{K\oplus R}$ contains a $2^{(\log N)^k}$-random language $L_{R, k}$ (hence $\mu(\mathrm{NP}^{K\oplus R}\mid\mathrm{EXP}^{K\oplus R}) \neq 0$ directly by definition, with a completely self-contained proof).
  2. $\mu_{\mathrm{p}}^{K\oplus R}(\mathrm{disjNP}^{K\oplus R}) = 0$, and hence $\mu(\mathrm{disjNP}^{K\oplus R}\mid\mathrm{disjEXP}^{K\oplus R}) = 0$, witnessed by a single $O(N^2)$-time (`p`-computable) pair martingale $d^{K\oplus R}$.

The key technical engine in Part II is the **$2W$-Round Markov–Dual-BKR Witness-Querying Theorem** (Theorem 4.4), which combines Kahn–Saks–Smyth's Dual BKR inequality (deduced here directly from Reimer's Butterfly Theorem) with an exact deterministic hit-count bound ($\le W$ hits on any canonical $W$-term) and Markov's inequality over $2W$ rounds. This completely eliminates the naive $O(W\cdot \varepsilon)$ union-bound blowup under constant-$\varepsilon$ overlap, yielding a constant stopping probability and positive per-round log-capital drift uniform in $W$. Combined with a super-doubly-exponential length tower $n_r = 2^{2^{r^2}}$, Bazzi–Razborov $W^3$-wise independent DNF counting inside $K = \mathrm{TQBF}$, Lévy's $0$–$1$ law, and Azuma–Hoeffding concentration, this yields a single `p`-computable pair martingale succeeding on all of $\mathrm{disjNP}^{K\oplus R}$ for almost every $R$.

---

## 2. Preliminaries and Exact Definitions

We follow the exact definitions and notation of `arXiv:0902.2674v4` (`section2.tex` and `section5short.tex`), relativized to an oracle $H \subseteq \{0,1\}^*$.

1. **String Enumeration:** Let $s_0, s_1, s_2, \ldots$ be the standard length-lexicographic enumeration of $\{0,1\}^*$ ($s_0 = \lambda, s_1 = 0, s_2 = 1, s_3 = 00, \ldots$), and write $\mathrm{ind}(x) \in \mathbb{N}$ for the unique index with $s_{\mathrm{ind}(x)} = x$. For every $n \ge 0$, the first string of length $n$ is $0^n$, with
   $$\mathrm{ind}(0^n) = \sum_{j=0}^{n-1} 2^j = 2^n - 1.$$
   For a string $w \in \Sigma^*$ of length $N = |w|$, $w[i]$ denotes its $i$-th symbol ($0 \le i < N$) and $w = w[0..N-1]$.
2. **The Oracle $H = K \oplus R$:** Fix $K := \mathrm{TQBF} \subseteq \{0, 1\}^*$, the standard $\mathrm{PSPACE}$-complete language of true fully quantified Boolean formulas. Recall that $K$ is decidable by a deterministic Turing machine in linear space $O(|q|)$ (standard depth-first evaluation over quantifiers). For any oracle $R \subseteq \{0, 1\}^*$, define the disjoint join
   $$H := K \oplus R := \{0q : q \in K\} \cup \{1q : q \in R\}.$$
   (In particular, $\lambda \notin H$, every query $0q$ accesses $K$, and every query $1q$ accesses $R$.) We endow the space $\{0, 1\}^{\{0,1\}^*}$ of oracles $R$ with the standard uniform Lebesgue product probability measure $\Pr_R$, under which the bits $\{R(q) : q \in \{0,1\}^*\}$ are i.i.d. $\mathrm{Bern}(1/2)$.
3. **Measure in $\mathrm{EXP}^H$ (`section2.tex`, Definition 2.1):** Identify a language $L \subseteq \{0,1\}^*$ with its characteristic sequence $L[N] = \mathbf{1}[s_N \in L]$. A *martingale* is a function $d : \{0, 1\}^* \to [0, \infty)$ satisfying
   $$d(w) = \frac{d(w0) + d(w1)}{2} \qquad \text{for all } w \in \{0, 1\}^*.$$
   It *succeeds* on $L$ if $\limsup_{N \to \infty} d(L[0..N-1]) = \infty$. A martingale $d$ is *(exactly) $t(N)$-computable relative to $H$* if its values are rational and computable by a deterministic oracle Turing machine with oracle $H$ in time $t(|w|)$. It is $\mathrm{p}^H$-computable if $t(N) = N^{O(1)}$, and $\mathrm{p}_2^H$-computable if $t(N) = 2^{(\log_2 N)^{O(1)}}$ (for $N \ge 2$). A class $X$ has $\mathrm{p}_2^H$-measure $0$ ($\mu_{\mathrm{p}_2}^H(X) = 0$) if a single $\mathrm{p}_2^H$-computable martingale succeeds on every $L \in X$; and $\mu(\mathrm{NP}^H \mid \mathrm{EXP}^H) = 0$ iff $\mu_{\mathrm{p}_2}^H(\mathrm{NP}^H \cap \mathrm{EXP}^H) = 0$. Since $\mathrm{NP}^H \subseteq \mathrm{EXP}^H$, $\mu(\mathrm{NP}^H \mid \mathrm{EXP}^H) \neq 0 \iff \mu_{\mathrm{p}_2}^H(\mathrm{NP}^H) \neq 0$.
4. **Measure in $\mathrm{disjEXP}^H$ (`section5short.tex`, Notation & Definitions):** Each disjoint pair $(A, B)$ ($A \cap B = \emptyset$) is coded as the infinite ternary sequence $T \in \{-1, 0, 1\}^\infty$ with $T[N] = 1$ if $s_N \in A$, $T[N] = -1$ if $s_N \in B$, and $T[N] = 0$ if $s_N \notin A \cup B$. A *pair martingale* is a function $d : \{-1, 0, 1\}^* \to [0, \infty)$ satisfying
   $$d(w) = \frac{1}{4}\,d(w0) + \frac{3}{8}\,d(w1) + \frac{3}{8}\,d(w(-1)) \qquad \text{for all } w \in \{-1, 0, 1\}^*.$$
   It *succeeds* on $(A, B)$ if $\limsup_{N \to \infty} d(T[0..N-1]) = \infty$. A class $X$ of disjoint pairs has $\mathrm{p}^H$-measure $0$ (resp. $\mathrm{p}_2^H$-measure $0$) if there is a single $\mathrm{p}^H$-computable (resp. $\mathrm{p}_2^H$-computable) pair martingale succeeding on every $(A, B) \in X$. By definition, $\mu(\mathrm{disjNP}^H \mid \mathrm{disjEXP}^H) = 0$ iff $\mu_{\mathrm{p}_2}^H(\mathrm{disjNP}^H \cap \mathrm{disjEXP}^H) = \mu_{\mathrm{p}_2}^H(\mathrm{disjNP}^H) = 0$. Every $\mathrm{p}^H$-computable pair martingale is automatically $\mathrm{p}_2^H$-computable.

---

## 3. Part I: $\mu(\mathrm{NP}^{K\oplus R} \mid \mathrm{EXP}^{K\oplus R}) \neq 0$ for Almost Every $R$

We give a completely self-contained proof that for every fixed integer $k \ge 2$ and almost every $R$, $\mathrm{NP}^{K\oplus R}$ contains a language $L_{R, k}$ on which no $2^{(\log_2 N)^k}$-time $(K \oplus R)$-oracle martingale succeeds. Intersecting over all $k \ge 2$ immediately yields $\mu(\mathrm{NP}^{K\oplus R}\mid\mathrm{EXP}^{K\oplus R}) \neq 0$ directly from Definition 2.1, without needing to invoke external relativization of Lemma 2.1 or Kautz–Miltersen as a black box.

### Lemma 3.1 (Explicit Witness Count and Prefix-Free Test Language $L_{R, k}$)

Fix an integer $k \ge 2$. For each integer $n \ge 1$, set $L := L(k, n) := n^{k+1}$ and define the explicit integer
$$M_{k, n} := \sum_{j=1}^{L} \left\lfloor \frac{2^{L - j}}{j} \right\rfloor.$$
For any string $x \in \{0, 1\}^n$ ($n \ge 1$), any $y \in \{0, 1, \ldots, M_{k, n} - 1\}$, and any $i \in \{1, \ldots, L\}$, define the binary encoding
$$\langle x, y, i \rangle_k := \mathrm{pf}(x) \cdot \mathrm{bin}_L(y) \cdot \mathrm{bin}_{\lceil\log_2(L+1)\rceil}(i),$$
where $\mathrm{pf}(x_1 \cdots x_n) := x_1 x_1 x_2 x_2 \cdots x_n x_n 01$ and $\mathrm{bin}_b(m)$ is the $b$-bit binary representation of $m$. Define
$$L_{R, k} := \Big\{ x \in \{0, 1\}^+ : \exists\, y \in \{0, 1, \ldots, M_{k, |x|} - 1\}\ \forall\, i \in \{1, \ldots, |x|^{k+1}\},\ R(\langle x, y, i \rangle_k) = 1 \Big\}.$$
Then:
1. $2^L \ln 2 - L - 1 \le M_{k, n} \le 2^L \ln 2 < 2^L$, and $M_{k, n}$ is computable in deterministic time $\mathrm{poly}(n)$.
2. The encoding $(x, y, i) \mapsto \langle x, y, i \rangle_k$ is injective over all $x \in \{0,1\}^+$, $0 \le y < M_{k, |x|}$, $1 \le i \le |x|^{k+1}$, and has length $O(n^{k+1})$. Thus the blocks $B_x := \{\langle x, y, i \rangle_k : 0 \le y < M_{k, |x|},\ 1 \le i \le |x|^{k+1}\}$ are pairwise disjoint across distinct $x \in \{0,1\}^+$, and $L_{R, k} \in \mathrm{NP}^{K\oplus R} \subseteq \mathrm{EXP}^{K\oplus R}$.
3. For every integer $t$ with $0 \le t \le M_{k, n}$ and $(L + 2 + t) 2^{-L} \le \frac{1}{2}$,
   $$\left| \big(1 - 2^{-L}\big)^{M_{k, n} - t} - \frac{1}{2} \right| \le (L + 2 + t)\, 2^{-L}.$$

**Proof.**
1. By the Taylor expansion $\ln 2 = \sum_{j=1}^{\infty} \frac{1}{j 2^j}$, the upper bound is immediate since $\lfloor 2^{L-j}/j \rfloor \le 2^{L-j}/j$ for each $j$ and $\ln 2 < 1$. For the lower bound, each of the $L$ floor operations loses strictly less than $1$, and the truncated tail satisfies
   $$\sum_{j=L+1}^{\infty} \frac{2^L}{j 2^j} \le \frac{1}{L+1} \sum_{r=1}^{\infty} 2^{-r} = \frac{1}{L+1} \le 1,$$
   giving $M_{k, n} \ge 2^L \ln 2 - L - 1$. Computing $M_{k, n}$ performs $L = n^{k+1}$ exact divisions of $L$-bit integers by $j \le L$, taking $O(L^3) = \mathrm{poly}(n)$ deterministic time.
2. Given $\langle x, y, i \rangle_k$, reading pairs of bits left-to-right until the first pair `01` uniquely recovers $x$ and hence $n = |x|$ and $L = n^{k+1}$; the next $L$ bits uniquely recover $y$ (well-defined since $0 \le y < M_{k, n} < 2^L$), and the final $\lceil \log_2(L+1) \rceil$ bits uniquely recover $i$. Thus the encoding is injective of length $2n + 2 + L + \lceil \log_2(L+1) \rceil = O(n^{k+1})$. An $\mathrm{NP}^{K\oplus R}$ machine on input $x \in \{0,1\}^n$ computes $M_{k, n}$ deterministically, guesses $y \in \{0, \ldots, M_{k, n}-1\}$ (length $L = n^{k+1}$), and verifies $1\langle x, y, i \rangle_k \in H$ for all $1 \le i \le L$ in $\mathrm{poly}(n)$ time.
3. Let $u := 2^{-L} \in (0, 1/2]$ and $K := M_{k, n} - t$. Since $-u - u^2 \le -u - \frac{u^2}{2(1-u)} \le \ln(1 - u) \le -u$ for all $u \in (0, 1/2]$, we have
   $$\frac{1}{2}\, e^{\ln 2 - u K - u^2 K} \le (1 - u)^K \le \frac{1}{2}\, e^{\ln 2 - u K}.$$
   By (1), $\ln 2 - u K = (\ln 2 - u M_{k, n}) + u t \le (L + 1 + t) u$, and $u K + u^2 K - \ln 2 \le u M_{k, n} + u^2 M_{k, n} - \ln 2 \le u^2 \cdot (2^L \ln 2) = (\ln 2) u < u$. Setting $\eta := (L + 2 + t) u \le \frac{1}{2}$, both exponents lie in $[-\eta, \eta]$. For $\eta \in [0, 1/2]$, $e^\eta - 1 = \eta + \sum_{j=2}^\infty \frac{\eta^j}{j!} \le \eta\big(1 + \frac{\eta}{2(1-\eta)}\big) \le \frac{3}{2}\eta \le 2\eta$ and $1 - e^{-\eta} \le \eta \le 2\eta$. Multiplying by $\frac{1}{2}$ gives $|(1-u)^K - \frac{1}{2}| \le \eta = (L + 2 + t) 2^{-L}$. $\square$

### Theorem 3.2 (Self-Contained Supermartingale Proof of $\mu(\mathrm{NP}^{K\oplus R} \mid \mathrm{EXP}^{K\oplus R}) \neq 0$)

For Lebesgue-almost every oracle $R \subseteq \{0, 1\}^*$, for every integer $k \ge 2$, no $2^{(\log_2 N)^k}$-computable $(K \oplus R)$-oracle martingale succeeds on $L_{R, k}$. Consequently, for almost every $R$, $\mu(\mathrm{NP}^{K\oplus R} \mid \mathrm{EXP}^{K\oplus R}) \neq 0$.

**Proof.**
Fix an integer $k \ge 2$ and any deterministic oracle Turing machine $M_d$ clocked to run in time at most $T_k(N) := 2^{\lceil \log_2 \max(N, 2) \rceil^k} + k$ on inputs of length $N$. (Every $2^{(\log_2 N)^k}$-computable $(K\oplus R)$-oracle martingale is computed by such a clocked machine $M_d$, for some $k \ge 2$.) Since the collection of all pairs $(M_d, k)$ is countable, it suffices to prove that for fixed $(M_d, k)$, almost surely $M_d^{K\oplus R}$ either fails to compute a valid martingale or satisfies $\sup_N M_d^{K\oplus R}(L_{R, k}[0..N-1]) < \infty$.

**Step 1 (Canonical Martingale Wrapper).** For every oracle $R$, define a valid nonnegative martingale $\widetilde{d}^{K\oplus R} : \{0,1\}^* \to [0, \infty)$ inductively by $\widetilde{d}^{K\oplus R}(\lambda) := 1$, and for each $w \in \{0,1\}^*$: compute $v = M_d^{K\oplus R}(w)$, $v_0 = M_d^{K\oplus R}(w0)$, $v_1 = M_d^{K\oplus R}(w1)$ (interpreting malformed outputs as invalid); if $v, v_0, v_1 \in \mathbb{Q}_{\ge 0}$ satisfy $v > 0$ and $\frac{v_0 + v_1}{2} = v$, set $\widetilde{d}^{K\oplus R}(wb) := \widetilde{d}^{K\oplus R}(w)\cdot (v_b / v)$ for $b \in \{0, 1\}$; otherwise set $\widetilde{d}^{K\oplus R}(wb) := \widetilde{d}^{K\oplus R}(w)$. Then for *every* $R$, $\widetilde{d}^{K\oplus R}$ is a valid nonnegative martingale with $\widetilde{d}(\lambda) = 1$, and whenever $M_d^{K\oplus R}$ computes a valid martingale with $M_d^{K\oplus R}(\lambda) > 0$, we have $\widetilde{d}^{K\oplus R}(w) = M_d^{K\oplus R}(w) / M_d^{K\oplus R}(\lambda)$ for all $w$ (while if $M_d^{K\oplus R}(\lambda) = 0$, a valid nonnegative martingale is identically $0$ and never succeeds).

**Step 2 (Adaptive Query Filtration $\mathcal{F}_N$).** Define an increasing sequence of $\sigma$-algebras $\mathcal{F}_0 \subseteq \mathcal{F}_1 \subseteq \mathcal{F}_2 \subseteq \cdots$ generated by an explicit adaptive query process on $R$:
- $\mathcal{F}_0$ reveals every bit $R(q)$ for $q \notin \bigcup_{x \in \{0,1\}^+} B_x$, together with every bit of $R$ queried during the deterministic runs $M_d^{K\oplus R}(\lambda), M_d^{K\oplus R}(0), M_d^{K\oplus R}(1)$.
- Given $\mathcal{F}_N$ ($N \ge 0$), which determines $L_{R, k}[0..N-1]$ as well as $\widetilde{d}^{K\oplus R}(L_{R, k}[0..N-1]b)$ for $b \in \{0, 1\}$, we form $\mathcal{F}_{N+1}$ by: (i) revealing all bits of the block $B_{s_N}$ (for $N = 0$, $s_0 = \lambda \notin L_{R, k}$ deterministically, so nothing is revealed in (i)), which determines $L_{R, k}[N]$; and (ii) running $M_d^{K\oplus R}(L_{R, k}[0..N]0)$ and $M_d^{K\oplus R}(L_{R, k}[0..N]1)$ and revealing every bit of $R$ queried during those two runs.

By construction, every atom of $\mathcal{F}_N$ is a cylinder set fixing the queried bits and the blocks $B_{s_1}, \ldots, B_{s_{N-1}}$ while leaving all unqueried bits of $B_{s_N}$ unconstrained; hence conditioned on $\mathcal{F}_N$, all unqueried bits of $B_{s_N}$ are i.i.d. $\mathrm{Bern}(1/2)$. Moreover, for any $N \ge 1$ with $n := |s_N|$ (so $2^n - 1 \le N \le 2^{n+1} - 2$ and $\lceil \log_2 \max(N+1, 2) \rceil \le n + 1$), the total number of queries to $R$ made across all runs generating $\mathcal{F}_N$ is at most
$$Q(N) := 3 T_k(1) + \sum_{M=1}^{N} 2 T_k(M + 1) \le 3 (N + 1)\, \big(2^{(n+1)^k} + k\big).$$

**Step 3 (Chronological Touched-Witness Bound).** For $N \ge 1$ ($n = |s_N|$), let $T_N \subseteq \{0, \ldots, M_{k, n} - 1\}$ be the $\mathcal{F}_N$-measurable set of witness indices $y$ for which at least one query $\langle s_N, y, i \rangle_k \in B_{s_N}$ was made during the generation of $\mathcal{F}_N$, so $|T_N| \le Q(N)$. Define the events
$$G_N := \Big\{ \exists\, y \in T_N\ \forall\, i \in \{1, \ldots, n^{k+1}\},\ R(\langle s_N, y, i \rangle_k) = 1 \Big\}, \qquad U_N := \Big\{ \exists\, y \in \{0, \ldots, M_{k, n}-1\} \setminus T_N\ \forall\, i,\ R(\langle s_N, y, i \rangle_k) = 1 \Big\},$$
and let $p_{\mathrm{hit}}(\mathcal{F}_N) := \Pr[G_N \mid \mathcal{F}_N]$. To bound $\mathbb{E}[p_{\mathrm{hit}}(\mathcal{F}_N)] = \Pr[G_N]$, list the elements of $T_N$ in the chronological order $y_1, y_2, \ldots, y_{|T_N|}$ in which they are *first* queried by the deterministic adaptive process generating $\mathcal{F}_N$. For each $j \in \{1, \ldots, Q(N)\}$, let $E_{N, j}$ be the event that $|T_N| \ge j$ and all $n^{k+1}$ bits of $y_j$ equal $1$. Immediately prior to the query that first touches $y_j$, the query transcript is a cylinder leaf $\tau_j$ which uniquely determines the index $y_j$ and has queried *none* of the $n^{k+1}$ bits $\{\langle s_N, y_j, i \rangle_k : 1 \le i \le n^{k+1}\}$. Thus $\Pr[E_{N, j} \mid \tau_j] = 2^{-n^{k+1}}$, so $\Pr[E_{N, j}] \le 2^{-n^{k+1}}$, and by a union bound over $j = 1, \ldots, Q(N)$,
$$\mathbb{E}\big[p_{\mathrm{hit}}(\mathcal{F}_N)\big] = \Pr[G_N] = \Pr\left[\bigcup_{j=1}^{Q(N)} E_{N, j}\right] \le Q(N)\, 2^{-n^{k+1}}.$$

**Step 4 (Stopped Supermartingale Convergence).** Choose $n_0(k) \ge 4$ large enough that for all $n \ge n_0(k)$ (writing $L := n^{k+1}$ and noting $N \le 2^{n+1} - 2$ whenever $|s_N| = n$):
$$Q(N) \le 2^{L / 4}, \qquad L + 2 + Q(N) \le 2^{L / 2}, \qquad \text{and} \qquad 2^n \cdot 4 \cdot 2^{-L/2} \le 2^{-n}.$$
(These hold for all sufficiently large $n$ since $k \ge 2$ implies $L = n^{k+1}$ strictly dominates $(n+1)^k + n + 3$.) For any starting threshold $N_0 \ge 2^{n_0(k)}$, define the $\mathcal{F}_N$-stopping time
$$\tau := \inf\Big\{ N \ge N_0 : p_{\mathrm{hit}}(\mathcal{F}_N) > 2^{-|s_N|^{k+1} / 2} \Big\}.$$
By Markov's inequality and Step 3, for every $N \ge N_0$ with $n = |s_N| \ge n_0(k)$ and $L = n^{k+1}$,
$$\Pr\Big[ p_{\mathrm{hit}}(\mathcal{F}_N) > 2^{-L/2} \Big] \le 2^{L/2}\, \mathbb{E}\big[p_{\mathrm{hit}}(\mathcal{F}_N)\big] \le Q(N)\, 2^{-L/2} \le 2^{-L/4}.$$
Summing over all $N \ge N_0$ (at most $2^n$ strings of each length $n \ge \lfloor \log_2 N_0 \rfloor$) gives
$$\Pr[\tau < \infty] \le \sum_{n \ge \lfloor \log_2 N_0 \rfloor} 2^n \cdot 2^{-n^{k+1}/4} \xrightarrow[N_0 \to \infty]{} 0.$$
Now consider any $N \ge N_0$ on the $\mathcal{F}_N$-measurable event $\{N < \tau\}$. Since $G_N$ and $U_N$ depend on disjoint sets of witness indices $y$, they are conditionally independent given $\mathcal{F}_N$, with $\Pr[G_N \mid \mathcal{F}_N] = p_{\mathrm{hit}}(\mathcal{F}_N) \le 2^{-L/2}$ and $\Pr[U_N \mid \mathcal{F}_N] = 1 - (1 - 2^{-L})^{M_{k, n} - |T_N|}$. By Lemma 3.1(3) (applicable since $|T_N| \le Q(N) \le 2^{L/4}$, so $(L + 2 + |T_N|) 2^{-L} \le 2^{-L/2} \le \frac{1}{2}$),
$$\left| \Pr[U_N \mid \mathcal{F}_N] - \frac{1}{2} \right| \le 2^{-L/2}.$$
Hence $q_N := \Pr[s_N \in L_{R, k} \mid \mathcal{F}_N] = \Pr[U_N \mid \mathcal{F}_N] + (1 - \Pr[U_N \mid \mathcal{F}_N])\, p_{\mathrm{hit}}(\mathcal{F}_N)$ satisfies
$$\left| q_N - \frac{1}{2} \right| \le \left| \Pr[U_N \mid \mathcal{F}_N] - \frac{1}{2} \right| + p_{\mathrm{hit}}(\mathcal{F}_N) \le 2 \cdot 2^{-L/2}.$$
Since $\widetilde{d}^{K\oplus R}$ is a nonnegative martingale with $\widetilde{d}(w0) + \widetilde{d}(w1) = 2\widetilde{d}(w)$ (so $|\widetilde{d}(w1) - \widetilde{d}(w0)| \le 2\widetilde{d}(w)$) and $\widetilde{d}(w), \widetilde{d}(w0), \widetilde{d}(w1)$ are $\mathcal{F}_N$-measurable for $w = L_{R, k}[0..N-1]$, on $\{N < \tau\}$ we have
$$\mathbb{E}\big[\widetilde{d}^{K\oplus R}(L_{R, k}[0..N]) \;\big|\; \mathcal{F}_N\big] = \widetilde{d}(w) + \left(q_N - \frac{1}{2}\right)\big(\widetilde{d}(w1) - \widetilde{d}(w0)\big) \le \big(1 + 4 \cdot 2^{-|s_N|^{k+1}/2}\big)\, \widetilde{d}(w).$$
Define for $N \ge N_0$ the nonnegative $\mathcal{F}_N$-adapted process
$$Z_N := \frac{\widetilde{d}^{K\oplus R}\big(L_{R, k}[0..(N \wedge \tau) - 1]\big)}{\prod_{M = N_0}^{(N \wedge \tau) - 1} \big(1 + 4 \cdot 2^{-|s_M|^{k+1}/2}\big)}.$$
On $\{N < \tau\}$, $\mathbb{E}[Z_{N+1} \mid \mathcal{F}_N] \le Z_N$; on $\{N \ge \tau\}$, $Z_{N+1} = Z_N$. Hence $(Z_N)_{N \ge N_0}$ is a nonnegative supermartingale with respect to $(\mathcal{F}_N)_{N \ge N_0}$. By Doob's Supermartingale Convergence Theorem, $\sup_{N \ge N_0} Z_N < \infty$ almost surely. Moreover, the denominator product is bounded above by the finite deterministic constant
$$C_{N_0} := \prod_{M = N_0}^{\infty} \big(1 + 4 \cdot 2^{-|s_M|^{k+1}/2}\big) \le \exp\left(\sum_{n = n_0(k)}^{\infty} 2^n \cdot 4 \cdot 2^{-n^{k+1}/2}\right) < \infty.$$
Therefore, on the event $\{\tau = \infty\}$, $\sup_{N \ge 0} \widetilde{d}^{K\oplus R}(L_{R, k}[0..N-1]) \le \max_{N < N_0} \widetilde{d}(L_{R, k}[0..N-1]) + C_{N_0} \sup_{N \ge N_0} Z_N < \infty$ almost surely. Letting $N_0 \to \infty$ gives $\Pr[\tau = \infty] \to 1$, so $\Pr_R\big[\sup_N \widetilde{d}^{K\oplus R}(L_{R, k}[0..N-1]) < \infty\big] = 1$. Taking the countable intersection over all $(M_d, k)$ concludes the proof. $\square$

---

## 4. Part II: $\mu_{\mathrm{p}}^{K\oplus R}(\mathrm{disjNP}^{K\oplus R}) = 0$ for Almost Every $R$

We now construct a single `p`-computable (time $O(N^2)$) pair martingale $d^{K\oplus R}$ that succeeds on every pair $(A, B) \in \mathrm{disjNP}^{K\oplus R}$ for Lebesgue-almost every oracle $R$.

### Lemma 4.1 (Dual BKR Inequality via Reimer's Butterfly Theorem)

Let $\Omega = \{0, 1\}^M$ carry the uniform product measure $\mu$. For any $x \in \Omega$ and $I \subseteq [M]$, write $[x]_I := \{z \in \Omega : z_I = x_I\}$. For any subsets $A, B \subseteq \Omega$, define
$$D(A, B) := \big\{(x, y) \in A \times B : \exists\, I, J \subseteq [M]\text{ with } I \cap J = \emptyset,\ [x]_I \subseteq A,\ [y]_J \subseteq B\big\}.$$
Then
$$(\mu \times \mu)\big(D(A, B)\big) \le \mu(A \cap B).$$

**Proof (from Reimer's Butterfly Theorem; cf. Kahn–Saks–Smyth, *CCC 2000* / *CPC* 20(2):257–266, 2011).**
For any $d \ge 0$ and $U, V \subseteq \{0, 1\}^d$, let $U \square V := \{z \in \{0, 1\}^d : \exists\, I', J' \subseteq [d],\ I' \cap J' = \emptyset,\ [z]_{I'} \subseteq U,\ [z]_{J'} \subseteq V\}$, and let $\overline{V} := \{\overline{z} : z \in V\}$ denote the bitwise complement of $V$. By Reimer's Butterfly Theorem (Reimer, *Comb. Probab. Comput.* **9**(1):27–32, 2000, Theorem 1.1; see also Borgs–Chayes–Randall 1999, Theorem 1.1),
$$|U \square V| \le |U \cap \overline{V}|.$$
Partition $\Omega \times \Omega$ into fibers indexed by pairs $(E, z_E)$ where $E \subseteq [M]$ and $z_E \in \{0, 1\}^E$: setting $D := [M] \setminus E$, define
$$\Omega(E, z_E) := \big\{ (x, y) \in \Omega \times \Omega : x_E = y_E = z_E \text{ and } y_D = \overline{x_D} \big\}.$$
Every $(x, y) \in \Omega \times \Omega$ belongs to the unique fiber with $E = \{i \in [M] : x_i = y_i\}$ and $z_E = x_E$, so these fibers partition $\Omega \times \Omega$. Fix $(E, z_E)$ and define the slices $A' := \{u \in \{0, 1\}^D : (z_E, u) \in A\}$ and $B' := \{v \in \{0, 1\}^D : (z_E, v) \in B\}$.

We claim that for every $(x, y) \in D(A, B) \cap \Omega(E, z_E)$, we have $x_D \in A' \square \overline{B'}$ inside $\{0, 1\}^D$. Indeed, let $I, J \subseteq [M]$ be disjoint subsets with $[x]_I \subseteq A$ and $[y]_J \subseteq B$, and set $I' := I \cap D$, $J' := J \cap D$ (so $I' \cap J' = \emptyset$).
- If $u \in [x_D]_{I'} \subseteq \{0, 1\}^D$, then $w := (z_E, u)$ satisfies $w_E = z_E = x_E$ and $w_{I'} = x_{I'}$, so $w \in [x]_I \subseteq A$, hence $u \in A'$. Thus $[x_D]_{I'} \subseteq A'$.
- If $v \in [x_D]_{J'} \subseteq \{0, 1\}^D$, then $w' := (z_E, \overline{v})$ satisfies $w'_E = z_E = y_E$ and $w'_{J'} = \overline{v_{J'}} = \overline{x_{J'}} = y_{J'}$, so $w' \in [y]_J \subseteq B$, hence $\overline{v} \in B'$, i.e., $v \in \overline{B'}$. Thus $[x_D]_{J'} \subseteq \overline{B'}$.

Hence $x_D \in A' \square \overline{B'}$. Since $(x, y) \mapsto x_D$ is a bijection from $\Omega(E, z_E)$ onto $\{0, 1\}^D$, Reimer's Butterfly Theorem applied on $\{0, 1\}^D$ to $U = A'$ and $V = \overline{B'}$ gives
$$|D(A, B) \cap \Omega(E, z_E)| \le |A' \square \overline{B'}| \le |A' \cap \overline{\overline{B'}}| = |A' \cap B'|.$$
For each fixed $E \subseteq [M]$, summing $|A' \cap B'| = |\{u \in \{0, 1\}^D : (z_E, u) \in A \cap B\}|$ over all $z_E \in \{0, 1\}^E$ yields $|A \cap B|$ exactly. Summing further over all $2^M$ subsets $E \subseteq [M]$ gives
$$|D(A, B)| = \sum_{E \subseteq [M]} \sum_{z_E \in \{0,1\}^E} |D(A, B) \cap \Omega(E, z_E)| \le \sum_{E \subseteq [M]} |A \cap B| = 2^M |A \cap B|.$$
Dividing by $4^M$ yields $(\mu \times \mu)(D(A, B)) \le \mu(A \cap B)$. $\square$

### Lemma 4.2 (Transcript-to-DNF Representation and Avoidance-DNFs)

Let $M_A, M_B$ be nondeterministic oracle Turing machines running in time at most $W \ge 1$ on input $x \in \{0, 1\}^n$ with oracle $H = K \oplus R$. Let $\rho$ be any partial assignment to a subset $\mathrm{dom}(\rho) \subseteq \{0, 1\}^{\le W - 1}$ of $R$-queries, and let $\Omega_\rho := \{y \in \{0, 1\}^{\{0,1\}^{\le W - 1}} : y \upharpoonright_{\mathrm{dom}(\rho)} = \rho\}$ denote the resulting subcube of unqueried $R$-variables.
1. Every pair $(u, a) \in \{0, 1\}^W \times \{0, 1\}^W$ specifies a deterministic simulation of $M_A(x)$ using nondeterministic choices $u$, exact answers from $K = \mathrm{TQBF}$ on all $0q$-queries, and bit $a_j$ as the answer to the $j$-th $1q$-query. Call $(u, a)$ a *valid accepting transcript consistent with $\rho$* if this simulation accepts within $W$ steps, assigns identical answers to repeated $1q$-queries, and satisfies $a_j = \rho(q_j)$ whenever $q_j \in \mathrm{dom}(\rho)$. Each such transcript defines a conjunctive term $C_{u, a}$ over $\Omega_\rho$ of width $|I(C_{u, a})| \le W$, where $I(C_{u, a}) := \{q_j : q_j \notin \mathrm{dom}(\rho)\}$.
2. Let $\mathcal{A}_\rho$ (resp. $\mathcal{B}_\rho$) be the set of terms $C_{u, a}$ from valid accepting transcripts of $M_A(x)$ (resp. $M_B(x)$) consistent with $\rho$. Then $|\mathcal{A}_\rho|, |\mathcal{B}_\rho| \le 2^{2W}$, and for all $y \in \Omega_\rho$, $M_A^{K\oplus y}(x) = 1 \iff \bigvee_{C \in \mathcal{A}_\rho} C(y) = 1$ (and similarly for $M_B$).
3. For any set $I \subseteq \{0, 1\}^{\le W - 1} \setminus \mathrm{dom}(\rho)$ of size $|I| \le W$, let $M_{B, \neg I}$ be the modified machine identical to $M_B$ except that it immediately rejects any path making a query $1q$ with $q \in I$. Then $M_{B, \neg I}^{K\oplus y}(x) = 1 \iff \exists\, D \in \mathcal{B}_\rho$ such that $D(y) = 1$ and $\mathrm{vars}(D) \cap I = \emptyset$, which is a $W$-DNF over $\Omega_\rho$ with at most $2^{2W}$ terms.

**Proof.** Immediate by deterministic replay of computation transcripts: since $M_A, M_B$ run in time $\le W$, every query to $H$ has length $\le W$ (so every $R$-query $1q$ has $|q| \le W - 1$), at most $W$ nondeterministic bits and $W$ oracle answers occur on any path, and $K$ is fixed. Thus there are at most $2^{2W}$ pairs $(u, a)$, each valid accepting transcript fixes at most $W$ variables of $\Omega_\rho$, and forbidding queries in $I$ filters $\mathcal{B}_\rho$ to exactly those terms $D$ with $\mathrm{vars}(D) \cap I = \emptyset$. $\square$

### Lemma 4.3 (Explicit $t$-Wise Independent Oracle Generator and $\mathrm{PSPACE}$ Counting)

Fix $W \ge 2$ and let $\ell := \min\{\ell \ge 0 : 2 \cdot 3^\ell \ge W\}$, so $d := 2 \cdot 3^\ell$ satisfies $W \le d < 3W$.
1. The polynomial $\Phi_{3^{\ell+1}}(X) := X^{2 \cdot 3^\ell} + X^{3^\ell} + 1$ is **irreducible over $\mathbb{F}_2$** for every $\ell \ge 0$, so $\mathbb{F}_{2^d} := \mathbb{F}_2[X] / (\Phi_{3^{\ell+1}}(X))$ is an explicit finite field of order $2^d$.
2. Map each $q \in \{0, 1\}^{\le W - 1}$ injectively to $\mathrm{enc}(q) \in \mathbb{F}_{2^d}$ by taking the binary string $1q$ (of length $|q| + 1 \le W \le d$) as the coefficient vector of a polynomial of degree $< d$. For $t := W^3$ and a uniform seed $s = (a_0, \ldots, a_{t-1}) \in \mathbb{F}_{2^d}^t$ (seed length $L_{\mathrm{seed}} := t \cdot d < 3 W^4$), define the oracle $y_s \in \Omega_\rho$ by
   $$y_s(q) := \begin{cases} \rho(q) & \text{if } q \in \mathrm{dom}(\rho), \\ \mathrm{coeff}_0\!\left(\sum_{j=0}^{t-1} a_j\, \mathrm{enc}(q)^j\right) & \text{if } q \notin \mathrm{dom}(\rho), \end{cases}$$
   where $\mathrm{coeff}_0(\cdot) \in \{0, 1\}$ extracts the constant term in $\mathbb{F}_2[X]/(\Phi_{3^{\ell+1}}(X))$. Then the coordinates $\{y_s(q) : q \in \{0, 1\}^{\le W - 1} \setminus \mathrm{dom}(\rho)\}$ are **exact $W^3$-wise independent uniform bits**.
3. By Bazzi's Theorem (Bazzi, *SIAM J. Comput.* **38**(6):2413–2476, 2009; Razborov, *ACM Trans. Comput. Theory* **1**(1):3, 2009, Theorem 1), there exist universal constants $C_1, c_2 > 0$ such that for every $m$-term DNF $F$ on any number of variables and every $t$-wise independent distribution $\mathcal{D}$,
   $$\big|\Pr_{y \sim \mathcal{D}}[F(y) = 1] - \Pr_{y \sim U}[F(y) = 1]\big| \le m^{C_1} \exp(-c_2 \sqrt{t}).$$
   In particular, for every $W$-DNF $F$ with at most $2^{2W}$ terms over $\Omega_\rho$ (including $M_A(x)|_\rho$, $M_B(x)|_\rho$, and $M_{B, \neg I}(x)|_\rho$), the uniform approximation error over $s \sim \mathrm{Unif}(\mathbb{F}_{2^d}^{W^3})$ satisfies
   $$\delta(W) := \sup_{F} \big|\Pr_s[F(y_s) = 1] - \mu_\rho(F)\big| \le 2^{2 C_1 W} \exp(-c_2 W^{3/2}) \xrightarrow[W \to \infty]{} 0.$$
4. There exists a fixed universal deterministic Turing machine $\mathcal{U}$ and universal constant $C_0 > 0$ such that, given an input string $z = \langle e, n, W, \rho, \mathrm{op}, \mathrm{arg} \rangle$ (where $e = \langle M_A, M_B, k \rangle$ has description length $\le e + 1$ and $\rho$ is provided on the read-only input tape), $\mathcal{U}$ decides in deterministic workspace at most $C_0 (e + 1)^2 W^4$ each of the following queries:
   - Whether $\widehat{p}_A(\rho) < \frac{1}{20}$, $\widehat{p}_B(\rho) < \frac{1}{20}$, $\widehat{p}_A(\rho) > \frac{19}{20}$, or $\widehat{p}_B(\rho) > \frac{19}{20}$, where $\widehat{p}_A(\rho) := \Pr_s[M_A^{K\oplus y_s}(0^n) = 1]$ and $\widehat{p}_B(\rho) := \Pr_s[M_B^{K\oplus y_s}(0^n) = 1]$.
   - Whether $\mathcal{A}_\rho \neq \emptyset$ and, if so, the $b$-th bit of the list of unqueried queries $I(C^*)$ of the lexicographically first transcript $(u^*, a^*) \in \{0, 1\}^{2W}$ defining a term $C^* \in \mathcal{A}_\rho$ that minimizes $\widehat{h}_\rho(C) := \Pr_s[M_{B, \neg I(C)}^{K\oplus y_s}(0^n) = 1]$ (with ties broken lexicographically on $(u, a)$).

**Proof.**
1. The cyclotomic polynomial $\Phi_{3^{\ell+1}}(X) = \frac{X^{3^{\ell+1}} - 1}{X^{3^\ell} - 1} = X^{2\cdot 3^\ell} + X^{3^\ell} + 1$ has degree $\varphi(3^{\ell+1}) = 2 \cdot 3^\ell$ and is irreducible over $\mathbb{F}_2$ if and only if $\mathrm{ord}_{3^{\ell+1}}(2) = 2 \cdot 3^\ell$ (i.e., $2$ is a primitive root modulo $3^{\ell+1}$). We prove by induction on $\ell \ge 0$ that $2^{2 \cdot 3^\ell} = 1 + c_\ell \cdot 3^{\ell+1}$ with $3 \nmid c_\ell$, while $2^{3^\ell} \equiv -1 \pmod 3$. For $\ell = 0$: $2^2 = 4 = 1 + 1 \cdot 3$ ($c_0 = 1$) and $2^1 \equiv -1 \pmod 3$. Assuming the claim for $\ell - 1 \ge 0$, cubing $2^{2 \cdot 3^{\ell-1}} = 1 + c_{\ell-1} 3^\ell$ yields
   $$2^{2\cdot 3^\ell} = 1 + 3 c_{\ell-1} 3^\ell + 3 c_{\ell-1}^2 3^{2\ell} + c_{\ell-1}^3 3^{3\ell} = 1 + 3^{\ell+1}\big(c_{\ell-1} + c_{\ell-1}^2 3^\ell + c_{\ell-1}^3 3^{2\ell - 1}\big),$$
   and the parenthesized integer $c_\ell$ satisfies $c_\ell \equiv c_{\ell-1} \not\equiv 0 \pmod 3$. Hence $3^{\ell+1} \mid (2^{2\cdot 3^\ell} - 1)$, whereas $2^{2\cdot 3^{\ell-1}} \not\equiv 1 \pmod{3^{\ell+1}}$ (since $3 \nmid c_{\ell-1}$) and $2^{3^\ell} \equiv (-1)^{3^\ell} = -1 \not\equiv 1 \pmod 3$. Because every maximal proper divisor of $2 \cdot 3^\ell$ divides $2 \cdot 3^{\ell-1}$ or $3^\ell$, $\mathrm{ord}_{3^{\ell+1}}(2) = 2 \cdot 3^\ell$.
2. For any $t = W^3$ distinct query strings $q_1, \ldots, q_t \in \{0, 1\}^{\le W - 1} \setminus \mathrm{dom}(\rho)$, their encodings $\mathrm{enc}(q_1), \ldots, \mathrm{enc}(q_t) \in \mathbb{F}_{2^d}$ are pairwise distinct. By invertibility of the $t \times t$ Vandermonde matrix over $\mathbb{F}_{2^d}$, as $(a_0, \ldots, a_{t-1})$ ranges uniformly over $\mathbb{F}_{2^d}^t$, the evaluation tuple $(P(\mathrm{enc}(q_1)), \ldots, P(\mathrm{enc}(q_t)))$ is uniform on $\mathbb{F}_{2^d}^t$. Since $\mathrm{coeff}_0 : \mathbb{F}_{2^d} \to \mathbb{F}_2$ is a nonzero $\mathbb{F}_2$-linear map, each fiber has exact size $2^{d-1}$, so $(y_s(q_1), \ldots, y_s(q_t))$ is uniform on $\{0, 1\}^t$.
3. Immediate from Razborov (2009, Theorem 1) with $m \le 2^{2W}$ and $t = W^3$, since $W^{3/2}$ dominates $W$.
4. On read-only input $z = \langle e, n, W, \rho, \mathrm{op}, \mathrm{arg} \rangle$:
   - Evaluating any query $0q$ to $K = \mathrm{TQBF}$ with $|q| \le W$ uses deterministic space $O(W)$.
   - Evaluating $y_s(q)$ for a seed $s \in \{0, 1\}^{L_{\mathrm{seed}}}$ ($L_{\mathrm{seed}} < 3W^4$) checks $q \in \mathrm{dom}(\rho)$ by scanning the read-only input tape in $O(W)$ work space, and otherwise evaluates $\sum_{j=0}^{t-1} a_j \mathrm{enc}(q)^j \bmod \Phi_{3^{\ell+1}}(X)$ via Horner's rule in $O(d) = O(W)$ auxiliary work space.
   - Simulating a transcript $(u, a) \in \{0, 1\}^{2W}$ of $M_A$ or $M_B$ (code size $\le e + 1$) uses $O((e+1)^2 W)$ work space; iterating over all $(u, a) \in \{0, 1\}^{2W}$ decides $M_A^{K\oplus y_s}(0^n) = 1$, $M_B^{K\oplus y_s}(0^n) = 1$, or $M_{B, \neg I(C)}^{K\oplus y_s}(0^n) = 1$ in $O((e+1)^2 W^2)$ space (storing $I(C)$ takes $O(W^2)$ bits).
   - Iterating over all seeds $s \in \{0, 1\}^{L_{\mathrm{seed}}}$ and maintaining an exact $L_{\mathrm{seed}}$-bit integer counter computes $2^{L_{\mathrm{seed}}} \widehat{p}_A(\rho)$, $2^{L_{\mathrm{seed}}} \widehat{p}_B(\rho)$, and $2^{L_{\mathrm{seed}}} \widehat{h}_\rho(C)$ in $O((e+1)^2 W^4)$ space; comparing against $\frac{1}{20} \cdot 2^{L_{\mathrm{seed}}}$ or $\frac{19}{20} \cdot 2^{L_{\mathrm{seed}}}$ is exact integer multiplication by $20$ and $19$.
   - Iterating over all candidate transcripts $(u, a) \in \{0, 1\}^{2W}$ of $M_A$ consistent with $\rho$ and keeping the lexicographically first minimizer $(u^*, a^*, \mathrm{cnt}^*)$ uses $O((e+1)^2 W^4)$ space total. $\square$

### Theorem 4.4 (The $2W$-Round Markov–Dual-BKR Witness-Querying Theorem)

Let $\Omega = \{0, 1\}^M$ carry the uniform product measure $\mu$. Let $f = \bigvee_{C \in \mathcal{A}} C$ and $g = \bigvee_{D \in \mathcal{B}} D$ be two $W$-DNFs on $\Omega$ ($W \ge 1$), and write $A := f^{-1}(1)$, $B := g^{-1}(1)$, and $\varepsilon := \mu(A \cap B)$. Suppose we have deterministic estimators $\widehat{p}_A(\sigma), \widehat{p}_B(\sigma), \widehat{h}_\sigma(C) \in [0, 1]$ defined for every restriction $\sigma$ and $C \in \mathcal{A}_\sigma$ satisfying the uniform error bound
$$\big|\widehat{p}_A(\sigma) - \mu_\sigma(A_\sigma)\big| \le \delta, \qquad \big|\widehat{p}_B(\sigma) - \mu_\sigma(B_\sigma)\big| \le \delta, \qquad \big|\widehat{h}_\sigma(C) - h_\sigma(C)\big| \le \delta,$$
where $h_\sigma(C) := \Pr_{y \in \Omega_\sigma}[\exists\, D \in \mathcal{B}_\sigma(y) : \mathrm{vars}(D) \cap I_\sigma(C) = \emptyset]$.

Fix the threshold $\alpha := \frac{1}{20}$ and consider the following **deterministic adaptive witness-querying tree $\mathcal{T}$** on input $y \in \Omega$ (starting at $\sigma_0 := \emptyset$ and running for rounds $t = 1, 2, \ldots, 2W$):
- At the start of round $t$ (current restriction $\sigma = \sigma_{t-1}$):
  1. If $\widehat{p}_A(\sigma) < \frac{1}{20}$: **stop** and output bet `low_A`: $(m(0), m(1), m(-1)) = (\frac{13}{10}, \frac{1}{2}, \frac{13}{10})$.
  2. Else if $\widehat{p}_B(\sigma) < \frac{1}{20}$: **stop** and output bet `low_B`: $(\frac{13}{10}, \frac{13}{10}, \frac{1}{2})$.
  3. Else if $\widehat{p}_A(\sigma) > \frac{19}{20}$: **stop** and output bet `high_A`: $(\frac{4}{5}, \frac{4}{3}, \frac{4}{5})$.
  4. Else if $\widehat{p}_B(\sigma) > \frac{19}{20}$: **stop** and output bet `high_B`: $(\frac{4}{5}, \frac{4}{5}, \frac{4}{3})$.
  5. Else (node $\sigma$ is **active**): if $\mathcal{A}_\sigma = \emptyset$, or the chosen term $C_t \in \mathcal{A}_\sigma$ minimizing $\widehat{h}_\sigma(C)$ satisfies $I_\sigma(C_t) = \emptyset$, **stop** and output `idle`: $(1, 1, 1)$. Otherwise query all variables in $I_\sigma(C_t)$ on $y$ ($\le W$ queries), obtaining $\sigma_t \sqsupseteq \sigma_{t-1}$, and proceed to round $t + 1$.
- If the tree reaches $\sigma_{2W}$ without stopping in Steps 1–5, check Steps 1–4 once more at $\sigma_{2W}$; if none triggers, **stop** as an active leaf and output `idle`: $(1, 1, 1)$.

Define the convention $\widetilde{T}(y) \in \{-1, 0, 1\}$ on all $y \in \Omega$ by $\widetilde{T}(y) := 1$ if $y \in A$, $\widetilde{T}(y) := -1$ if $y \in B \setminus A$, and $\widetilde{T}(y) := 0$ if $y \notin A \cup B$, and let $m_{\mathcal{T}(y)}(\cdot)$ denote the bet triple output at the leaf $\ell(y)$ reached by $y$.

Then:
1. Every bet triple $(m(0), m(1), m(-1))$ output by $\mathcal{T}$ satisfies the exact pair-martingale conservation identity
   $$\frac{1}{4}\, m(0) + \frac{3}{8}\, m(1) + \frac{3}{8}\, m(-1) = 1,$$
   and $\mathcal{T}$ makes at most $2W^2$ queries to $y$.
2. Whenever $\delta \le 10^{-4}$ and $\varepsilon \le \frac{1}{2000}$, the expected log-capital gain satisfies
   $$\mathbb{E}_{y \sim \mu}\Big[\ln m_{\mathcal{T}(y)}\big(\widetilde{T}(y)\big)\Big] > \frac{1}{200}.$$

**Proof.**
**(1) Conservation and Query Depth:** Each of the five bet triples satisfies exact conservation:
- `low_A` / `low_B`: $\frac{1}{4}\cdot\frac{13}{10} + \frac{3}{8}\cdot\frac{1}{2} + \frac{3}{8}\cdot\frac{13}{10} = \frac{65 + 15}{80} = 1$.
- `high_A` / `high_B`: $\frac{1}{4}\cdot\frac{4}{5} + \frac{3}{8}\cdot\frac{4}{3} + \frac{3}{8}\cdot\frac{4}{5} = \frac{1}{2} + \frac{1}{2} = 1$.
- `idle`: $\frac{1}{4} + \frac{3}{8} + \frac{3}{8} = 1$.
Each of the at most $2W$ active rounds queries $|I_\sigma(C_t)| \le W$ variables, so total query depth is at most $2W^2$.

**(2) Non-Degeneracy of Active Nodes:** Assume $\delta \le 10^{-4}$ and $\varepsilon \le \frac{1}{2000}$. At any active node $\sigma$ (where Steps 1–4 did not trigger), both $\widehat{p}_A(\sigma)$ and $\widehat{p}_B(\sigma)$ lie in $[\alpha, 1 - \alpha]$, so
$$\mu_\sigma(A_\sigma) \in [\alpha - \delta,\ 1 - \alpha + \delta] \subseteq [0.0499, 0.9501], \qquad \mu_\sigma(B_\sigma) \in [\alpha - \delta,\ 1 - \alpha + \delta] \subseteq [0.0499, 0.9501].$$
Consequently:
- $\mu_\sigma(A_\sigma) > 0$, so $\mathcal{A}_\sigma \neq \emptyset$.
- No term $C \in \mathcal{A}_\sigma$ can have $I_\sigma(C) = \emptyset$, since otherwise $C$ would be identically $1$ on $\Omega_\sigma$, forcing $\mu_\sigma(A_\sigma) = 1 > 0.9501$.
- Similarly, no term $D \in \mathcal{B}_\sigma$ can have $\mathrm{vars}(D) \setminus \mathrm{dom}(\sigma) = \emptyset$, since otherwise $\mu_\sigma(B_\sigma) = 1 > 0.9501$.
Thus the degenerate exit in Step 5 **never occurs**.

**(3) Partition of Leaves and the $2W$-Round Markov Bound:** Let $\mathcal{L}$ be the partition of $\Omega$ into leaves of $\mathcal{T}$, split into $\mathcal{L}_{\mathrm{stop}}$ (leaves where one of Steps 1–4 triggered) and $\mathcal{L}_{\mathrm{active}}$ (leaves that stayed active through all $2W$ rounds and did not trigger Steps 1–4 at $\sigma_{2W}$).

If Steps 1–4 already trigger at the root $\sigma_0$, then $\Pr[\ell(y) \in \mathcal{L}_{\mathrm{stop}}] = 1$. Assume now that the root $\sigma_0$ is active; in particular, $\mu(B) \ge \alpha - \delta$. For every $y \in B$, fix a single canonical satisfied term $D^*(y) \in \mathcal{B}$ (so $|\mathrm{vars}(D^*(y))| \le W$). For each round $t \in \{1, \ldots, 2W\}$, define the indicator random variables on $y \in \Omega$:
- $A_t(y) := \mathbf{1}[\sigma_{t-1}(y) \text{ is an active node at the start of round } t]$,
- $K_t(y) := \mathbf{1}\big[A_t(y) = 1 \;\land\; y \in B \;\land\; I_{\sigma_{t-1}}(C_t) \cap (\mathrm{vars}(D^*(y)) \setminus \mathrm{dom}(\sigma_{t-1})) \neq \emptyset\big]$ (**hit**),
- $M_t(y) := \mathbf{1}\big[A_t(y) = 1 \;\land\; y \in B \;\land\; I_{\sigma_{t-1}}(C_t) \cap (\mathrm{vars}(D^*(y)) \setminus \mathrm{dom}(\sigma_{t-1})) = \emptyset\big]$ (**miss**).

*Deterministic Hit Bound:* Whenever $K_t(y) = 1$, querying all bits in $I_{\sigma_{t-1}}(C_t)$ removes at least one variable from $\mathrm{vars}(D^*(y)) \setminus \mathrm{dom}(\sigma)$, so $|\mathrm{vars}(D^*(y)) \setminus \mathrm{dom}(\sigma_t)| \le |\mathrm{vars}(D^*(y)) \setminus \mathrm{dom}(\sigma_{t-1})| - 1$. Since $|\mathrm{vars}(D^*(y))| \le W$ initially and once $|\mathrm{vars}(D^*(y)) \setminus \mathrm{dom}(\sigma_t)| = 0$ the node $\sigma_t$ has $\mu_{\sigma_t}(B_{\sigma_t}) = 1$ (hence stops immediately in Step 4 and cannot be active thereafter), we have **deterministically for every $y \in B$**:
$$\sum_{t=1}^{2W} K_t(y) \le W.$$
On the other hand, for every $y \in B$ whose leaf $\ell(y)$ lies in $\mathcal{L}_{\mathrm{active}}$, we have $A_t(y) = 1$ and $K_t(y) + M_t(y) = 1$ for every $t \in \{1, \ldots, 2W\}$. Therefore,
$$y \in B \;\land\; \ell(y) \in \mathcal{L}_{\mathrm{active}} \implies \sum_{t=1}^{2W} M_t(y) = 2W - \sum_{t=1}^{2W} K_t(y) \ge W.$$

*Expected Misses via Dual BKR:* Fix any round $t \in \{1, \ldots, 2W\}$ and condition on any active node $\sigma = \sigma_{t-1}$. Since $C_t \in \mathcal{A}_\sigma$ depends only on $\sigma$ and $y \mid \sigma$ is uniform on $\Omega_\sigma$,
$$\mathbb{E}[M_t(y) \mid \sigma_{t-1} = \sigma] = \Pr_{y \in \Omega_\sigma}\big[y \in B_\sigma \;\land\; I_\sigma(C_t) \cap (\mathrm{vars}(D^*(y)) \setminus \mathrm{dom}(\sigma)) = \emptyset\big] \le h_\sigma(C_t),$$
because $D^*(y) \in \mathcal{B}_\sigma(y)$ for every $y \in B_\sigma$. Let $C^* \in \mathcal{A}_\sigma$ minimize the exact quantity $h_\sigma(C)$. By the estimator error bound $|\widehat{h}_\sigma - h_\sigma| \le \delta$ and the algorithm's choice of $C_t$ minimizing $\widehat{h}_\sigma$,
$$h_\sigma(C_t) \le \widehat{h}_\sigma(C_t) + \delta \le \widehat{h}_\sigma(C^*) + \delta \le h_\sigma(C^*) + 2\delta.$$
To bound $h_\sigma(C^*)$, pick for each $x \in A_\sigma$ any term $C(x) \in \mathcal{A}_\sigma$ satisfied by $x$. Whenever $x \in A_\sigma$ and $y \in B_\sigma$ satisfies some $D \in \mathcal{B}_\sigma(y)$ with $I_\sigma(C(x)) \cap \mathrm{vars}(D) = \emptyset$, we have $[x]_{I_\sigma(C(x))} \subseteq A_\sigma$ and $[y]_{\mathrm{vars}(D)} \subseteq B_\sigma$ on disjoint coordinate sets inside $\Omega_\sigma$, so $(x, y) \in D(A_\sigma, B_\sigma)$. Applying Lemma 4.1 (Dual BKR) on the subcube $\Omega_\sigma$ yields
$$\mu_\sigma(A_\sigma)\, h_\sigma(C^*) \le \sum_{x \in A_\sigma} \mu_\sigma(\{x\})\, h_\sigma(C(x)) \le (\mu_\sigma \times \mu_\sigma)\big(D(A_\sigma, B_\sigma)\big) \le \mu_\sigma(A_\sigma \cap B_\sigma).$$
Since $\mu_\sigma(A_\sigma) \ge \alpha - \delta$ on every active node $\sigma$, we obtain
$$\mathbb{E}[M_t(y) \mid \sigma_{t-1} = \sigma] \le \frac{\mu_\sigma(A_\sigma \cap B_\sigma)}{\alpha - \delta} + 2\delta.$$
Taking expectation over all nodes $\sigma_{t-1}$ (noting $M_t = 0$ on stopped nodes and $\mu_\sigma(A_\sigma \cap B_\sigma) \ge 0$), and using the law of total probability $\mathbb{E}_{\sigma_{t-1}}[\mu_{\sigma_{t-1}}(A_{\sigma_{t-1}} \cap B_{\sigma_{t-1}})] = \mu(A \cap B) = \varepsilon$, we get
$$\mathbb{E}_{y \sim \mu}[M_t(y)] \le \frac{\varepsilon}{\alpha - \delta} + 2\delta \qquad \text{for every } t \in \{1, \ldots, 2W\}.$$
Summing over $t = 1, \ldots, 2W$ and applying Markov's inequality yields
$$\Pr_y\big[y \in B \;\land\; \ell(y) \in \mathcal{L}_{\mathrm{active}}\big] \le \Pr_y\!\left[\sum_{t=1}^{2W} M_t(y) \ge W\right] \le \frac{1}{W}\sum_{t=1}^{2W} \mathbb{E}[M_t(y)] \le \frac{2\varepsilon}{\alpha - \delta} + 4\delta.$$
Notice that the factor $W$ cancels completely. Therefore,
$$\Pr_y\big[\ell(y) \in \mathcal{L}_{\mathrm{stop}}\big] \ge \Pr_y\big[y \in B \;\land\; \ell(y) \in \mathcal{L}_{\mathrm{stop}}\big] = \mu(B) - \Pr_y\big[y \in B \;\land\; \ell(y) \in \mathcal{L}_{\mathrm{active}}\big] \ge (\alpha - \delta) - \frac{2\varepsilon}{\alpha - \delta} - 4\delta.$$
Substituting $\alpha = \frac{1}{20}$, $\delta \le 10^{-4}$, and $\varepsilon \le \frac{1}{2000}$ gives
$$\Pr_y\big[\ell(y) \in \mathcal{L}_{\mathrm{stop}}\big] \ge 0.0499 - \frac{0.001}{0.0499} - 0.0004 > \frac{28}{1000} = 0.028.$$
(This also holds trivially when $\sigma_0$ already stops at depth $0$, where the probability is $1 > 0.028$.)

**(4) Exact Leaf-by-Leaf Expected Log-Capital Gain:** At every leaf $\ell \in \mathcal{L}$, let $p_A(\ell) := \mu_\ell(A_\ell)$, $p_B(\ell) := \mu_\ell(B_\ell)$, and $\varepsilon(\ell) := \mu_\ell(A_\ell \cap B_\ell)$. Under the convention $\widetilde{T}(y)$:
$$\Pr[\widetilde{T} = 1 \mid \ell] = p_A(\ell), \qquad \Pr[\widetilde{T} = -1 \mid \ell] = p_B(\ell) - \varepsilon(\ell), \qquad \Pr[\widetilde{T} = 0 \mid \ell] = 1 - p_A(\ell) - p_B(\ell) + \varepsilon(\ell).$$
Check all five leaf cases (using exact rational bounds verified in `verify.py`: $\ln\frac{13}{10} > 0.2623$, $\ln\frac{1}{2} > -0.6932$, $\ln\frac{4}{3} > 0.2876$, $\ln\frac{4}{5} > -0.2232$, $\ln\frac{5}{3} < 0.511$):
- **Case 1 (`low_A`):** $\widehat{p}_A(\ell) < \frac{1}{20} \implies p_A(\ell) \le 0.0501 < 0.051$. Since $m(0) = m(-1) = \frac{13}{10} > \frac{1}{2} = m(1)$,
  $$\mathbb{E}[\ln m(\widetilde{T}) \mid \ell] = (1 - p_A(\ell))\ln\frac{13}{10} + p_A(\ell)\ln\frac{1}{2} \ge 0.949\ln\frac{13}{10} + 0.051\ln\frac{1}{2} > \frac{213}{1000}.$$
- **Case 2 (`low_B`):** $\widehat{p}_B(\ell) < \frac{1}{20} \implies p_B(\ell) - \varepsilon(\ell) \le p_B(\ell) < 0.051$. Symmetrically,
  $$\mathbb{E}[\ln m(\widetilde{T}) \mid \ell] \ge 0.949\ln\frac{13}{10} + 0.051\ln\frac{1}{2} > \frac{213}{1000}.$$
- **Case 3 (`high_A`):** $\widehat{p}_A(\ell) > \frac{19}{20} \implies p_A(\ell) \ge 0.9499 > 0.949$. Since $m(1) = \frac{4}{3} > \frac{4}{5} = m(0) = m(-1)$,
  $$\mathbb{E}[\ln m(\widetilde{T}) \mid \ell] \ge 0.949\ln\frac{4}{3} + 0.051\ln\frac{4}{5} > \frac{261}{1000} > \frac{213}{1000}.$$
- **Case 4 (`high_B`):** $\widehat{p}_B(\ell) > \frac{19}{20} \implies \Pr[\widetilde{T} = -1 \mid \ell] = p_B(\ell) - \varepsilon(\ell) \ge 0.949 - \varepsilon(\ell)$. Thus
  $$\mathbb{E}[\ln m(\widetilde{T}) \mid \ell] \ge (0.949 - \varepsilon(\ell))\ln\frac{4}{3} + (0.051 + \varepsilon(\ell))\ln\frac{4}{5} = \left(0.949\ln\frac{4}{3} + 0.051\ln\frac{4}{5}\right) - \varepsilon(\ell)\ln\frac{5}{3} > \frac{213}{1000} - \frac{511}{1000}\,\varepsilon(\ell).$$
- **Case 5 (`idle`, $\ell \in \mathcal{L}_{\mathrm{active}}$):** $\mathbb{E}[\ln m(\widetilde{T}) \mid \ell] = \ln 1 = 0$.

Averaging over all leaves $\ell \in \mathcal{L}$ and using $\sum_{\ell \in \mathcal{L}} \mu(\ell)\,\varepsilon(\ell) = \varepsilon \le \frac{1}{2000}$, we conclude:
$$\mathbb{E}_{y \sim \mu}\big[\ln m_{\mathcal{T}(y)}(\widetilde{T}(y))\big] > \frac{213}{1000}\,\Pr_y[\ell(y) \in \mathcal{L}_{\mathrm{stop}}] - \frac{511}{1000}\,\varepsilon \ge \frac{213}{1000}\cdot\frac{28}{1000} - \frac{511}{1000}\cdot\frac{1}{2000} = \frac{11{,}417}{2{,}000{,}000} > \frac{1}{200}. \quad \square$$

### Theorem 4.5 (A Single $\mathrm{p}^{K\oplus R}$-Computable Pair Martingale Succeeding on $\mathrm{disjNP}^{K\oplus R}$)

There exists a fixed deterministic oracle Turing machine computing a pair martingale $d^{K\oplus R} : \{-1, 0, 1\}^* \to [0, \infty)$ in time $O(|w|^2)$ such that for Lebesgue-almost every oracle $R$, $d^{K\oplus R}$ succeeds on every pair $(A, B) \in \mathrm{disjNP}^{K\oplus R}$. Consequently, $\mu_{\mathrm{p}}^{K\oplus R}(\mathrm{disjNP}^{K\oplus R}) = 0$, and hence $\mu(\mathrm{disjNP}^{K\oplus R} \mid \mathrm{disjEXP}^{K\oplus R}) = 0$, for almost every $R$.

**Proof.**
**Step 1 (Enumeration, Length Tower, and Reduction Exponent).** Fix a standard effective enumeration $e \mapsto \langle M_{A, e}, M_{B, e}, k(e) \rangle$ ($e \in \mathbb{N}$) of all triples consisting of two nondeterministic oracle Turing machines clocked to run in time $\max(|x|, 2)^{k(e)}$ ($k(e) \ge 1$ an integer), where the description length of $(M_{A, e}, M_{B, e})$ is at most $e + 1$. Every language in $\mathrm{NP}^H$ is decided by an oracle NTM running in time at most $\max(|x|, 2)^k$ for some integer $k \ge 1$, so every pair $(A, B) \in \mathrm{disjNP}^{K\oplus R}$ equals $(L(M_{A, e}^{K\oplus R}), L(M_{B, e}^{K\oplus R}))$ for some $e \in \mathbb{N}$.

By Stockmeyer–Meyer (1973), the fixed linear-space universal machine $\mathcal{U}$ from Lemma 4.3(4) reduces via a fixed deterministic polynomial-time reduction to $K = \mathrm{TQBF}$: there exist fixed universal constants $c_{\mathrm{red}} \in \mathbb{Z}^+$ and $C_{\mathrm{red}} > 0$ such that for any input $z$ and space bound $S \ge |z|$, deciding whether $\mathcal{U}(z)$ accepts in space $S$ reduces in deterministic time at most $C_{\mathrm{red}}\, S^{c_{\mathrm{red}}}$ to a single query $\Phi \in K = \mathrm{TQBF}$ of length at most $C_{\mathrm{red}}\, S^{c_{\mathrm{red}}}$.

Define the length tower
$$n_r := 2^{2^{r^2}} \qquad (r = 1, 2, 3, \ldots),$$
and for each $e \in \mathbb{N}$ define the starting index
$$r_0(e) := e + k(e) + c_{\mathrm{red}} + 10.$$
Observe that for every $e \in \mathbb{N}$ and every $r \ge r_0(e)$ (writing $k = k(e)$, $W_r := n_r^k$, and $m_r := n_{r-1}^k$):
1. **Prefix-size inequality:** $m_r = n_{r-1}^k \le \frac{n_r}{8 c_{\mathrm{red}}}$. Indeed, taking $\log_2$ gives $k \cdot 2^{(r-1)^2} + \log_2(8 c_{\mathrm{red}}) \le 2^{r^2}$, which holds since $2^{r^2} / 2^{(r-1)^2} = 2^{2r - 1} \ge 2^{2k + 2c_{\mathrm{red}} + 19} > 2k + 8 c_{\mathrm{red}}$.
2. **Workspace-size inequality:** $(e + 1)^2 W_r^{10} = (e+1)^2 n_r^{10k} \le 2^{\frac{n_r}{8 c_{\mathrm{red}}}}$. Indeed, taking $\log_2$ gives $2\log_2(e+1) + 10k \cdot 2^{r^2} \le (2 + 10k)(e+1) \cdot 2^{r^2} \le \frac{1}{8 c_{\mathrm{red}}} 2^{2^{r^2}}$, since $\log_2(8 c_{\mathrm{red}} (2 + 10k)(e+1)) + r^2 \le 2^{r^2}$ for all $r \ge e + k + c_{\mathrm{red}} + 10 \ge 12$.

**Step 2 (Component Pair Martingales $d_e^{K\oplus R}$ and Universal Sum $d^{K\oplus R}$).** For each $e \in \mathbb{N}$ and each $r \ge r_0(e)$, define the bet triple $m_{e, r} = (m_{e, r}(0), m_{e, r}(1), m_{e, r}(-1))$ as the output of the deterministic $2W_r$-round adaptive tree $\mathcal{T}_{e, r}$ of Theorem 4.4 run on the machines $(M_{A, e}, M_{B, e})$ at input $x_r := 0^{n_r}$, starting from the base restriction $\rho_r := R \upharpoonright_{\{0,1\}^{\le m_r}}$ (where $m_r = n_{r-1}^{k(e)}$), using the $\mathrm{PSPACE}$-computable $W_r^3$-wise independent estimators $\widehat{p}_A, \widehat{p}_B, \widehat{h}$ from Lemma 4.3(4) evaluated via the $\mathrm{TQBF}$ reduction to $K$. Notice that $m_{e, r}$ depends **only** on $(e, r, K, R)$, not on the martingale input string $w$, and belongs to our 5-element exact rational betting table.

For any $w \in \{-1, 0, 1\}^*$ of length $N = |w|$, let $r_{\max}(N) := \max\{r \ge 1 : 2^{n_r} \le N\}$ (or $0$ if $N < 2^{n_1}$). Define
$$d_e^{K\oplus R}(w) := \prod_{r = r_0(e)}^{r_{\max}(N)} m_{e, r}\!\big(w[2^{n_r} - 1]\big)$$
(with the empty product equal to $1$), and define the universal pair martingale
$$d^{K\oplus R}(w) := \sum_{e=0}^{\infty} 2^{-(e+1)}\, d_e^{K\oplus R}(w) = 2^{-(r_{\max}(N) + 1)} + \sum_{e=0}^{r_{\max}(N)} 2^{-(e+1)}\, d_e^{K\oplus R}(w).$$
The finite-sum equality holds exactly for every $w \in \{-1, 0, 1\}^*$: for every $e > r_{\max}(N)$, we have $r_0(e) \ge e + 12 > r_{\max}(N)$, so the product defining $d_e^{K\oplus R}(w)$ is empty and $d_e^{K\oplus R}(w) = 1$, giving $\sum_{e > r_{\max}(N)} 2^{-(e+1)} d_e^{K\oplus R}(w) = 2^{-(r_{\max}(N)+1)}$.

**Step 3 (Exact Pair-Martingale Conservation and $O(N^2)$ Time Bound).**
- *Conservation:* For any $w \in \{-1, 0, 1\}^N$, appending $b \in \{-1, 0, 1\}$ gives length $N + 1$. If $N + 1$ is not of the form $2^{n_r}$ for any $r \ge r_0(e)$, then $d_e^{K\oplus R}(wb) = d_e^{K\oplus R}(w)$ for all $b$. If $N + 1 = 2^{n_r}$ for some $r \ge r_0(e)$, then $2^{n_r} - 1 = N$ is the unique new index and $(wb)[N] = b$, so $d_e^{K\oplus R}(wb) = d_e^{K\oplus R}(w)\, m_{e, r}(b)$. By Theorem 4.4(1), $\frac{1}{4}d_e(w0) + \frac{3}{8}d_e(w1) + \frac{3}{8}d_e(w(-1)) = d_e(w)$ holds identically for every $e$, every $w$, and every oracle $R$. Summing with positive weights $2^{-(e+1)}$ yields exact pair-martingale conservation for $d^{K\oplus R}$.
- *Time Bound:* On input $w$ of length $N \ge 1$, finding $r_{\max}(N) \le \sqrt{\log_2 \log_2 \max(N, 4)} \le \log_2(N + 2)$ takes $O(N)$ time. There are at most $r_{\max}(N) + 1$ indices $e \in \{0, \ldots, r_{\max}(N)\}$ and at most $r_{\max}(N)$ rounds $r \in \{r_0(e), \ldots, r_{\max}(N)\}$ per $e$. For each such pair $(e, r)$, since $2^{n_r} \le N$:
  1. Reading $\rho_r = R \upharpoonright_{\{0,1\}^{\le m_r}}$ makes $2^{m_r + 1} - 1 \le 2 \cdot N^{\frac{1}{8 c_{\mathrm{red}}}}$ queries to $R$ (by Inequality 1 in Step 1).
  2. Each round $t \in \{1, \ldots, 2W_r\}$ of $\mathcal{T}_{e, r}$ appends at most $W_r$ queries of length $\le W_r$, so the current restriction $\sigma_{t-1}$ has encoding length at most $|\rho_r| + O(W_r^3)$. Thus the input length $|z|$ and workspace $S = C_0 (e+1)^2 W_r^4$ of $\mathcal{U}$ in Lemma 4.3(4) satisfy $|z| + S \le C_1'\, N^{\frac{1}{8 c_{\mathrm{red}}}}$ (by Inequalities 1–2, with universal constant $C_1'$ independent of $e, r$).
  3. Reducing each $\mathcal{U}$-query to $K = \mathrm{TQBF}$ takes deterministic time at most $C_{\mathrm{red}} (C_1' N^{\frac{1}{8 c_{\mathrm{red}}}})^{c_{\mathrm{red}}} = O(N^{1/8})$ (with universal constant independent of $e, r$).
  4. Across all $2W_r$ rounds (plus the final leaf check), $\mathcal{T}_{e, r}$ makes at most $4(2W_r + 1) + 2W_r \cdot (1 + W_r(W_r + 1)) \le 6 W_r^3 \le 6 N^{1/8}$ queries to $K$ and at most $2 W_r^2 \le 2 N^{1/8}$ additional queries to $R$. Hence computing $m_{e, r}$ takes deterministic time $O(N^{1/4})$.
  5. Exact rational arithmetic for $d_e^{K\oplus R}(w)$ multiplies at most $r_{\max}(N)$ fractions with numerators and denominators $\le 13$, so all numerators and denominators have bit-length $O(r_{\max}(N)) = O(\log\log N)$, and the final weighted sum for $d^{K\oplus R}(w)$ takes $O(r_{\max}(N)^3) = O(\log^3 N)$ time.
  Summing over all at most $(r_{\max}(N) + 1)^2 = O(\log^2 N)$ pairs $(e, r)$ plus $O(N)$ time to read $w$ gives total deterministic time $O(N + N^{1/4}\log^2 N) = O(N)$ (certainly $O(N^2)$ even on a single-tape Turing machine). Hence $d^{K\oplus R}$ is $\mathrm{p}^{K\oplus R}$-computable (and therefore $\mathrm{p}_2^{K\oplus R}$-computable).

**Step 4 (Almost-Sure Success on $\mathrm{disjNP}^{K\oplus R}$).** Fix $e = \langle M_{A, e}, M_{B, e}, k \rangle \in \mathbb{N}$ and let
$$E_e := \big\{ R \subseteq \{0, 1\}^* : L(M_{A, e}^{K\oplus R}) \cap L(M_{B, e}^{K\oplus R}) = \emptyset \big\}.$$
Consider the filtration $\mathcal{G}_r := \sigma(R \upharpoonright_{\{0,1\}^{\le m_r}})$ for $r \ge r_0(e)$, where $m_r = n_{r-1}^k$. Since $m_r < m_{r+1}$ and $m_r \to \infty$, $(\mathcal{G}_r)_{r \ge r_0(e)}$ is an increasing filtration generating the full Borel $\sigma$-algebra on $\{0, 1\}^{\{0,1\}^*}$, and $E_e$ is a countable intersection of cylinder events (hence measurable). By Lévy's $0$–$1$ Law (Doob's bounded martingale convergence theorem applied to $\Pr[E_e \mid \mathcal{G}_r]$),
$$\Pr[E_e \mid \mathcal{G}_r] \xrightarrow[r \to \infty]{} \mathbf{1}_{E_e} \qquad \text{almost surely.}$$
In particular, for almost every $R \in E_e$,
$$\varepsilon_r(R) := \Pr\big[0^{n_r} \in L(M_{A, e}^{K\oplus R}) \cap L(M_{B, e}^{K\oplus R}) \;\big|\; \mathcal{G}_r\big] \le 1 - \Pr[E_e \mid \mathcal{G}_r] \xrightarrow[r \to \infty]{} 0.$$
Next, let $r_1(e) \ge r_0(e)$ be large enough that for all $r \ge r_1(e)$, the Bazzi–Razborov error bound from Lemma 4.3(3) satisfies $\delta(W_r) \le 10^{-4}$. For each $r \ge r_0(e)$, define $\widetilde{T}_e(0^{n_r}) \in \{-1, 0, 1\}$ as in Theorem 4.4 (equal to $1$ if $0^{n_r} \in L(M_{A, e}^{K\oplus R})$, $-1$ if $0^{n_r} \in L(M_{B, e}^{K\oplus R}) \setminus L(M_{A, e}^{K\oplus R})$, and $0$ otherwise), and set
$$X_r := \ln m_{e, r}\!\big(\widetilde{T}_e(0^{n_r})\big), \qquad Y_r := X_r - \mathbb{E}[X_r \mid \mathcal{G}_r].$$
Check the martingale-difference properties for all $r \ge r_1(e)$:
1. **Adaptivity:** Both $\widetilde{T}_e(0^{n_r})$ and $m_{e, r}$ depend only on $R$-queries of length $\le W_r = n_r^k = m_{r+1}$, so $X_r$ and $Y_r$ are $\mathcal{G}_{r+1}$-measurable.
2. **Zero Conditional Mean & Uniform Boundedness:** $\mathbb{E}[Y_r \mid \mathcal{G}_r] = 0$, and since $m_{e, r}(b) \in \{\frac{1}{2}, \frac{4}{5}, 1, \frac{13}{10}, \frac{4}{3}\}$, we have $|X_r| \le \ln 2 < 1$, hence $|Y_r| \le 2$ everywhere.
3. **Conditional Positive Drift:** Conditioned on $\mathcal{G}_r$ (i.e., given $\rho_r = R \upharpoonright_{\le m_r}$), all $R$-bits of length $> m_r$ are uniform and independent. Hence by Theorem 4.4(2), whenever $r \ge r_1(e)$ and $\varepsilon_r(R) \le \frac{1}{2000}$, we have $\mathbb{E}[X_r \mid \mathcal{G}_r] > \frac{1}{200}$.

By the Azuma–Hoeffding inequality applied to $S_T := \sum_{r = r_1(e)}^{r_1(e) + T - 1} Y_r$ for each integer $T \ge 1$,
$$\Pr\left[\left|\frac{1}{T} S_T\right| \ge \frac{1}{400}\right] \le 2 \exp\!\left(-\frac{(T/400)^2}{2 \cdot T \cdot 2^2}\right) = 2 \exp\!\left(-\frac{T}{1{,}280{,}000}\right).$$
Since $\sum_{T=1}^{\infty} 2 \exp(-T / 1{,}280{,}000) < \infty$, the First Borel–Cantelli Lemma implies that almost surely there exists $T_0(R)$ such that $|\frac{1}{T} S_T| < \frac{1}{400}$ for all $T \ge T_0(R)$.

Now let $R \in E_e$ lie in the full-measure intersection of the Lévy convergence event ($\varepsilon_r(R) \to 0$) and the Azuma–Hoeffding event. Then there exists $r^*(R) \ge r_1(e)$ such that $\varepsilon_r(R) \le \frac{1}{2000}$ — and hence $\mathbb{E}[X_r \mid \mathcal{G}_r] > \frac{1}{200}$ — for all $r \ge r^*(R)$, while $\mathbb{E}[X_r \mid \mathcal{G}_r] \ge -1$ for all $r_1(e) \le r < r^*(R)$. Thus for all sufficiently large $T$,
$$\frac{1}{T} \sum_{r = r_1(e)}^{r_1(e) + T - 1} \mathbb{E}[X_r \mid \mathcal{G}_r] > \frac{1}{200} - \frac{2\big(r^*(R) - r_1(e)\big)}{T} \ge \frac{1}{300},$$
and therefore
$$\frac{1}{T} \sum_{r = r_1(e)}^{r_1(e) + T - 1} X_r > \frac{1}{300} - \frac{1}{400} = \frac{1}{1200}.$$
Consequently,
$$\sum_{r = r_0(e)}^{r_1(e) + T - 1} X_r \ge \frac{T}{1200} - \big(r_1(e) - r_0(e)\big)\ln 2 \xrightarrow[T \to \infty]{} +\infty.$$
Finally, because $R \in E_e$, the pair $(A_e^H, B_e^H) := (L(M_{A, e}^H), L(M_{B, e}^H))$ is disjoint, so $\widetilde{T}_e(0^{n_r})$ agrees identically with the pair encoding $T_e[2^{n_r} - 1]$ for all $r \ge r_0(e)$. Setting $N_T := 2^{n_{r_1(e) + T - 1}}$, we obtain
$$d^{K\oplus R}\big(T_e[0..N_T - 1]\big) \ge 2^{-(e+1)}\, d_e^{K\oplus R}\big(T_e[0..N_T - 1]\big) = 2^{-(e+1)} \exp\!\left(\sum_{r = r_0(e)}^{r_1(e) + T - 1} X_r\right) \xrightarrow[T \to \infty]{} +\infty.$$
Thus $d^{K\oplus R}$ succeeds on $(A_e^H, B_e^H)$ for almost every $R \in E_e$. Taking the countable union of the measure-$0$ exceptional sets over all $e \in \mathbb{N}$ shows that for Lebesgue-almost every $R$, $d^{K\oplus R}$ succeeds on every $(A, B) \in \mathrm{disjNP}^{K\oplus R}$. $\square$

---

## 5. Proof of Fortnow–Lutz–Mayordomo Conjecture 6.6

**Corollary 5.1 (Resolution of Conjecture 6.6).** *There exists an oracle $H$ (indeed, $H = K \oplus R$ with $K = \mathrm{TQBF}$ for Lebesgue-almost every oracle $R$) relative to which $\mu(\mathrm{NP}^H \mid \mathrm{EXP}^H) \neq 0$ and $\mu(\mathrm{disjNP}^H \mid \mathrm{disjEXP}^H) = 0$.*

**Proof.** Let $\mathcal{R}_1$ be the Lebesgue measure-$1$ set of oracles $R$ guaranteed by Theorem 3.2 (where $\mu(\mathrm{NP}^{K\oplus R}\mid\mathrm{EXP}^{K\oplus R}) \neq 0$), and let $\mathcal{R}_2$ be the Lebesgue measure-$1$ set of oracles $R$ guaranteed by Theorem 4.5 (where $\mu_{\mathrm{p}}^{K\oplus R}(\mathrm{disjNP}^{K\oplus R}) = 0$, hence $\mu(\mathrm{disjNP}^{K\oplus R}\mid\mathrm{disjEXP}^{K\oplus R}) = 0$). Then $\mathcal{R}_1 \cap \mathcal{R}_2$ has Lebesgue measure $1$ (in particular, is nonempty). Any $R \in \mathcal{R}_1 \cap \mathcal{R}_2$ yields $H := K \oplus R$ satisfying Conjecture 6.6. $\square$

*(Remark: As an immediate specialization via the embedding $L \mapsto (L, \overline{L})$, Theorem 4.5 also supplies a complete, self-contained proof of the unpublished Impagliazzo–Rudich claim cited in `section6short.tex` that $\mu(\mathrm{NP}^{K\oplus R} \cap \mathrm{coNP}^{K\oplus R} \mid \mathrm{EXP}^{K\oplus R}) = 0$ for almost every $R$.)*

---

## 6. Independent Exact Computational Verification

The zero-float exact verification script [verify.py](file:///Users/kolinhuang/Documents/open-math/targets/fortnow-2009-disjnp-measure-oracle/verify.py) (using only `int` and `fractions.Fraction`, verified AST-free of floating point) executes five independent suites and prints `PASS`:
1. **Suite 1:** Exact conservation of all five rational bet triples under $(\frac{1}{4}, \frac{3}{8}, \frac{3}{8})$, exact rational Taylor/series lower bounds on $\ln\frac{13}{10}, \ln\frac{1}{2}, \ln\frac{4}{3}, \ln\frac{4}{5}$ and upper bound on $\ln\frac{5}{3}$, exact verification of $\Pr[\ell \in \mathcal{L}_{\mathrm{stop}}] > \frac{28}{1000}$ and expected log-capital drift $> \frac{1}{200}$, and exact Azuma–Hoeffding denominator check.
2. **Suite 2:** Exhaustive verification of Reimer's Butterfly Theorem $|U \square V| \le |U \cap \overline{V}|$ and Dual BKR $|D(A, B)| \le 2^m |A \cap B|$ across all $256 \times 256 = 65{,}536$ pairs on $\{0, 1\}^3$ (`0` violations), plus fiber-by-fiber verification of Lemma 4.1's exact chain $|D(A, B) \cap \Omega(E, z_E)| \le |A' \square \overline{B'}| \le |A' \cap B'|$ across $9{,}720$ fibers on $\{0, 1\}^4$.
3. **Suite 3:** Exact `Fraction` simulation of Theorem 4.4's deterministic $2W$-round Markov–Dual-BKR tree on four DNF-pair families (exact-disjoint cyclic difference cover, branching-gate, constant-$\varepsilon$ leaky branching-gate, and sparse near-threshold pairs), asserting the deterministic hit bound $\sum K_t \le W$, the round-by-round Dual BKR inequality, the Markov active-leaf bound $\le 2\varepsilon/\alpha$, positive exact log-capital gain, and exact conservation across all $40$ ternary prefixes of length $0..3$.
4. **Suite 4:** Exact verification of $\mathrm{ord}_{3^{\ell+1}}(2) = 2\cdot 3^\ell$ (irreducibility of $\Phi_{3^{\ell+1}}(X)$ over $\mathbb{F}_2$) for $\ell = 0..8$ and exhaustive verification of exact $3$-wise uniformity over $\mathbb{F}_{2^2}$ and $2$-wise uniformity over $\mathbb{F}_{2^6}$.
5. **Suite 5:** Exact verification of the Part I witness-count formula $M_{k,n}$ and its bias bound $\le 2^{-L/2}$, collision-free injectivity of $516$ prefix-free codes $\langle x, y, i \rangle_k$, and exact integer verification of both Part II tower inequalities across $150$ parameter triples $(c_{\mathrm{red}}, e, k)$.

---

## 7. References

- L. M. J. Bazzi, *"Polylogarithmic independence can fool DNF formulas"*, *SIAM J. Comput.* **38**(6):2413–2476 (2009); preliminary version in *FOCS 2007*.
- C. Borgs, J. T. Chayes, and D. Randall, *"The van den Berg–Kesten–Reimer inequality: a review"*, in *Perplexing Problems in Probability*, Progress in Probability **44**, Birkhäuser (1999), pp. 159–173.
- L. Fortnow, J. H. Lutz, and E. Mayordomo, *"Inseparability and Strong Hypotheses for Disjoint NP Pairs"*, `arXiv:0902.2674v2`/`v4`; *STACS 2010*, pp. 395–404; *Theory of Computing Systems* **51**(2):229–247 (2012), `DOI:10.1007/s00224-011-9326-7`.
- J. Kahn, M. Saks, and C. Smyth, *"A dual version of Reimer's inequality and a proof of Rudich's conjecture"*, *Proc. 15th IEEE CCC* (2000), pp. 98–103; journal version *"The Dual BKR Inequality and Rudich's Conjecture"*, *Comb. Probab. Comput.* **20**(2):257–266 (2011).
- S. M. Kautz and P. B. Miltersen, *"Relative to a random oracle, NP is not small"*, *Proc. 9th Structure in Complexity Theory* (1994), pp. 162–174; *J. Comput. Syst. Sci.* **53**(2):235–250 (1996).
- A. A. Razborov, *"A simple proof of Bazzi's theorem"*, *ACM Trans. Comput. Theory* **1**(1), Article 3 (2009).
- D. Reimer, *"Proof of the van den Berg–Kesten conjecture"*, *Comb. Probab. Comput.* **9**(1):27–32 (2000).
- L. J. Stockmeyer and A. R. Meyer, *"Word problems requiring exponential time"*, *Proc. 5th ACM STOC* (1973), pp. 1–9.
