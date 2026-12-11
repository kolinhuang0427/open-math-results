# Disproof of $\mathrm{P} = \bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\}$

## 1. Problem Statement and Verdict

In Allender, Buhrman, and Koucký (*What Can be Efficiently Reduced to the Kolmogorov-Random Strings?*, ECCC TR04-044, June 1, 2004; conference version *STACS 2004*, pp. 584–595, `doi:10.1007/978-3-540-24749-4_51`; journal version *Annals of Pure and Applied Logic* 138(1–3):2–19, 2006, `doi:10.1016/j.apal.2005.06.003`), Theorem 5 (§1.1, p. 4; proved as Theorem 13, §3.2, pp. 12–13) establishes that
$$\mathrm{P} = \mathrm{REC} \cap \bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\},$$
where $U$ ranges over all universal plain Turing machines (§2, pp. 5–6), $C_U(x) = \min\{|p| : U(p) = x\}$ denotes plain Kolmogorov complexity with respect to $U$, $R_{C_U} = \{x \in \{0,1\}^* : C_U(x) \ge |x|\}$ is the set of $C_U$-random strings, $\le_{\mathrm{dtt}}^{\mathrm{P}}$ denotes polynomial-time disjunctive truth-table reducibility (§2.1, pp. 6–7), and $\mathrm{REC}$ denotes the class of decidable languages. Section 5 (*"Conclusions and Open Problems"*, p. 16) of ECCC TR04-044 asks verbatim:

> *"Can one improve Theorem 5, to show that $\mathrm{P}$ is equal to $\bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\}$? (I.e., is every set in this intersection already decidable?)"*

**Verdict: NO.** The restriction $\mathrm{REC} \cap$ cannot be removed.

We construct an explicit **undecidable** (in fact, Turing-complete $\Pi_1^0$) language $A \subseteq \{0,1\}^*$ such that $A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}$ for **every** additively optimal plain decompressor $U$ (and in particular for every universal plain Turing machine $U$ under the definition of TR04-044 §2 or any stricter definition). Moreover, for every such $U$, the reduction runs in deterministic time $O(n^2 \log n)$ on a multi-tape Turing machine (and $O(n^3)$ on a single-tape Turing machine).

Consequently:
$$\mathrm{P} \subsetneq \bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\} \subseteq \bigcap_U \{A : A \le_{\mathrm{tt}}^{\mathrm{P}} R_{C_U}\} \subseteq \bigcap_U \mathrm{P}^{R_{C_U}}.$$
In particular, $\bigcap_U \mathrm{P}^{R_{C_U}}$ also contains an undecidable language, contrasting sharply with prefix-free complexity $K_U$ (where Cai, Downey, Epstein, Lempp, and Miller, *LMCS* 2014, proved $\bigcap_U \{A : A \le_{\mathrm{tt}} R_{K_U}\} = \mathrm{REC}$) and settling the corresponding question raised in Milovanov (*arXiv:2605.16261*, May 2026, §1).

---

## 2. Preliminaries and Definitions

- **Plain decompressors and additive optimality.** A *plain decompressor* is a partial computable function $U : \{0,1\}^* \rightharpoonup \{0,1\}^*$. Its plain Kolmogorov complexity is
  $$C_U(y) := \min \big(\{|p| : p \in \{0,1\}^*,\; U(p) = y\} \cup \{\infty\}\big),$$
  and its set of random strings is $R_{C_U} := \{y \in \{0,1\}^* : C_U(y) \ge |y|\}$.
  A plain decompressor $U$ is *additively optimal* if for every plain decompressor $M : \{0,1\}^* \rightharpoonup \{0,1\}^*$ there exists a constant $c_M \in \mathbb{N}$ such that $C_U(y) \le C_M(y) + c_M$ for all $y \in \{0,1\}^*$. Every universal plain Turing machine in TR04-044 §2 is additively optimal.

  For every additively optimal plain decompressor $U$, both $R_{C_U}$ and $\overline{R_{C_U}} = \{0,1\}^* \setminus R_{C_U}$ are nonempty:
  - For every $n \ge 1$, there are $2^n$ strings of length $n$ and only $2^n - 1$ binary strings of length $< n$, so by the pigeonhole principle there exists $y_1 \in \{0,1\}^n$ with $C_U(y_1) \ge n$, i.e., $y_1 \in R_{C_U}$.
  - Let $M_0$ output $0^m$ on input $\mathrm{bin}(m)$ (the binary representation of $m \ge 1$ without leading zeros, of length $\lfloor \log_2 m \rfloor + 1$). By additive optimality, $C_U(0^m) \le \lfloor \log_2 m \rfloor + 1 + c_{M_0} < m$ for all sufficiently large $m$, giving $y_0 = 0^m \notin R_{C_U}$.

