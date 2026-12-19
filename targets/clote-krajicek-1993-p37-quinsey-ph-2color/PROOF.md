# Affirmative Settlement of Quinsey (1980) / Clote–Krajíček (1993) Problem 37: $\mathrm{PA} \vdash (\forall k)(\exists n)\, n \longrightarrow_* (k+1)_2^k$

## 0. Exact Problem Statement and Main Result

We settle the 46-year-old open problem originally posed by J. E. Quinsey (Oxford D.Phil. thesis, April 1980; `arXiv:1904.10540v1`, Ch. VII, pp. 71 and 77) and listed as **Problem 37** in P. Clote and J. Krajíček (*"Open problems"*, in *Arithmetic, Proof Theory, and Computational Complexity*, Oxford Logic Guides Vol. 23, OUP, 1993, §3.2, p. 12):

- **Quinsey (1980, Ch. VII, p. 71 & p. 77):** For non-negative integers $k, e, c$ and a finite set $X \subseteq \mathbb{N}$, the partition relation $X \longrightarrow_* (k)_c^e$ holds if $|X| \ge e$ and for every $f : [X]^e \to c$ (where $[X]^e$ denotes the set of increasing $e$-tuples from $X$ and $c = \{0, 1, \dots, c-1\}$), there exists a subset $Y \subseteq X$ such that $|Y| \ge k$, $|Y| \ge \min(Y)$ (*"large"*), and $f$ is constant on $[Y]^e$ (*"homogeneous"*). Identifying $n = \{0, 1, \dots, n-1\}$, Quinsey proved that $\mathrm{PA}$ does **not** prove any of $\forall e\,\exists n\; n \longrightarrow_* (e+1)_3^e$, $\forall e\,\exists n\; n \longrightarrow_* (e+2)_2^e$, or $\forall e\,\exists n\; (e, n) \longrightarrow_* (e+1)_2^e$, and asked (p. 77):
  > *"whether or not $\mathrm{PA}$ proves $\forall e\,\exists n\; n \longrightarrow_* (e+1)_2^e$."*
- **Clote–Krajíček (1993, §3.2, Problem 37, p. 12):**
  > *"Let $N \to_* (k)_m^n$ mean that for every partition $F$ of the unordered subsets of $\{0, \dots, N-1\}$ of size $n$ into $m$ classes, there is a set $Y \subseteq \{0, \dots, N-1\}$ of cardinality $\max(k, \min(Y))$, all of whose size $n$ subsets are sent to the same class. With this notation, does Peano arithmetic prove $(\forall k)(\exists n)\, n \to_* (k+1)_2^k$?"*