- **Disjunctive truth-table reductions.** A language $A \subseteq \{0,1\}^*$ is *computably disjunctively truth-table reducible* to $R$ ($A \le_{\mathrm{dtt}} R$) if there exists a total computable function $Q$ mapping each $x \in \{0,1\}^*$ to a nonempty finite list of strings $Q(x) = (q_1, \dots, q_m)$ such that
  $$x \in A \;\Longleftrightarrow\; \bigvee_{i=1}^m [q_i \in R] \;\Longleftrightarrow\; Q(x) \cap R \neq \emptyset.$$
  It is *polynomial-time disjunctively truth-table reducible* to $R$ ($A \le_{\mathrm{dtt}}^{\mathrm{P}} R$) if $Q$ is computable in deterministic polynomial time in $|x|$ (TR04-044 §2.1).

---

## 3. Self-Contained Proof of Kummer's Theorem for Optimal Decompressors

Our main construction uses Kummer's theorem (STACS 1996): for every additively optimal plain decompressor $U$ and every c.e. set $W \subseteq \mathbb{N}$, $\overline{W} \le_{\mathrm{dtt}} R_{C_U}$. For complete rigor and self-containment—and to make explicit that *only* additive optimality of $U$ is required, with no Gödel-numbering or recursion-theorem assumptions—we give a full proof below.

### Lemma 1 (Kummer 1996)
*Let $U : \{0,1\}^* \rightharpoonup \{0,1\}^*$ be any additively optimal plain decompressor, and let $W \subseteq \mathbb{N}$ be any computably enumerable set. Then there exists a total computable function $Q_U$ mapping each $x \in \mathbb{N}$ (represented in binary) to a nonempty finite list of binary strings $Q_U(x) \subset \{0,1\}^*$ such that for every $x \in \mathbb{N}$,*
$$x \notin W \;\Longleftrightarrow\; Q_U(x) \cap R_{C_U} \neq \emptyset.$$

#### Proof of Lemma 1

Fix a deterministic Turing machine computing $U$ and a computable enumeration $W = \bigcup_{s=0}^\infty W_s$ with finite stages $W_0 \subseteq W_1 \subseteq W_2 \subseteq \cdots$. For every $n \ge 1$ and $s \ge 0$, define the finite computable set
$$O_n[s] := \big\{y \in \{0,1\}^n : \exists p \in \{0,1\}^{< n} \text{ such that } U(p) \text{ halts in at most } s \text{ steps with output } y\big\},$$
and let $O_n := \bigcup_{s=0}^\infty O_n[s] = \{0,1\}^n \setminus R_{C_U}$. Because $U$ is single-valued and $|\{0,1\}^{< n}| = 2^n - 1$, we have
$$|O_n[s]| \le |O_n| \le 2^n - 1 \qquad \text{for all } n \ge 1,\; s \ge 0.$$

**Prefix-free parameter encoding.** For every integer $d \ge 1$, let $\mathrm{delim}(d) \in \{0,1\}^*$ be obtained by doubling each bit of the standard binary representation of $d$ (which has length $\lfloor \log_2 d \rfloor + 1$ and starts with `1`) and appending `01`. Then $|\mathrm{delim}(d)| = 2\lfloor \log_2 d \rfloor + 4$, and $\{\mathrm{delim}(d) : d \ge 1\}$ is a prefix-free computable set: reading two bits at a time uniquely recovers $d$ and any trailing suffix $p$ from $\mathrm{delim}(d) \cdot p$.

We construct a single plain decompressor $M : \{0,1\}^* \rightharpoonup \{0,1\}^*$ as follows: on input $w \in \{0,1\}^*$, if $w = \mathrm{delim}(d) \cdot p$ for some $d \ge 1$ and $p \in \{0,1\}^*$, set $M(w) := M_d(p)$ (defined below); otherwise $M(w)$ diverges.

**Construction of $M_d$ for a fixed $d \ge 1$.** Let $K := 2^d$. We run a stage-by-stage procedure ($s = 1, 2, 3, \dots$) that enumerates pairs $(p, y)$ into the graph of $M_d$, while maintaining:
- for each level $k \in \{0, 1, \dots, K - 1\}$, an integer counter $c_k$ (initially $0$), and for each $x < c_k$ a length $n_{k, x} > d$ and a nonempty finite set $S_{k, x} \subseteq \{0,1\}^{n_{k, x}}$ with $|S_{k, x}| \le 2^{n_{k, x} - d}$;
- for each length $n > d$, a status
  $$\mathrm{st}(n) \in \big\{\mathrm{free}(k) : 0 \le k < K\big\} \cup \big\{\mathrm{assigned}(k, x) : 0 \le k < K,\; x \in \mathbb{N}\big\} \cup \{\mathrm{compressed}\},$$
  initially $\mathrm{st}(n) = \mathrm{free}(0)$ for all $n > d$.

At stage $s = 1, 2, 3, \dots$, execute Steps 1–3 in order:

1. **Promotion on coverage:** For each length $n$ with $d < n \le s$ currently having $\mathrm{st}(n) = \mathrm{assigned}(k, x)$: if $S_{k, x} \subseteq O_n[s]$, set $\mathrm{st}(n) := \mathrm{free}(k + 1)$. (We verify in Claim 1.2 below that $k + 1 < K$ always holds.)
2. **Compression on $W$-entry:** For each length $n$ with $d < n \le s$ still having $\mathrm{st}(n) = \mathrm{assigned}(k, x)$: if $x \in W_s$, list the elements of $S_{k, x}$ in lexicographic order as $y_0, \dots, y_{m-1}$ (where $1 \le m \le 2^{n-d}$), let $p_j \in \{0,1\}^{n-d}$ be the $(n-d)$-bit binary representation of $j$ for each $0 \le j < m$, enumerate $(p_j, y_j)$ into the graph of $M_d$, and set $\mathrm{st}(n) := \mathrm{compressed}$.
3. **Assignment:** For $k = 0, 1, \dots, K - 1$ (in increasing order): if there exists a length $n$ with $d < n \le s$ and $\mathrm{st}(n) = \mathrm{free}(k)$, let $n$ be the least such length, set $x := c_k$, define $n_{k, x} := n$, define $S_{k, x}$ to be the lexicographically first $\min(2^{n-d},\; 2^n - |O_n[s]|)$ strings in $\{0,1\}^n \setminus O_n[s]$, set $\mathrm{st}(n) := \mathrm{assigned}(k, x)$, and increment $c_k := c_k + 1$.

Notice that since $|O_n[s]| \le 2^n - 1$ and $n > d$, we always have $1 \le |S_{k, x}| \le 2^{n-d}$.

**Claim 1.1 ($M_d$ and $M$ are well-defined partial computable functions).**
For each $d \ge 1$, pairs $(p, y)$ with $|p| = n - d$ are enumerated into $M_d$ only in Step 2 when length $n$ transitions to $\mathrm{compressed}$. Because a length in status $\mathrm{compressed}$ never changes status again, each input length $n - d$ is defined at most once, on pairwise distinct strings $p_0, \dots, p_{m-1} \in \{0,1\}^{n-d}$. Thus each $M_d$ is single-valued and partial computable, and since $\{\mathrm{delim}(d)\}$ is prefix-free, $M$ is a well-defined plain decompressor.

**Claim 1.2 (Density invariant).**
*For every fixed $d \ge 1$ (with $K = 2^d$), whenever a length $n > d$ enters status $\mathrm{free}(k)$ at stage $s$ (with $s = 0$ for the initial status $\mathrm{free}(0)$), we have $|O_n[s]| \ge k \cdot 2^{n - d}$. In particular, no length ever enters $\mathrm{free}(K)$, so $k + 1 < K$ always holds in Step 1.*

*Proof.* We induct on $k \ge 0$. For $k = 0$, $|O_n[0]| \ge 0$ is trivial. For the inductive step, suppose $n$ transitions from $\mathrm{assigned}(k, x)$ to $\mathrm{free}(k + 1)$ in Step 1 of stage $s$. Let $t_0 < s$ be the stage in which Step 3 assigned $n$ to $\mathrm{assigned}(k, x)$ from $\mathrm{free}(k)$ (note $t_0 < s$ because Step 3 runs after Step 1). By the induction hypothesis and monotonicity of $O_n[\cdot]$, $|O_n[t_0]| \ge k \cdot 2^{n - d}$. By construction, $S_{k, x} \subseteq \{0,1\}^n \setminus O_n[t_0]$ has size $\min(2^{n - d},\; 2^n - |O_n[t_0]|)$, and Step 1 triggered because $S_{k, x} \subseteq O_n[s]$. Since $O_n[t_0] \subseteq O_n[s]$ and $S_{k, x} \cap O_n[t_0] = \emptyset$,
$$|O_n[s]| \;\ge\; |O_n[t_0]| + |S_{k, x}|.$$
If $|S_{k, x}| < 2^{n - d}$, then $|S_{k, x}| = 2^n - |O_n[t_0]|$, yielding $|O_n[s]| \ge 2^n$, which contradicts $|O_n[s]| \le 2^n - 1$. Therefore $|S_{k, x}| = 2^{n - d}$, and hence
$$|O_n[s]| \;\ge\; |O_n[t_0]| + 2^{n - d} \;\ge\; (k + 1) \cdot 2^{n - d}.$$
Finally, since $|O_n[s]| \le 2^n - 1 < 2^d \cdot 2^{n - d} = K \cdot 2^{n - d}$, no length can ever reach $\mathrm{free}(K)$. $\square$

**Choosing $d^*$.** Because $U$ is additively optimal, there exists a constant $c_M \in \mathbb{N}$ such that $C_U(y) \le C_M(y) + c_M$ for all $y \in \{0,1\}^*$. Set $d^* := 2c_M + 26$. Since $2\log_2 d \le d/2$ for all $d \ge 16$ (at $d = 16$, $2\log_2 16 = 8 = 16/2$, and $\frac{d}{dx}(x/2 - 2\log_2 x) = \frac{1}{2} - \frac{2}{x\ln 2} > 0$ for $x \ge 6$), we have $d^* \ge 26 > 16$ and
$$2\lfloor \log_2 d^* \rfloor + 5 + c_M \;\le\; \frac{d^*}{2} + 5 + c_M \;=\; c_M + 13 + 5 + c_M \;<\; 2c_M + 26 \;=\; d^*.$$
Hence, for every $n > d^*$ and every $y \in \{0,1\}^n$ output by $M_{d^*}(p)$ with $|p| = n - d^*$, we have $M(\mathrm{delim}(d^*)\cdot p) = y$ and
$$C_U(y) \;\le\; |\mathrm{delim}(d^*)| + |p| + c_M \;=\; (2\lfloor \log_2 d^* \rfloor + 4 + c_M) + (n - d^*) \;\le\; n - 1 \;<\; n,$$
so $y \in O_n$ (i.e., $y \notin R_{C_U}$). From now on, fix $d = d^*$ and $K = 2^{d^*}$.