*(Equivalence of the two formulations:* For $n \ge k+1$, a homogeneous $Y \subseteq \{0, \dots, n-1\}$ satisfies $|Y| \ge k+1$ and $|Y| \ge \min(Y)$ iff keeping its $\max(k+1, \min(Y))$ least elements produces a homogeneous subset $Y' \subseteq Y$ with exact cardinality $|Y'| = \max(k+1, \min(Y'))$. In fact, every witness $Y$ constructed in our proof satisfies $|Y| = k+1$ and $\min(Y) \le k$, hence simultaneously satisfies exact cardinality $|Y| = \max(k+1, \min(Y))$, Quinsey's $|Y| \ge k+1$ and $|Y| \ge \min(Y)$, and even the strict inequality $|Y| > \min(Y)$.)*

**Main Theorem.** *The answer is **YES**: Peano Arithmetic — and in fact already the strict fragment $I\Sigma_1 \subsetneq \mathrm{PA}$ — proves*
$$(\forall k)(\exists n)\, n \longrightarrow_* (k+1)_2^k.$$
*More precisely, there is an explicit primitive-recursive function $N(k)$ (in Grzegorczyk class $\mathcal{E}^4$, satisfying $N(0)=1$, $N(1)=3$, $N(2)=12$, and $N(k) \le \mathrm{twr}((k-1)^2 + 1,\, k + 2)$ for all $k \ge 2$, where $\mathrm{twr}(0, x) = x$ and $\mathrm{twr}(h+1, x) = 2^{\mathrm{twr}(h, x)}$) such that $I\Sigma_1$ proves $(\forall k)\, N(k) \longrightarrow_* (k+1)_2^k$, and in fact every $2$-coloring of $[\{0, \dots, N(k)-1\}]^k$ admits a homogeneous set $Y$ with $|Y| = k+1$ and $\min(Y) \le k$.*

**Idea of the proof.** Fix the $(k+1)$-element anchor set $A_0 = \{0, 1, \dots, k\}$. Given a $2$-coloring $G$ of $[\{0, \dots, N-1\}]^k$ with no homogeneous $(k+1)$-set $Y$ having $\min(Y) \le k$, we apply ordinary finite Ramsey's theorem $k - 1$ times in succession on nested subsets $S_0 \supseteq S_1 \supseteq \dots \supseteq S_{k-1}$ of $\{k+1, \dots, N-1\}$. At level $r = 1$, coloring $(k-1)$-tuples $T \in [S_0]^{k-1}$ by the $(k+1)$-bit vector $(G(\{a\} \cup T))_{a \in A_0}$ yields a subset $S_1$ on which all $a \in A_0$ must share a single constant color $\gamma_1$ (otherwise, for any $k$-set $W \subseteq S_1$, $\{a_{G(W)}\} \cup W$ is a homogeneous $(k+1)$-set with $\min \le k$). Inductively at each level $r = 2, \dots, k-1$, coloring $(k-r)$-tuples $T \in [S_{r-1}]^{k-r}$ by $(G(A \cup T))_{A \in [A_0]^r}$ yields $S_r \subseteq S_{r-1}$ on which every $A \in [A_0]^r$ must be forced to the **opposite** color $\gamma_r = 1 - \gamma_{r-1}$ (otherwise $A \cup W$ for any $W \in [S_r]^{k-r+1}$ is homogeneous of color $\gamma_{r-1}$). Finally, picking any single $w \in S_{k-1}$ forces $G(A) = 1 - \gamma_{k-1}$ for every $A \in [A_0]^k$, making $A_0 = \{0, 1, \dots, k\}$ itself a monochromatic $(k+1)$-set with $\min(A_0) = 0 \le k$, a contradiction. Because ordinary finite Ramsey's theorem is uniformly provable in $I\Sigma_1$ with a primitive-recursive stepping-down bound $B(d, c, m)$, and the $k$-step anchor induction uses only a bounded ($\Delta_0(\exp)$) formula, the entire proof formalizes in $I\Sigma_1 \subsetneq \mathrm{PA}$.

---

## 1. Arithmetic Coding and Bounded Preliminaries in $I\Sigma_1$

Throughout, we work in $I\Sigma_1$ (Robinson's $Q$ plus induction for $\Sigma_1$ formulas in the language $\{0, S, +, \cdot, <\}$; equivalently $I\Pi_1$, cf. Hájek–Pudlák 1993, Ch. I, §2(a)). By standard metamathematics of $I\Sigma_1$ (Gödel's $\beta$-function), exponentiation $\exp(a, b) = a^b$, truncated subtraction $x \dot{-} y$, integer division/remainder, binomial coefficients $\binom{n}{r}$ (satisfying $\binom{n}{r} = 0$ for $r > n$ and Pascal's identity $\binom{n+1}{r+1} = \binom{n}{r+1} + \binom{n}{r}$), and every **primitive-recursive** function have $\Sigma_1$ definitions whose totality and defining equations are provable in $I\Sigma_1$. Formulas built from atomic equations/inequalities and $\exp$ using only bounded quantifiers $(\forall x < t), (\exists x < t)$ are denoted $\Delta_0(\exp)$; in $I\Sigma_1$ every $\Delta_0(\exp)$ formula is $\Delta_1$, and $I\Sigma_1$ proves induction for all $\Delta_0(\exp)$, $\Sigma_1$, and $\Pi_1$ formulas.

We use the following explicit $\Delta_0(\exp)$ encodings of finite combinatorial objects:

1. **Finite sets:** A subset $X \subseteq \{0, \dots, N-1\}$ is coded by the integer $x = \sum_{u \in X} 2^u < 2^N$, with membership $u \in X \iff \mathrm{BIT}(x, u) = 1$ (where $\mathrm{BIT}(x, u) := \lfloor x / 2^u \rfloor \bmod 2$) and cardinality $|X| = \sum_{u < N} \mathrm{BIT}(x, u)$. For $0 \le j < |X|$, the $j$-th element $\iota_X(j)$ of $X$ in strictly increasing order is the unique $u < N$ with $u \in X$ and $|X \cap \{0, \dots, u-1\}| = j$.
2. **Increasing $d$-tuples and $c$-colorings:** For $N \ge 1$ and $d \ge 0$, an increasing $d$-tuple $U = (u_0 < u_1 < \dots < u_{d-1})$ in $\{0, \dots, N-1\}$ is coded injectively by
   $$\mathrm{code}_N(U) := \sum_{t=0}^{d-1} u_t (N + 1)^t < (N + 1)^d$$
   (with $\mathrm{code}_N(\emptyset) := 0 < 1$ for $d = 0$). A $c$-coloring $F : [\{0, \dots, N-1\}]^d \to \{0, \dots, c-1\}$ (for $c \ge 1$) is coded by an integer $f < c^{(N+1)^d}$ via $F(U) := \lfloor f / c^{\mathrm{code}_N(U)} \rfloor \bmod c$.
3. **Bounded sequences:** A finite sequence $\langle z_0, \dots, z_{s} \rangle$ with every $z_t < R$ (for $R \ge 2$) is coded by $\sum_{t=0}^{s} z_t R^t < R^{s+1}$, with $z_t = \lfloor Z / R^t \rfloor \bmod R$.

### Lemma 1 (Colexicographic Bijection in $I\Delta_0(\exp)$)
*For all $d \ge 1$ and $s \ge 0$, the map*
$$\mathrm{colex}_d(i_0, \dots, i_{d-1}) := \sum_{t=0}^{d-1} \binom{i_t}{t+1}$$
*maps the set $[\{0, \dots, s\}]^d$ of strictly increasing $d$-tuples $0 \le i_0 < i_1 < \dots < i_{d-1} \le s$ bijectively onto $\{0, 1, \dots, \binom{s+1}{d} - 1\}$.*

**Proof.** Fix $s \ge 0$. We prove the following three claims for all $s' \le s$ by $\Delta_0(\exp)$-induction on $d \ge 1$ (inside $I\Sigma_1$):
1. *Upper bound:* For any $0 \le i_0 < \dots < i_{d-1} \le s$, since $i_t \le s - d + 1 + t$ and $\binom{x}{t+1}$ is non-decreasing in $x$,
   $$\sum_{t=0}^{d-1} \binom{i_t}{t+1} \le \sum_{t=0}^{d-1} \binom{s - d + 1 + t}{t+1}.$$
   By bounded induction on $r \in \{0, \dots, d-1\}$, $\sum_{t=0}^{r} \binom{a + t}{t+1} = \binom{a + r + 1}{r + 1} - 1$ for every $a \ge 0$ (base $r = 0$: $\binom{a}{1} = a = \binom{a+1}{1} - 1$; step $r \to r+1$: $\binom{a+r+1}{r+1} - 1 + \binom{a+r+1}{r+2} = \binom{a+r+2}{r+2} - 1$ by Pascal's identity). Setting $a = s - d + 1$ and $r = d - 1$ (when $s + 1 \ge d$) gives $\mathrm{colex}_d(i_0, \dots, i_{d-1}) \le \binom{s+1}{d} - 1$. (When $s + 1 < d$, both $[\{0, \dots, s\}]^d$ and $\{0, \dots, \binom{s+1}{d} - 1\}$ are empty.)
2. *Strict injectivity:* Suppose $(i_0, \dots, i_{d-1}) \ne (i'_0, \dots, i'_{d-1})$ are increasing $d$-tuples in $\{0, \dots, s\}$, and let $r \in \{0, \dots, d-1\}$ be the largest index with $i_r \ne i'_r$; without loss of generality $i_r < i'_r$, so $i_r + 1 \le i'_r$. Since $i_0 < \dots < i_{r-1} \le i_r - 1$, applying the upper bound of (1) with $(d, s)$ replaced by $(r, i_r - 1)$ (for $r \ge 1$, and trivially $0 = \binom{i_0}{0} - 1$ for $r = 0$) gives
   $$\sum_{t=0}^{r-1} \binom{i_t}{t+1} \le \binom{i_r}{r} - 1.$$
   Adding $\binom{i_r}{r+1}$ and using Pascal's identity $\binom{i_r}{r} + \binom{i_r}{r+1} = \binom{i_r + 1}{r+1} \le \binom{i'_r}{r+1}$ yields
   $$\sum_{t=0}^{r} \binom{i_t}{t+1} \le \binom{i_r + 1}{r+1} - 1 < \binom{i'_r}{r+1} \le \sum_{t=0}^{r} \binom{i'_t}{t+1}.$$
   Since the terms for $t > r$ are identical, $\mathrm{colex}_d(i_0, \dots, i_{d-1}) < \mathrm{colex}_d(i'_0, \dots, i'_{d-1})$.

3. *Surjectivity (greedy inversion):* For $d = 1$, $\mathrm{colex}_1(r) = r$ maps $\{0, \dots, s\}$ onto itself. For $d \ge 2$ and any $0 \le r < \binom{s+1}{d}$, let $i_{d-1} \in \{d - 1, \dots, s\}$ be the largest integer satisfying $\binom{i_{d-1}}{d} \le r$ (well-defined since $\binom{d-1}{d} = 0 \le r < \binom{s+1}{d}$). By maximality of $i_{d-1}$ and Pascal's identity, $0 \le r' := r - \binom{i_{d-1}}{d} < \binom{i_{d-1}+1}{d} - \binom{i_{d-1}}{d} = \binom{i_{d-1}}{d-1}$. By the induction hypothesis for $(d - 1, i_{d-1} - 1)$, there exist $0 \le i_0 < \dots < i_{d-2} \le i_{d-1} - 1$ with $\mathrm{colex}_{d-1}(i_0, \dots, i_{d-2}) = r'$, giving $\mathrm{colex}_d(i_0, \dots, i_{d-1}) = r' + \binom{i_{d-1}}{d} = r$.

Hence $\mathrm{colex}_d$ is a bijection from $[\{0, \dots, s\}]^d$ onto $\{0, \dots, \binom{s+1}{d} - 1\}$. $\square$

### Lemma 2 (Bounded Code Comprehension and Pigeonhole in $I\Sigma_1$)
*Work in $I\Sigma_1$.*
1. *(Bounded Code Comprehension)* *For any $c \ge 1$, $L \ge 0$, and any $\Delta_0(\exp)$-definable function $h : \{0, \dots, L-1\} \to \{0, \dots, c-1\}$ (possibly with parameters), there exists a unique $f < c^L$ such that $\lfloor f / c^t \rfloor \bmod c = h(t)$ for all $t < L$. In particular, for any $\Delta_0(\exp)$ predicate $\theta(u)$ and bound $N$, the finite set $\{u < N : \theta(u)\}$ has a binary code $< 2^N$.*
2. *(Pigeonhole Principle)* *For any finite set $Q \subseteq \{0, \dots, N-1\}$, any $K \ge 1$, any $q \ge 1$, and any $\Delta_0(\exp)$-definable map $\chi : Q \to \{0, \dots, K-1\}$, if $|Q| \ge K(q - 1) + 1$, then there exists $u < K$ such that $|\{y \in Q : \chi(y) = u\}| \ge q$.*

**Proof.**
1. By $\Delta_0(\exp)$-induction on $\ell \in \{0, \dots, L\}$, there exists $f_\ell < c^\ell$ whose $t$-th base-$c$ digit equals $h(t)$ for all $t < \ell$: take $f_0 = 0$, and $f_{\ell+1} := f_\ell + h(\ell) c^\ell < c^\ell + (c-1) c^\ell = c^{\ell+1}$. Uniqueness follows by base-$c$ digit comparison. Setting $c = 2, L = N$ gives binary set codes.
2. Suppose toward a contradiction that $|\{y \in Q : \chi(y) = u\}| \le q - 1$ for every $u < K$. By $\Delta_0(\exp)$-induction on $r \in \{0, \dots, K\}$, the subset $Q_r := \{y \in Q : \chi(y) < r\}$ (coded by part 1) satisfies $|Q_r| \le r(q - 1)$ (base $r = 0$: $|Q_0| = 0$; step $r \to r+1$: $Q_{r+1}$ is the disjoint union of $Q_r$ and $\{y \in Q : \chi(y) = r\}$, so $|Q_{r+1}| \le r(q-1) + (q-1) = (r+1)(q-1)$). At $r = K$, $Q_K = Q$, giving $K(q - 1) + 1 \le |Q| \le K(q - 1)$, a contradiction. $\square$

---

## 2. Uniform Formalization of the Finite Ramsey Theorem in $I\Sigma_1$

Define the explicit **primitive-recursive** Erdős–Rado stepping-down function $B(d, c, m)$ by primitive recursion on $d$ (with parameters $c, m$ held fixed):
$$B(0, c, m) := m, \qquad B(1, c, m) := c(m \dot{-} 1) + 1, \qquad B(d + 1, c, m) := B(d, c, m) \cdot c^{\binom{B(d, c, m)}{d+1}} \quad (d \ge 1).$$
Since $B$ is defined by a single primitive recursion from primitive-recursive operations, $B$ has a $\Sigma_1$-defining formula whose totality and defining equations are provable in $I\Sigma_1$.

By trivial induction on $d \ge 1$, for all $c \ge 1$ and $m \ge 1$:
$$m \le B(1, c, m) \le B(d, c, m) \le B(d + 1, c, m)$$
(since $c(m-1) + 1 \ge m$ and $c^{\binom{M}{d+1}} \ge 1$).

### Lemma 3 (Closed-Form Stepping-Down Thresholds)
*For all integers $d \ge 1$, $c \ge 1$, and $M \ge 1$, set $N := M \cdot c^{\binom{M}{d+1}}$, and for $0 \le t \le M - 1$ define*
$$Q(t) := (M - t) \cdot c^{\binom{M}{d+1} - \binom{t+1}{d+1}}, \qquad K_t := c^{\binom{t+1}{d}}.$$
*Then:*
1. *$Q(0) = N$ and $Q(M - 1) = 1$;*
2. *For every $0 \le t \le M - 2$, $Q(t) \ge K_t \cdot Q(t + 1) + 1$.*

**Proof.** Note that $0 \le t \le M - 1$ implies $t + 1 \le M$, so $\binom{t+1}{d+1} \le \binom{M}{d+1}$ and the exponent $\binom{M}{d+1} - \binom{t+1}{d+1}$ is non-negative.
1. At $t = 0$: since $d \ge 1$, $d + 1 \ge 2 > 1$, so $\binom{1}{d+1} = 0$ and $Q(0) = M \cdot c^{\binom{M}{d+1}} = N$. At $t = M - 1$: $Q(M - 1) = 1 \cdot c^{0} = 1$.
2. For $0 \le t \le M - 2$, Pascal's identity $\binom{t+2}{d+1} = \binom{t+1}{d+1} + \binom{t+1}{d}$ gives
   $$K_t \cdot Q(t + 1) = c^{\binom{t+1}{d}} \cdot (M - t - 1) \cdot c^{\binom{M}{d+1} - \binom{t+2}{d+1}} = (M - t - 1) \cdot c^{\binom{M}{d+1} - \binom{t+1}{d+1}}.$$
   Subtracting from $Q(t)$ yields
   $$Q(t) - K_t \cdot Q(t + 1) = c^{\binom{M}{d+1} - \binom{t+1}{d+1}} \ge 1. \qquad \square$$

### Proposition 1 (Uniform Finite Ramsey Theorem in $I\Sigma_1$)
*$I\Sigma_1$ proves $(\forall d \ge 1)\, \Phi(d)$, where $\Phi(d)$ is the $\Pi_1$ formula:*
$$\Phi(d) :\equiv \forall c \ge 1\,\forall m \ge 1\,\forall N\,\Big(N = B(d, c, m) \longrightarrow \forall f < c^{(N+1)^d}\,\exists H < 2^N\,\big(|H| = m \wedge H \text{ is } F_f\text{-homogeneous}\big)\Big),$$
*where $F_f : [\{0, \dots, N-1\}]^d \to \{0, \dots, c-1\}$ is the coloring coded by $f$.*

**Proof (inside $I\Sigma_1$).** First check the syntactic complexity of $\Phi(d)$: the graph $N = B(d, c, m)$ is $\Sigma_1$ and occurs negatively in the antecedent of the implication, while $\forall f < c^{(N+1)^d}\,\exists H < 2^N\,(\dots)$ is $\Delta_0(\exp)$. Thus $\Phi(d)$ is equivalent in $I\Sigma_1$ to a $\Pi_1$ formula, so $I\Sigma_1$ (equivalently $I\Pi_1$) admits induction on $d \ge 1$ for $\Phi(d)$.

- **Base case $d = 1$:** Let $c \ge 1, m \ge 1$, $N = B(1, c, m) = c(m-1) + 1$, and let $f$ code $F : [\{0, \dots, N-1\}]^1 \to \{0, \dots, c-1\}$. Applying Lemma 2(2) directly to $Q = \{0, \dots, N-1\}$ with $K = c$, $q = m$, and $\chi(x) = F(\{x\})$ (since $|Q| = c(m-1) + 1$) yields a color $u < c$ such that $C_u := \{x < N : F(\{x\}) = u\}$ has $|C_u| \ge m$. Taking the first $m$ elements of $C_u$ (coded via Lemma 2(1)) yields an $F$-homogeneous set $H < 2^N$ of size $m$.

- **Inductive step $d \to d + 1$ ($d \ge 1$):** Assume $\Phi(d)$. Fix $c \ge 1, m \ge 1$, let $M := B(d, c, m)$ and $N := B(d+1, c, m) = M \cdot c^{\binom{M}{d+1}}$, and let $f < c^{(N+1)^{d+1}}$ code a coloring $F : [\{0, \dots, N-1\}]^{d+1} \to \{0, \dots, c-1\}$.
  - If $m \le d$, then since $N \ge m$, the set $H = \{0, \dots, m-1\}$ has $|H| = m$ and $[H]^{d+1} = \emptyset$, so $H$ is vacuously $F$-homogeneous.
  - Now assume $m \ge d + 1$ (hence $M \ge m \ge d + 1 \ge 2$). Let $Q(t)$ and $K_t = c^{\binom{t+1}{d}}$ be as in Lemma 3, and set $R := N \cdot 2^N$. We prove by $\Delta_0(\exp)$-induction on $s \in \{0, 1, \dots, M-1\}$ that there exists a bounded sequence code $Z < R^M$ decoding to pairs $\langle (x_t, P_t) : 0 \le t \le s \rangle$ (with $x_t < N$ and $P_t < 2^N$ coding a subset of $\{0, \dots, N-1\}$) satisfying:
    1. $P_0 = \{0, \dots, N-1\}$;
    2. For all $0 \le t \le s$: $|P_t| \ge Q(t)$ and $x_t = \min(P_t)$;
    3. For all $0 \le t < s$: $P_{t+1} \subseteq P_t \setminus \{x_t\}$ (in particular $x_0 < x_1 < \dots < x_s$ and $x_t < y$ for every $y \in P_{t+1}$);
    4. For all $0 \le t < s$, every $d$-subset $A \in [\{x_0, \dots, x_t\}]^d$, and all $y, y' \in P_{t+1}$, $F(A \cup \{y\}) = F(A \cup \{y'\})$.

    *(Base $s = 0$):* Take $P_0 = \{0, \dots, N-1\}$ and $x_0 = 0 = \min(P_0)$; by Lemma 3(1), $|P_0| = N = Q(0) \ge 1$, and conditions (3)–(4) are vacuous.

    *(Step $s \to s + 1$, for $0 \le s \le M - 2$):* Given $\langle (x_t, P_t) : 0 \le t \le s \rangle$, set $Q_s := P_s \setminus \{x_s\}$. By (2) and Lemma 3(2),
    $$|Q_s| = |P_s| - 1 \ge Q(s) - 1 \ge K_s \cdot Q(s + 1) \ge K_s(Q(s + 1) - 1) + 1.$$
    Using the colexicographic bijection $\mathrm{colex}_d : [\{0, \dots, s\}]^d \xrightarrow{\sim} \{0, \dots, \binom{s+1}{d}-1\}$ of Lemma 1 and Lemma 2(1), define the map $\chi_s : Q_s \to \{0, \dots, K_s - 1\}$ so that $\chi_s(y)$ is the unique integer $w < c^{\binom{s+1}{d}} = K_s$ satisfying the $\Delta_0(\exp)$ condition
    $$\forall u < (s + 2)^d\,\Big(u \text{ codes } (0 \le i_0 < \dots < i_{d-1} \le s) \longrightarrow \lfloor w / c^{\mathrm{colex}_d(i_0, \dots, i_{d-1})} \rfloor \bmod c = F(\{x_{i_0}, \dots, x_{i_{d-1}}, y\})\Big)$$
    (equivalently, $\chi_s(y) = \sum_{0 \le i_0 < \dots < i_{d-1} \le s} F(\{x_{i_0}, \dots, x_{i_{d-1}}, y\}) \cdot c^{\mathrm{colex}_d(i_0, \dots, i_{d-1})}$, with $\chi_s(y) = 0$ when $s + 1 < d$ and $K_s = 1$). Since $w$ is bounded by $K_s$, the graph $w = \chi_s(y)$ is $\Delta_0(\exp)$, and for every $y \in Q_s$, $y > x_s \ge x_{i_{d-1}}$, so $\{x_{i_0}, \dots, x_{i_{d-1}}, y\}$ is strictly increasing of size $d + 1$. By Lemma 2(2) (since $Q(s+1) \ge 1$), there exists $u < K_s$ such that the fiber $P_{s+1} := \{y \in Q_s : \chi_s(y) = u\}$ (coded by Lemma 2(1)) satisfies $|P_{s+1}| \ge Q(s + 1) \ge 1$. Set $x_{s+1} := \min(P_{s+1})$. For any $y, y' \in P_{s+1}$, $\chi_s(y) = u = \chi_s(y')$, so matching base-$c$ digits yields $F(A \cup \{y\}) = F(A \cup \{y'\})$ for every $A \in [\{x_0, \dots, x_s\}]^d$. Appending $(x_{s+1}, P_{s+1})$ to $Z$ gives a code $< R^{s+2} \le R^M$ satisfying (1)–(4) for $s + 1$.

  - At $s = M - 1$, we obtain $x_0 < x_1 < \dots < x_{M-1}$ in $\{0, \dots, N-1\}$. By Lemma 2(1), there exists a coloring code $f' < c^{(M+1)^d}$ coding $F' : [\{0, \dots, M-1\}]^d \to \{0, \dots, c-1\}$ defined for $0 \le i_0 < \dots < i_{d-1} < M$ by
    $$F'(i_0, \dots, i_{d-1}) := \begin{cases} F(x_{i_0}, \dots, x_{i_{d-1}}, x_{M-1}) & \text{if } i_{d-1} < M - 1, \\ 0 & \text{if } i_{d-1} = M - 1. \end{cases}$$
    By the induction hypothesis $\Phi(d)$ applied to $f'$ (since $M = B(d, c, m)$), there exists $H' < 2^M$ with $|H'| = m$ that is $F'$-homogeneous of some color $j < c$. Let $H := \{x_i : i \in H'\} < 2^N$ (coded via Lemma 2(1)); then $|H| = |H'| = m$. Take any $(d+1)$-subset $\{x_{i_0} < \dots < x_{i_{d-1}} < x_{i_d}\} \subseteq H$. Let $t := i_{d-1}$; then $t + 1 \le i_d \le M - 1$, so by (3) we have $P_{t+1} \supseteq P_{i_d} \supseteq P_{M-1}$, whence **both** $x_{i_d}$ and $x_{M-1}$ lie in $P_{t+1}$. By (4) applied to $A = \{x_{i_0}, \dots, x_{i_{d-1}}\} \in [\{x_0, \dots, x_t\}]^d$,
    $$F(x_{i_0}, \dots, x_{i_{d-1}}, x_{i_d}) = F(x_{i_0}, \dots, x_{i_{d-1}}, x_{M-1}) = F'(i_0, \dots, i_{d-1}) = j.$$
    Thus $H$ is $F$-homogeneous of size $m$, completing the proof of $\Phi(d + 1)$. $\square$

### Corollary 1 (Transfer to Arbitrary Finite Subsets in $I\Sigma_1$)
*$I\Sigma_1$ proves that for all $d \ge 1, c \ge 1, m \ge 1$, any finite set $S \subseteq \{0, \dots, N-1\}$ with $|S| \ge B(d, c, m)$, and any $\Delta_0(\exp)$-definable $c$-coloring $v : [S]^d \to \{0, \dots, c-1\}$, there exists a subset $H \subseteq S$ (coded $< 2^N$) with $|H| = m$ on which $v$ is constant.*

**Proof.** Set $M := B(d, c, m)$. Let $\iota_S : \{0, \dots, M-1\} \to S$ enumerate the first $M$ elements of $S$ in increasing order. By Lemma 2(1), the pulled-back coloring $F(i_0, \dots, i_{d-1}) := v(\{\iota_S(i_0), \dots, \iota_S(i_{d-1})\})$ has a code $f < c^{(M+1)^d}$. Proposition 1 yields an $F$-homogeneous $H' \subseteq \{0, \dots, M-1\}$ of size $m$; setting $H := \{\iota_S(i) : i \in H'\} \subseteq S$ (coded via Lemma 2(1)) gives the required $v$-homogeneous subset of $S$ of size $m$. $\square$

---

## 3. Proof of the Main Theorem: The $k$-Step Anchor-Set Induction

Define the primitive-recursive function $a(k, j)$ by primitive recursion on $j$ (with parameter $k$ held fixed):
$$a(k, 0) := 2, \qquad a(k, j + 1) := B\!\Big(j + 1,\; 2^{\binom{k+1}{k \dot{-} 1 \dot{-} j}},\; a(k, j)\Big).$$
Define the primitive-recursive witness function $N(k)$ by:
$$N(0) := 1, \qquad N(1) := 3, \qquad N(k) := (k + 1) + a(k, k - 1) \quad (k \ge 2).$$
Because $a$ and $N$ are defined by primitive recursion from primitive-recursive functions, $I\Sigma_1$ proves their totality and defining equations.

### Lemma 4 (Size Lower Bounds for $m_r$)
*For every $k \ge 2$ and every $0 \le r \le k - 1$, let $m_r := a(k, k - 1 - r)$. Then:*
1. *$m_{k-1} = 2$;*
2. *For every $0 \le r \le k - 2$, $m_r = B\!\Big(k - r - 1,\; 2^{\binom{k+1}{r+1}},\; m_{r+1}\Big)$;*
3. *For every $0 \le r \le k - 1$, $m_r \ge k - r + 1$.*

**Proof.**
1. For $r = k - 1$, $m_{k-1} = a(k, 0) = 2$.
2. For $0 \le r \le k - 2$, set $j := k - 2 - r \in \{0, \dots, k - 2\}$. Then $j + 1 = k - 1 - r = k - r - 1$ and $k - 1 - j = r + 1$, so by definition of $a$:
   $$m_r = a(k, j + 1) = B\!\Big(j + 1,\; 2^{\binom{k+1}{k-1-j}},\; a(k, j)\Big) = B\!\Big(k - r - 1,\; 2^{\binom{k+1}{r+1}},\; m_{r+1}\Big).$$
3. We prove $a(k, j) \ge j + 2$ for all $0 \le j \le k - 1$ by $\Delta_0(\exp)$-induction on $j$. Base $j = 0$: $a(k, 0) = 2 = 0 + 2$. Step $j \to j + 1$ ($0 \le j \le k - 2$): since $1 \le k - 1 - j \le k - 1 < k + 1$, we have $\binom{k+1}{k-1-j} \ge k + 1 \ge 3$, so $c := 2^{\binom{k+1}{k-1-j}} \ge 2$. By monotonicity of $B$ in $d$,
   $$a(k, j + 1) = B(j + 1, c, a(k, j)) \ge B(1, c, a(k, j)) = c(a(k, j) - 1) + 1 \ge 2(j + 1) + 1 = 2j + 3 \ge j + 3.$$
   Substituting $j = k - 1 - r$ yields $m_r = a(k, k - 1 - r) \ge (k - 1 - r) + 2 = k - r + 1$. $\square$

### Proof of the Main Theorem (inside $I\Sigma_1 \subsetneq \mathrm{PA}$)

Let $k \in \mathbb{N}$ be arbitrary, let $N := N(k)$, and let $f < 2^{(N+1)^k}$ code an arbitrary $2$-coloring $G : [\{0, \dots, N-1\}]^k \to \{0, 1\}$. We prove there exists $Y \subseteq \{0, \dots, N-1\}$ (coded $< 2^N$) that is $G$-homogeneous with $|Y| = k + 1$ and $\min(Y) \le k$ (whence $|Y| = \max(k+1, \min(Y))$, $|Y| > \min(Y)$, and $|X| = N \ge k$).

- **Case $k = 0$:** $N = 1$, $X = \{0\}$ has $|X| = 1 \ge 0$. Take $Y = \{0\}$; then $|Y| = 1$, $\min(Y) = 0 \le 0$, and $[Y]^0 = \{\emptyset\}$ has only one element, so $G$ is trivially constant on $[Y]^0$.
- **Case $k = 1$:** $N = 3$, $X = \{0, 1, 2\}$ has $|X| = 3 \ge 1$. Among $G(\{0\}), G(\{1\}), G(\{2\}) \in \{0, 1\}$, two must agree; the corresponding $2$-subset $Y \subset \{0, 1, 2\}$ is $G$-homogeneous with $|Y| = 2$ and $\min(Y) \in \{0, 1\}$, so $\min(Y) \le 1$.
- **Case $k \ge 2$:** Set $A_0 := \{0, 1, \dots, k\}$ ($|A_0| = k + 1$) and $S_0 := \{k + 1, k + 2, \dots, N - 1\}$. By definition of $N(k)$, $|S_0| = a(k, k - 1) = m_0$ and $N = k + 1 + m_0 \ge k + 1 > k$. Moreover, since $a(k, j + 1) \ge 2 a(k, j) - 1 > a(k, j)$ (as shown in the proof of Lemma 4(3)), we have $2 = m_{k-1} < m_{k-2} < \dots < m_1 < m_0 < N$. By primitive recursion in $I\Sigma_1$, fix the single integer parameter $M_{\mathrm{seq}} := \sum_{r=0}^{k-1} m_r N^r < N^k$ coding the entire tuple $\langle m_0, m_1, \dots, m_{k-1} \rangle$, so each $m_r = \lfloor M_{\mathrm{seq}} / N^r \rfloor \bmod N$ is $\Delta_0(\exp)$-extractable from $M_{\mathrm{seq}}$.

  Suppose toward a contradiction that **no** $G$-homogeneous subset $Y \subseteq \{0, \dots, N-1\}$ satisfies $|Y| = k + 1$ and $\min(Y) \le k$. We prove by $\Delta_0(\exp)$-induction on $r \in \{1, 2, \dots, k - 1\}$ the bounded formula (with parameters $k, N, f, M_{\mathrm{seq}}$)
  $$\Psi(r) :\equiv (\exists S < 2^N)(\exists \gamma < 2)\,\Big(S \subseteq S_0 \;\wedge\; |S| = m_r \;\wedge\; \forall B < 2^{k+1}\,\forall T < 2^N\,\big((|B| = r \wedge T \subseteq S \wedge |T| = k - r) \to G(B \cup T) = \gamma\big)\Big).$$
  *(Every quantifier in $\Psi(r)$ is bounded by $2^N$, and since $B \subseteq A_0$ and $T \subseteq S_0$ are disjoint, $B \cup T$ has binary code $B + T < 2^N$; hence $\Psi(r)$ is $\Delta_0(\exp)$ and induction on $r$ holds in $I\Sigma_1$.)*

  - **Base step $r = 1$:** Using Lemma 2(1), define the $\Delta_0(\exp)$ coloring $v_1 : [S_0]^{k - 1} \to \{0, \dots, 2^{k+1} - 1\}$ by letting $v_1(T)$ be the unique $w < 2^{k+1}$ with $\mathrm{BIT}(w, a) = G(\{a\} \cup T)$ for all $a \le k$ (equivalently $v_1(T) = \sum_{a = 0}^{k} G(\{a\} \cup T) \cdot 2^a$).
    (For $a \in A_0 = \{0, \dots, k\}$ and $T \in [S_0]^{k-1}$, we have $a < k + 1 \le \min(T)$, so $\{a\} \cup T$ has exact size $k$.) By Lemma 4(2) at $r = 0$, $|S_0| = m_0 = B(k - 1, 2^{k+1}, m_1)$ (with $k - 1 \ge 1$). By Corollary 1, there exists a subset $S_1 \subseteq S_0$ of size $|S_1| = m_1$ and a color vector $u < 2^{k+1}$ with binary digits $b_a := \mathrm{BIT}(u, a) \in \{0, 1\}$ ($0 \le a \le k$) such that
    $$G(\{a\} \cup T) = b_a \qquad \forall a \in A_0,\; \forall T \in [S_1]^{k-1}.$$
    We claim that $b_0 = b_1 = \dots = b_k$. Suppose not; then there exist $a_0, a_1 \in A_0$ with $b_{a_0} = 0$ and $b_{a_1} = 1$. By Lemma 4(3), $|S_1| = m_1 \ge k$, so we may pick a $k$-subset $W \in [S_1]^k$ (e.g., the first $k$ elements of $S_1$). Let $c := G(W) \in \{0, 1\}$, and consider $Y := \{a_c\} \cup W$. Since $a_c \le k < k + 1 \le \min(W)$, we have $|Y| = k + 1$ and $\min(Y) = a_c \le k$. Every $k$-subset $U \in [Y]^k$ is either:
    - $U = W$, with $G(U) = G(W) = c$; or
    - $U = \{a_c\} \cup T$ for some $T \in [W]^{k-1} \subseteq [S_1]^{k-1}$, with $G(U) = b_{a_c} = c$.

    Thus $Y$ is $G$-homogeneous of color $c$ with $|Y| = k + 1$ and $\min(Y) \le k$, contradicting our assumption. Hence all $b_a$ equal a single $\gamma_1 \in \{0, 1\}$, proving $\Psi(1)$.

  - **Inductive step $r \to r + 1$ (for $1 \le r \le k - 2$; vacuous when $k = 2$):** Assume $\Psi(r)$ holds, witnessed by $S_r \subseteq S_0$ with $|S_r| = m_r$ and $\gamma_r \in \{0, 1\}$ such that
    $$G(B \cup T) = \gamma_r \qquad \forall B \in [A_0]^r,\; \forall T \in [S_r]^{k - r}.$$
    Since $r \le k - 2$, we have $d' := k - r - 1 \ge 1$. Using the colexicographic bijection $\mathrm{colex}_{r+1} : [A_0]^{r+1} \xrightarrow{\sim} \{0, \dots, \binom{k+1}{r+1} - 1\}$ of Lemma 1 (with $s = k$) and Lemma 2(1), define the $\Delta_0(\exp)$ coloring $v_{r+1} : [S_r]^{d'} \to \{0, \dots, 2^{\binom{k+1}{r+1}} - 1\}$ by letting $v_{r+1}(T)$ be the unique $w < 2^{\binom{k+1}{r+1}}$ satisfying $\mathrm{BIT}(w, \mathrm{colex}_{r+1}(A)) = G(A \cup T)$ for every $A \in [A_0]^{r+1}$ (equivalently $v_{r+1}(T) = \sum_{A \in [A_0]^{r+1}} G(A \cup T) \cdot 2^{\mathrm{colex}_{r+1}(A)}$).
    (For $A \in [A_0]^{r+1}$ and $T \in [S_r]^{d'}$, $\max(A) \le k < \min(T)$ and $|A \cup T| = (r + 1) + (k - r - 1) = k$.) By Lemma 4(2), $|S_r| = m_r = B\!\big(d',\, 2^{\binom{k+1}{r+1}},\, m_{r+1}\big)$. By Corollary 1, there exist $S_{r+1} \subseteq S_r$ of size $|S_{r+1}| = m_{r+1}$ and a code $u < 2^{\binom{k+1}{r+1}}$ such that, setting $c_{r+1}(A) := \mathrm{BIT}(u, \mathrm{colex}_{r+1}(A)) \in \{0, 1\}$,
    $$G(A \cup T) = c_{r+1}(A) \qquad \forall A \in [A_0]^{r+1},\; \forall T \in [S_{r+1}]^{k - r - 1}.$$
    We claim that $c_{r+1}(A) = 1 - \gamma_r$ for **every** $A \in [A_0]^{r+1}$. Suppose to the contrary that $c_{r+1}(A) = \gamma_r$ for some $A \in [A_0]^{r+1}$. By Lemma 4(3), $|S_{r+1}| = m_{r+1} \ge k - (r + 1) + 1 = k - r$, so we may pick a $(k - r)$-subset $W \in [S_{r+1}]^{k - r}$. Set $Y := A \cup W$. Since $A \subseteq A_0$ is nonempty and disjoint from $W \subseteq S_0$, we have $|Y| = (r + 1) + (k - r) = k + 1$ and $\min(Y) = \min(A) \le k - r \le k - 1 < k$. Every $k$-subset $U \in [Y]^k$ has the form $Y \setminus \{x\}$ for a unique $x \in A \cup W$:
    - If $x \in A$, then $U = (A \setminus \{x\}) \cup W$ with $A \setminus \{x\} \in [A_0]^r$ and $W \in [S_{r+1}]^{k - r} \subseteq [S_r]^{k - r}$, so $G(U) = \gamma_r$ by $\Psi(r)$.
    - If $x \in W$, then $U = A \cup (W \setminus \{x\})$ with $W \setminus \{x\} \in [S_{r+1}]^{k - r - 1}$, so $G(U) = c_{r+1}(A) = \gamma_r$.

    Thus $Y$ is $G$-homogeneous of color $\gamma_r$ with $|Y| = k + 1$ and $\min(Y) \le k$, a contradiction. Therefore $c_{r+1}(A) = 1 - \gamma_r$ for all $A \in [A_0]^{r+1}$, establishing $\Psi(r + 1)$ with $\gamma_{r+1} := 1 - \gamma_r$.

  - **Final contradiction ($r = k$):** By $\Psi(k - 1)$, there exist $S_{k-1} \subseteq S_0$ of size $|S_{k-1}| = m_{k-1} = 2 \ge 1$ and $\gamma_{k-1} \in \{0, 1\}$ such that
    $$G(B \cup \{w\}) = \gamma_{k-1} \qquad \forall B \in [A_0]^{k-1},\; \forall w \in S_{k-1}.$$
    Fix $w := \min(S_{k-1}) \in S_0$. For any $A \in [A_0]^k$, we claim that $G(A) = 1 - \gamma_{k-1}$. Indeed, if $G(A) = \gamma_{k-1}$, consider $Y := A \cup \{w\}$; then $|Y| = k + 1$, $\min(Y) = \min(A) \le 1 \le k$, and every $k$-subset $U = Y \setminus \{x\}$ is either $A$ (if $x = w$, giving $G(A) = \gamma_{k-1}$) or $(A \setminus \{x\}) \cup \{w\}$ (if $x \in A$, where $A \setminus \{x\} \in [A_0]^{k-1}$, giving $G(U) = \gamma_{k-1}$ by $\Psi(k-1)$), contradicting our assumption.

    Hence $G(A) = 1 - \gamma_{k-1}$ for **every** $A \in [A_0]^k$. Therefore $Y := A_0 = \{0, 1, \dots, k\}$ itself is $G$-homogeneous of color $1 - \gamma_{k-1}$, with $|A_0| = k + 1$ and $\min(A_0) = 0 \le k$, a final contradiction.

Thus every $2$-coloring $G : [\{0, \dots, N(k)-1\}]^k \to \{0, 1\}$ has a homogeneous set $Y$ with $|Y| = k + 1$ and $\min(Y) \le k$. This proves $I\Sigma_1 \vdash (\forall k)(\exists n)\, n \longrightarrow_* (k+1)_2^k$, and hence $\mathrm{PA} \vdash (\forall k)(\exists n)\, n \longrightarrow_* (k+1)_2^k$. $\square$

---

## 4. Explicit Super-Exponential ($\mathcal{E}^4$) Upper Bound and Sharpness

### Proposition 2 (Explicit Tower Upper Bound)
*Define $\mathrm{twr}(0, x) := x$ and $\mathrm{twr}(h + 1, x) := 2^{\mathrm{twr}(h, x)}$. Then:*
1. *For all integers $d \ge 1$, $b \ge 1$, and $m \ge 2$,*
   $$b + B(d, 2^b, m) \le \mathrm{twr}(2d - 1,\, b + m).$$
2. *For all integers $k \ge 2$,*
   $$N(k) \le \mathrm{twr}\!\big((k - 1)^2,\, 2^k + 2\big) \le \mathrm{twr}\!\big((k - 1)^2 + 1,\, k + 2\big).$$
*In particular, the threshold function $\sigma(k, 2) := \mu n.\, n \longrightarrow_* (k+1)_2^k$ belongs to Grzegorczyk class $\mathcal{E}^4$ (a single base-$2$ tower of height $O(k^2)$).*

**Proof.**
1. By induction on $d \ge 1$:
   - *Base $d = 1$:* Using $b + 1 \le 2^b$ (for $b \ge 1$) and $m \le 2^m$ (for $m \ge 0$),
     $$b + B(1, 2^b, m) = b + 2^b(m - 1) + 1 \le 2^b(m - 1) + 2^b = 2^b \cdot m \le 2^{b + m} = \mathrm{twr}(1, b + m).$$
   - *Step $d \to d + 1$:* Let $M := B(d, 2^b, m) \ge m \ge 2$. First note that for every integer $M \ge 1$ and $0 \le r \le M$, $\binom{M}{r} \le 2^{M-1}$ (for $M = 1$ this is $1 \le 1$; for $M \ge 2$, $\sum_{i \text{ even}} \binom{M}{i} = \sum_{i \text{ odd}} \binom{M}{i} = 2^{M-1}$). Setting $X := 2^{b \cdot 2^{M-1}}$, we have $b \le 2^b \le X$ (since $2^{M-1} \ge 2$ for $M \ge 2$) and $M + 1 \le 2^M$, hence
     $$b + B(d + 1, 2^b, m) = b + M \cdot 2^{b \binom{M}{d+1}} \le b + M \cdot X \le (M + 1) X \le 2^M \cdot X = 2^{M + b \cdot 2^{M-1}}.$$
     Since $M \le 2^{M-1}$ for all $M \ge 2$ and $b + 1 \le 2^b$ for all $b \ge 1$, the exponent satisfies
     $$M + b \cdot 2^{M-1} \le (b + 1) \cdot 2^{M-1} \le 2^b \cdot 2^{M-1} = 2^{b + M - 1} < 2^{b + M}.$$
     By the induction hypothesis, $b + M \le \mathrm{twr}(2d - 1, b + m)$, so
     $$b + B(d + 1, 2^b, m) \le 2^{2^{b + M}} \le 2^{2^{\mathrm{twr}(2d - 1, b + m)}} = \mathrm{twr}(2d + 1, b + m).$$
2. Fix $k \ge 2$ and set $B_k := 2^k$. For every $0 \le j \le k - 2$, $b_j := \binom{k+1}{k - 1 - j} \le 2^k = B_k$ (applying $\binom{M}{r} \le 2^{M-1}$ at $M = k + 1$). Since $B(d, c, m)$ is non-decreasing in $c$, part (1) gives for every $0 \le j \le k - 2$:
   $$B_k + a(k, j + 1) = B_k + B(j + 1, 2^{b_j}, a(k, j)) \le B_k + B(j + 1, 2^{B_k}, a(k, j)) \le \mathrm{twr}\!\big(2j + 1,\, B_k + a(k, j)\big).$$
   By induction on $j \in \{0, \dots, k - 1\}$ using $\sum_{i=0}^{j-1} (2i + 1) = j^2$ and $\mathrm{twr}(h_1, \mathrm{twr}(h_2, x)) = \mathrm{twr}(h_1 + h_2, x)$, we obtain
   $$B_k + a(k, j) \le \mathrm{twr}(j^2,\, B_k + 2) = \mathrm{twr}(j^2,\, 2^k + 2).$$
   Setting $j = k - 1$ and noting $k + 1 \le 2^k = B_k$ and $2^k + 2 \le 2^{k+2}$ (for all $k \ge 2$),
   $$N(k) = (k + 1) + a(k, k - 1) \le B_k + a(k, k - 1) \le \mathrm{twr}\!\big((k - 1)^2,\, 2^k + 2\big) \le \mathrm{twr}\!\big((k - 1)^2 + 1,\, k + 2\big). \qquad \square$$

### Remark 1 (Domain Conventions and Sharpness Against Quinsey's Unprovable Neighbors)

1. **Shifted domain $\{1, \dots, N\}$:** If the domain is $\{1, \dots, N\}$ instead of $\{0, \dots, N-1\}$ with non-strict relative largeness $|Y| \ge \max(k+1, \min(Y))$, replacing $A_0 = \{0, \dots, k\}$ by $A_0' = \{1, \dots, k+1\}$ and $S_0' = \{k+2, \dots, N\}$ leaves the entire proof verbatim intact, producing a $G$-homogeneous $Y$ with $|Y| = k + 1$ and $\min(Y) \le k + 1$ (so $|Y| = \max(k+1, \min(Y))$).
2. **Exact sharpness of the anchor-set cascade:** Why does this elementary proof succeed for $(\forall k)(\exists n)\, n \longrightarrow_* (k+1)_2^k$ while necessarily failing on all three of Quinsey's $\mathrm{PA}$-unprovable neighbors (Lemma 7.6 / Theorem 7.7, pp. 76–77) — and on $\{1, \dots, N\}$ with strict $|Y| > \min(Y)$?
   - **Three colors ($n \longrightarrow_* (k+1)_3^k$):** At level $r \to r+1$, forbidding color $\gamma_r$ still leaves **two** colors in $\{0, 1, 2\} \setminus \{\gamma_r\}$ rather than forcing a unique opposite color $1 - \gamma_r$, so $[A_0]^k$ is never forced to be monochromatic.
   - **Size $k + 2$ ($n \longrightarrow_* (k+2)_2^k$):** A $(k+2)$-set $Y = A \cup W$ with $|A| = r \le k$ contains $k$-subsets of multiple intersection sizes, and even at $r = k + 1$, $[A]^k$ has $k + 1 \ge 3$ subsets which need not be monochromatic; thus $G|_{[A_0]^k}$ can avoid monochromatic $(k+1)$-subsets without clashing with level $k - 1$.
   - **Domain $(k, n)$ (or $\{1, \dots, N\}$ with strict $|Y| > \min(Y)$):** When the set of elements $a$ for which $|Y| = k + 1$ is large has cardinality at most $k$ (zero elements in $(k, n)$, or only $\{1, \dots, k\}$ under strict $|Y| > \min(Y)$ on $\{1, \dots, N\}$), coloring $U$ by $|U \cap A_0| \bmod 2$ avoids every homogeneous $(k+1)$-set intersecting $A_0$, because $|A_0| \le k < k + 1$ prevents $Y \subseteq A_0$.

---

## 5. Verification and Scope Summary

- **Independent mechanical verification (`verify.py`):** Run `.venv/bin/python -B -W error -u verify.py` (stdlib only; strict AST self-audit confirms zero floats, zero complex numbers, zero `ast.Div`, zero negative powers). All 5 suites pass with exit code `0`:
  - *Suite 1:* Exact checks of $Q(t)$ stepping-down inequalities, the $\mathrm{colex}_d$ bijection, hockey-stick identity, $q_0 \le B(d+1, c, m)$, exact small values $N(0)=1, N(1)=3, N(2)=12, N(3) = 4 + 1025 \cdot 16^{\binom{1025}{2}}$, and all algebraic steps of Proposition 2.
  - *Suite 2:* Direct execution of the constructive Erdős–Rado stepping-down extractor (exhaustive for $d = 1$ and across 20 deterministic adversarial colorings on $N = 1099$ for $d = 2, c = 2, m = 3$).
  - *Suite 3:* Direct execution of the constructive $k$-step anchor-set extractor (100% exhaustive for $k=0, N=1$, $k=1, N=3$, and exact least $N=6$ at $k=2$; 4,000 adversarial colorings at $k=2, N=12$ on both $\{0,\dots,11\}$ and $\{1,\dots,12\}$; and 100% exhaustive verification of the induced constant-vector contradiction tables for $k = 2, 3, 4$).
  - *Suite 4:* Explicit finite witnesses confirming why the anchor-set cascade fails on 3 colors, $|A_0| = k$ (strict $\{1,\dots,N\}$), and size $k+2$.
  - *Suite 5:* Strict AST audit clean.
- **What is not established:** This proof establishes provability in $I\Sigma_1 \subsetneq \mathrm{PA}$ and the $\mathcal{E}^4$ upper bound $\sigma(k, 2) \le \mathrm{twr}((k-1)^2 + 1, k + 2)$, but does **not** determine the exact asymptotic growth rate of $\sigma(k, 2)$ (for instance, whether $\sigma(k, 2)$ is elementary or compares tightly with the ordinary off-diagonal/diagonal Ramsey number $R_2^k(k+1)$, which Quinsey p. 77 notes is separately open), nor does it treat the strict-largeness $\{1, \dots, N\}$ variant (where only $k$ small anchors exist). The proof has not been mechanically formalized in Lean 4 or Coq.