**Claim 1.3 (Maximal infinite level).**
Notice that for any fixed $n > d^*$ and $k \in \{0, \dots, K-1\}$, once $n$ leaves $\mathrm{free}(k)$ via Step 3 to $\mathrm{assigned}(k, x)$, its status can subsequently move only to $\mathrm{compressed}$ or to $\mathrm{free}(k+1)$ and higher levels—never back to $\mathrm{free}(k)$. Hence each $n$ enters $\mathrm{free}(k)$ at most once. Because Step 3 always selects the *least* $n \le s$ in $\mathrm{free}(k)$, every length $n$ that ever enters $\mathrm{free}(k)$ is eventually assigned in Step 3 (incrementing $c_k$).

In particular, since every $n > d^*$ starts in $\mathrm{free}(0)$, we have $\lim_{s \to \infty} c_0(s) = \infty$. Let
$$k^* := \max\big\{k \in \{0, 1, \dots, K - 1\} : \lim_{s \to \infty} c_k(s) = \infty\big\}.$$
Then only finitely many lengths $n > d^*$ ever enter $\mathrm{free}(k^* + 1)$: if $k^* = K - 1$ then zero lengths do (by Claim 1.2), and if $k^* < K - 1$ then every length entering $\mathrm{free}(k^* + 1)$ is assigned and increments $c_{k^* + 1}$, which stays bounded by maximality of $k^*$. Since distinct $x \in \mathbb{N}$ receive distinct lengths $n_{k^*, x}$ (as each $n$ enters $\mathrm{free}(k^*)$ at most once), there exists $x_0 \in \mathbb{N}$ such that for **all** $x \ge x_0$, the length $n_{k^*, x}$ never enters $\mathrm{free}(k^* + 1)$.

**Definition and correctness of $Q_U$.** Fix one string $y_1 \in R_{C_U}$ and one string $y_0 \notin R_{C_U}$. Define $Q_U(x)$ on input $x \in \mathbb{N}$ as follows:
- If $x < x_0$: output the 1-element list $(y_0)$ if $x \in W$, and $(y_1)$ if $x \notin W$ (using a finite lookup table of size $x_0$).
- If $x \ge x_0$: simulate the construction of $M_{d^*}$ stage by stage until $c_{k^*} > x$, and output the nonempty finite list of strings in $S_{k^*, x}$.

Because $\lim_{s \to \infty} c_{k^*}(s) = \infty$, $Q_U$ halts on every $x \in \mathbb{N}$ and is therefore **total computable**. Correctness for $x < x_0$ is immediate. For $x \ge x_0$, let $n = n_{k^*, x}$ and let $t_0 \ge n$ be the stage at which Step 3 assigned $n$ to $\mathrm{assigned}(k^*, x)$:
- If $x \in W$, choose $s \ge t_0 + 1$ with $x \in W_s$. If $n$ leaves $\mathrm{assigned}(k^*, x)$ via Step 1 at or before stage $s$, then $S_{k^*, x} \subseteq O_n$ holds directly. Otherwise, $n$ leaves $\mathrm{assigned}(k^*, x)$ via Step 2 (at or before stage $s$), so $M_{d^*}$ compresses every $y \in S_{k^*, x}$ to length $n - d^*$, whence $C_U(y) < n$ and again $S_{k^*, x} \subseteq O_n$. Thus $Q_U(x) \cap R_{C_U} = \emptyset$.
- If $x \notin W$, then Step 2 never triggers on $n$ while $\mathrm{st}(n) = \mathrm{assigned}(k^*, x)$. Suppose for contradiction that $S_{k^*, x} \cap R_{C_U} = \emptyset$, i.e., $S_{k^*, x} \subseteq O_n = \bigcup_s O_n[s]$. Because $S_{k^*, x}$ is finite, there exists a least stage $s \ge t_0 + 1$ such that $S_{k^*, x} \subseteq O_n[s]$. At stage $s$, $n \le t_0 < s$ still has status $\mathrm{assigned}(k^*, x)$, so Step 1 transitions $n$ to $\mathrm{free}(k^* + 1)$, contradicting the choice of $x \ge x_0$. Thus $Q_U(x) \cap R_{C_U} \neq \emptyset$.

This proves Lemma 1. $\blacksquare$

---

## 4. Main Theorem: An Undecidable Language in $\bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\}$

### Construction of the Counterexample Language $A$

Fix a concrete standard step-by-step universal deterministic multi-tape Turing machine $M_{\mathrm{univ}}$ over binary input alphabet $\{0,1\}$, together with a standard prefix-free binary encoding $M \mapsto \mathrm{enc}(M) \in \{0,1\}^*$ of all deterministic Turing machines, such that:
1. On input $p = \mathrm{enc}(M) \cdot w$, $M_{\mathrm{univ}}(p)$ halts if and only if $M(w)$ halts, and when it halts it executes at least one step of $M_{\mathrm{univ}}$ per simulated step of $M$:
   $$\mathrm{time}_{M_{\mathrm{univ}}}\big(\mathrm{enc}(M) \cdot w\big) \;\ge\; \mathrm{time}_M(w).$$
2. On any input $p$ not starting with a valid $\mathrm{enc}(M)$, $M_{\mathrm{univ}}(p)$ diverges.
3. Because $M_{\mathrm{univ}}$ is a single fixed deterministic multi-tape Turing machine, simulating $M_{\mathrm{univ}}(p)$ for $s$ steps takes deterministic time $O(s \log s + |p|)$ on a multi-tape Turing machine (and $O(s^2 + |p|^2)$ on a single-tape Turing machine).

Define the halting set $H := \{p \in \{0,1\}^* : M_{\mathrm{univ}}(p) \text{ halts}\}$, and for each integer $k \ge 1$ let $H_{\le k} := H \cap \{0,1\}^{\le k}$ and define the Busy-Beaver threshold
$$\mathrm{BB}(k) := \max \Big(\{2^k\} \cup \big\{\mathrm{time}_{M_{\mathrm{univ}}}(p) : p \in H_{\le k}\big\}\Big).$$
(Since $H_{\le k}$ is finite, $\mathrm{BB}(k) \in \mathbb{N}$ is well-defined and finite for every $k \ge 1$.)

Now define the language $A \subseteq \{0,1\}^*$ by
$$A := \big\{1^k 0^s : k \ge 1,\; s \ge \mathrm{BB}(k)\big\}.$$

### Theorem 2 (Main Result)
1. *$A$ is a Turing-complete $\Pi_1^0$ (co-c.e.) language; in particular, $A$ is undecidable ($A \notin \mathrm{REC}$).*
2. *For every additively optimal plain decompressor $U$, $A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}$ (in fact, via a disjunctive truth-table reduction running in deterministic time $O(n^2 \log n)$ on a multi-tape Turing machine, or $O(n^3)$ on a single-tape Turing machine).*

Consequently, $\mathrm{P} \subsetneq \bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\}$.

#### Proof of Theorem 2

**Part 1 ($A$ is $\Pi_1^0$ and Turing-complete, hence undecidable).**

First, $x \notin A$ if and only if either $x \notin 1^+ 0^+$, or $x = 1^k 0^s$ with $s < 2^k$, or $x = 1^k 0^s$ and there exists $p \in \{0,1\}^{\le k}$ such that $M_{\mathrm{univ}}(p)$ halts in strictly more than $s$ steps. This condition is computably enumerable, so $\overline{A}$ is $\Sigma_1^0$ and $A$ is $\Pi_1^0$ (hence $A \le_T H$).

Conversely, we show $H \le_T A$. Given an arbitrary program $p \in \{0,1\}^*$, set $k := \max(|p|, 1)$. Query the oracle $A$ on $1^k 0^1, 1^k 0^2, 1^k 0^3, \dots$ until finding the least $s \ge 1$ with $1^k 0^s \in A$. Because $\mathrm{BB}(k) < \infty$, this search halts at $s = \mathrm{BB}(k)$. By definition of $\mathrm{BB}(k)$, every halting program of length at most $k$—and in particular $p$, if $p \in H$—halts within $s$ steps on $M_{\mathrm{univ}}$. Thus simulating $M_{\mathrm{univ}}(p)$ for $s$ steps decides whether $p \in H$. Hence $H \le_T A$. Since $H$ is undecidable, $A$ is undecidable.

**Part 2 ($A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}$ for every additively optimal plain decompressor $U$).**

Fix an arbitrary additively optimal plain decompressor $U$.

*Step 1: Defining an auxiliary c.e. set $W$ and applying Kummer's theorem.*
For each $k \ge 1$, order $\{0,1\}^{\le k}$ length-lexicographically as $u_1, u_2, \dots, u_{2^{k+1}-1}$. For any subset $F \subseteq \{0,1\}^{\le k}$, let $\chi_F \in \{0,1\}^{2^{k+1}-1}$ be its characteristic string ($(\chi_F)_j = 1 \iff u_j \in F$), let
$$w(k, F) := 1 \cdot \chi_F \in \{0,1\}^{2^{k+1}},$$
and let $\mathrm{code}(k, F) \in \mathbb{N}$ be the natural number whose standard binary representation is $w(k, F)$. Since $|w(k, F)| = 2^{k+1}$ uniquely determines $k$ and the remaining $2^{k+1} - 1$ bits determine $F$, the map $(k, F) \mapsto \mathrm{code}(k, F)$ is injective and computably invertible. Define
$$W := \big\{\mathrm{code}(k, F) : k \ge 1,\; F \subseteq \{0,1\}^{\le k},\; F \cap H \neq \emptyset\big\} \subseteq \mathbb{N}.$$
The set $W$ is c.e.: given $m \in \mathbb{N}$, check whether its binary representation has length $2^{k+1}$ for some $k \ge 1$, decode $F \subseteq \{0,1\}^{\le k}$, and dovetail $M_{\mathrm{univ}}(p)$ over all $p \in F$, accepting if any $p \in F$ halts. Note that for all $k \ge 1$ and $F \subseteq \{0,1\}^{\le k}$,
$$\mathrm{code}(k, F) \notin W \;\Longleftrightarrow\; F \cap H = \emptyset.$$

By Lemma 1 applied to $U$ and $W$, there exists a deterministic Turing machine $\mathcal{M}_U$ computing a total function $Q_U$ that maps the binary representation of each $m \in \mathbb{N}$ to a nonempty finite list of binary strings $Q_U(m)$ such that
$$\forall m \in \mathbb{N}, \qquad m \notin W \;\Longleftrightarrow\; Q_U(m) \cap R_{C_U} \neq \emptyset.$$

*Step 2: Dominating the runtime of $\mathcal{M}_U$ by $\mathrm{BB}(k)$.*
For each $k \ge 1$, define
$$T_U(k) := \max \big\{\mathrm{time}_{\mathcal{M}_U}(w(k, F)) : F \subseteq \{0,1\}^{\le k}\big\}.$$
Because $\mathcal{M}_U$ halts on every input and there are only finitely many ($2^{2^{k+1}-1}$) subsets $F \subseteq \{0,1\}^{\le k}$, the function $T_U : \mathbb{N}_{\ge 1} \to \mathbb{N}$ is **total computable**. Let $M_{T_U}$ be a deterministic Turing machine that, given input $\mathrm{bin}(k)$ ($k \ge 1$), computes $T_U(k)$, executes a loop of $T_U(k)$ steps, and then halts. Let $c_U := |\mathrm{enc}(M_{T_U})|$ (a constant depending only on $U$), and for each $k \ge 1$ define the program
$$P_{U, k} := \mathrm{enc}(M_{T_U}) \cdot \mathrm{bin}(k).$$
Then $|P_{U, k}| = c_U + \lfloor \log_2 k \rfloor + 1$, and by Property 1 of $M_{\mathrm{univ}}$,
$$P_{U, k} \in H \qquad \text{and} \qquad \mathrm{time}_{M_{\mathrm{univ}}}(P_{U, k}) \;\ge\; \mathrm{time}_{M_{T_U}}(\mathrm{bin}(k)) \;\ge\; T_U(k).$$

Set $k_0 := 2c_U + 8$. For every $k \ge k_0$, we have $k \ge 8$, so $\lfloor \log_2 k \rfloor + 1 \le k/2$ (equality holds at $k = 8$, and $\frac{d}{dk}(k/2 - \log_2 k - 1) = \frac{1}{2} - \frac{1}{k \ln 2} > 0$ for $k \ge 3$), while $c_U < k/2$ because $k \ge 2c_U + 8$. Therefore, for all $k \ge k_0$,
$$|P_{U, k}| = c_U + \lfloor \log_2 k \rfloor + 1 < \frac{k}{2} + \frac{k}{2} = k,$$
so $P_{U, k} \in H_{\le k}$, and hence
$$\forall k \ge k_0, \qquad \mathrm{BB}(k) \;\ge\; \mathrm{time}_{M_{\mathrm{univ}}}(P_{U, k}) \;\ge\; T_U(k).$$

*Step 3: The polynomial-time disjunctive truth-table reduction $q_U$.*
Hardcode into $q_U$ the following finite data (depending only on $U$):
- the integer $k_0 = 2c_U + 8$ and the $k_0 - 1$ integers $\mathrm{BB}(1), \mathrm{BB}(2), \dots, \mathrm{BB}(k_0 - 1)$;
- one fixed string $y_1 \in R_{C_U}$ and one fixed string $y_0 \notin R_{C_U}$;
- the description of the fixed Turing machine $\mathcal{M}_U$.

On input $x \in \{0,1\}^*$ of length $n = |x|$, the algorithm $q_U(x)$ proceeds as follows:
1. Check whether $x$ has the form $1^k 0^s$ with integers $k \ge 1$ and $s \ge 1$. If not, output the 1-element query list $(y_0)$ and halt.
2. If $1 \le k < k_0$: compare $s$ with the hardcoded value $\mathrm{BB}(k)$. Output $(y_1)$ if $s \ge \mathrm{BB}(k)$, and $(y_0)$ otherwise.
3. If $k \ge k_0$:
   - Check whether $s \ge 2^k$ (by iteratively doubling from $1$ up to $k$ times, stopping if the value exceeds $s$). If $s < 2^k$, output $(y_0)$ and halt.
   - Now $2^k \le s < n$, so $|\{0,1\}^{\le k}| = 2^{k+1} - 1 < 2s$. Enumerate all $2^{k+1} - 1$ strings $p \in \{0,1\}^{\le k}$ in length-lexicographic order. For each $p$, simulate the fixed machine $M_{\mathrm{univ}}(p)$ for $s$ steps, setting bit $\chi_F(p) := 0$ if $M_{\mathrm{univ}}(p)$ halts within $s$ steps and $\chi_F(p) := 1$ otherwise. Let $F(k, s) := \{p \in \{0,1\}^{\le k} : \chi_F(p) = 1\}$.
   - Form the binary string $w := 1 \cdot \chi_{F(k, s)}$ (of length $2^{k+1} \le 2s$) representing $m := \mathrm{code}(k, F(k, s))$.
   - Simulate the fixed machine $\mathcal{M}_U$ on input $w$ for at most $s$ steps.
   - If $\mathcal{M}_U(w)$ halts within $s$ steps, output its query list $Q_U(m)$. Otherwise, output $(y_0)$.

*Step 4: Polynomial running time.*
Let $n = |x|$.
- Step 1 takes $O(n)$ time.
- Step 2 takes $O(n)$ time (comparing $s$ against one of $k_0 - 1$ hardcoded constants).
- In Step 3, checking $s \ge 2^k$ takes $O(n)$ time on a multi-tape TM (and $O(n^2)$ on a 1-tape TM). When $s \ge 2^k$, there are fewer than $2s$ strings $p \in \{0,1\}^{\le k}$, each of length $\le k \le \log_2 s$; simulating the fixed machine $M_{\mathrm{univ}}(p)$ for $s$ steps on each string takes $O(s \log s)$ time on a multi-tape TM (or $O(s^2)$ on a 1-tape TM), for a total of $O(s^2 \log s)$ (multi-tape) or $O(s^3)$ (1-tape). Constructing $w$ of length $\le 2s$ takes $O(s)$ time (or $O(s^2)$ on a 1-tape TM). Simulating the fixed machine $\mathcal{M}_U(w)$ for at most $s$ steps (and copying its output of length at most $s$ if it halts) takes $O(s \log s)$ time on a multi-tape TM (or $O(s^2)$ on a 1-tape TM).

Thus $q_U(x)$ runs in deterministic time $O(n^2 \log n)$ on a multi-tape Turing machine (and $O(n^3)$ on a single-tape Turing machine), which is polynomial in $n$.

*Step 5: Correctness ($x \in A \iff q_U(x) \cap R_{C_U} \neq \emptyset$).*
We check all cases for $x \in \{0,1\}^*$:
- **Case 1 ($x \notin 1^+ 0^+$):** $x \notin A$, and $q_U(x) = (y_0)$, which satisfies $\{y_0\} \cap R_{C_U} = \emptyset$.
- **Case 2 ($x = 1^k 0^s$ with $1 \le k < k_0$):** By Step 2, $q_U(x) = (y_1)$ if $s \ge \mathrm{BB}(k)$ (i.e., $x \in A$) and $q_U(x) = (y_0)$ otherwise. Since $y_1 \in R_{C_U}$ and $y_0 \notin R_{C_U}$, $x \in A \iff q_U(x) \cap R_{C_U} \neq \emptyset$.
- **Case 3 ($x = 1^k 0^s$ with $k \ge k_0$ and $s < 2^k$):** Since $\mathrm{BB}(k) \ge 2^k > s$, we have $x \notin A$, and $q_U(x) = (y_0)$ is disjoint from $R_{C_U}$.
- **Case 4 ($x = 1^k 0^s$ with $k \ge k_0$ and $s \ge 2^k$):** Let $F = F(k, s)$ and $m = \mathrm{code}(k, F)$. Observe first that
  $$x \in A \;\Longleftrightarrow\; s \ge \mathrm{BB}(k) \;\Longleftrightarrow\; \forall p \in H_{\le k},\; \mathrm{time}_{M_{\mathrm{univ}}}(p) \le s \;\Longleftrightarrow\; F \cap H = \emptyset \;\Longleftrightarrow\; m \notin W.$$
  - *Subcase 4a ($x \in A$):* Then $s \ge \mathrm{BB}(k) \ge T_U(k) \ge \mathrm{time}_{\mathcal{M}_U}(w)$, where the second inequality uses Step 2 ($k \ge k_0$). Therefore $\mathcal{M}_U(w)$ **halts within $s$ steps**, so $q_U(x) = Q_U(m)$. Since $x \in A$, we have $m \notin W$, and hence $Q_U(m) \cap R_{C_U} \neq \emptyset$ by Lemma 1.
  - *Subcase 4b ($x \notin A$):* Then $m \in W$. If $\mathcal{M}_U(w)$ does not halt within $s$ steps, then $q_U(x) = (y_0)$, which is disjoint from $R_{C_U}$. If $\mathcal{M}_U(w)$ halts within $s$ steps, then $q_U(x) = Q_U(m)$, which is disjoint from $R_{C_U}$ by Lemma 1 because $m \in W$.

In all cases, $x \in A \iff q_U(x) \cap R_{C_U} \neq \emptyset$. Hence $A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}$ for every additively optimal plain decompressor $U$. $\blacksquare$

---

## 5. Corollaries and Structural Remarks

1. **Consequences for stronger polynomial-time reductions to $R_{C_U}$.**
   Because $\le_{\mathrm{dtt}}^{\mathrm{P}}$ is a special case of monotone truth-table ($\le_{\mathrm{mtt}}^{\mathrm{P}}$), general truth-table ($\le_{\mathrm{tt}}^{\mathrm{P}}$), and Turing ($\mathrm{P}^{(\cdot)}$) reductions, our Turing-complete $\Pi_1^0$ language $A$ lies in
   $$\bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\} \;\subseteq\; \bigcap_U \{A : A \le_{\mathrm{mtt}}^{\mathrm{P}} R_{C_U}\} \;\subseteq\; \bigcap_U \{A : A \le_{\mathrm{tt}}^{\mathrm{P}} R_{C_U}\} \;\subseteq\; \bigcap_U \mathrm{P}^{R_{C_U}} \;\subseteq\; \bigcap_U \mathrm{NP}^{R_{C_U}}.$$
   Thus **none** of these intersections over all universal plain Turing machines $U$ is contained in $\mathrm{REC}$. This resolves the question noted in Milovanov (*arXiv:2605.16261*, May 2026, §1) asking whether $\bigcap_U \mathrm{P}^{R_{C_U}}$ contains any undecidable language, and establishes a fundamental dichotomy between plain complexity $C_U$ and prefix-free complexity $K_U$: for prefix-free complexity, Kummer's theorem fails by Muchnik–Positselsky (*TCS* 2002), Allender–Friedman–Gasarch (*I&C* 2013) bounded $\mathrm{REC} \cap \bigcap_U \mathrm{P}^{R_{K_U}} \subseteq \mathrm{EXPSPACE}$, and Cai–Downey–Epstein–Lempp–Miller (*LMCS* 2014) proved $\bigcap_U \{A : A \le_{\mathrm{tt}} R_{K_U}\} = \mathrm{REC}$ (so no undecidable language enters the prefix-free intersection, even under unbounded truth-table reductions). By contrast, in the plain-complexity setting, Kummer's theorem holds universally for every additively optimal $U$, and Busy-Beaver padding lifts it uniformly into polynomial-time disjunctive truth-table reductions.

2. **Compatibility with ABK Theorem 5 / Theorem 13 and Milovanov (2026).**
   - Theorem 5 of TR04-044 shows $\mathrm{REC} \cap \bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\} = \mathrm{P}$. Our counterexample $A$ does not contradict Theorem 5 because $A$ is undecidable. By transitivity of $\le_{\mathrm{dtt}}^{\mathrm{P}}$ together with Theorem 5, our Theorem 2 immediately implies that every decidable language $B$ with $B \le_{\mathrm{dtt}}^{\mathrm{P}} A$ already lies in $\mathrm{P}$. (Structurally, $A$ also lies in $\mathrm{P}/\log n$: since $k \mapsto k + \mathrm{BB}(k)$ is strictly increasing, on strings of length $n$ membership of $1^k 0^{n-k}$ in $A$ is equivalent to $k \le k^*(n)$ for a single threshold $k^*(n) < n$.)
   - Milovanov (*arXiv:2605.16261*, 2026) proves that there exists a universal plain decompressor $U$ with $H \notin \mathrm{P}^{R_{C_U}}$. Our result is completely consistent with this: although $H \le_T A$ in unbounded time (by searching up to $\mathrm{BB}(|p|)$), $H$ is not polynomial-time reducible to $A$.

3. **Tally variant.**
   The same proof yields an undecidable **tally** language $A_{\mathrm{tally}} \subseteq \{0\}^*$ in $\bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\}$, namely
   $$A_{\mathrm{tally}} := \big\{0^{2^k (2s + 1)} : k \ge 1,\; s \ge \mathrm{BB}(k)\big\}.$$
   Given $0^n$ with $n \ge 1$, the unique $k = v_2(n)$ and $s = (n / 2^k - 1)/2$ are computed in $O(n)$ time (multi-tape; $O(n^2)$ 1-tape), with $2^k \le n$ and $s < n$ automatically. Retaining the explicit $k \ge 1$ check, the hardcoded table for $1 \le k < k_0$, and Step 3's $s < 2^k \implies (y_0)$ guard ensures the exact equivalence $s \ge \mathrm{BB}(k) \iff F(k, s) \cap H = \emptyset$ (since $\mathrm{BB}(k) \ge 2^k$); running the same $s$-step clock on $M_{\mathrm{univ}}$ (over all $< 2n$ strings in $\{0,1\}^{\le k}$) and $\mathcal{M}_U$ gives an $O(n^2 \log n)$-time (multi-tape; $O(n^3)$ 1-tape) $\le_{\mathrm{dtt}}^{\mathrm{P}}$-reduction to $R_{C_U}$ for every additively optimal $U$.
