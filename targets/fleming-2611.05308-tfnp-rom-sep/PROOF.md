# Resolution of Private-Coin and $\mathsf{PPA}_q$-vs-$\mathsf{PLS}$ Questions for $\mathsf{TFNP}$ in the Random Oracle Model

**Target:** `targets/fleming-2611.05308-tfnp-rom-sep/`
**Source:** Noah Fleming, Mika Göös, Ziyi Guan, Oliver Korten, Daniel Mitropolsky, Toniann Pitassi, Artur Riazanov, Dmitry Sokolov, Tianqi Yang, and Weiqiang Yuan, *"TFNP in the Random Oracle Model"*, `arXiv:2611.05308v1` / IACR ePrint `2026/2748` (`cs.CC`, 3 Nov 2026), §1 (Introduction, `main.tex` L156):
> *"The oracle is visible to the solver of the target problem, so a public reduction hides nothing from the solver, who may choose which solution to return with full knowledge of the reduction. A private-coin reduction may in addition toss coins hidden from the solver, which may help the reduction. Separating $\mathsf{TFNP}$ subclasses in Romantica under private-coin reductions remains open, as do separations between other pairs of subclasses."*

---

## Executive Summary & Exact Scope

We establish three unconditional theorems addressing both halves of the open question in `arXiv:2611.05308v1` §1 (and simultaneously answering the black-box private-coin question raised in Kiselev, `arXiv:2606.04697v1` §2):

1. **Theorem 1 (Unconditional Black-Box Private-Coin Collapse: $\mathsf{TFNP}^{\mathrm{dt}} \subseteq_{\mathrm{priv}} \mathsf{UEoPL}^{\mathrm{dt}}$).**
   In the black-box decision-tree model of `2611.05308v1` §5—where a private-coin reduction is an arbitrary probability distribution over complexity-$\mathrm{polylog}(N)$ decision-tree pairs $(f_{\mathbf{r}}, g_{\mathbf{r}})$ and the solver $A(u, I) \in \mathrm{Sol}(I)$ is computationally unbounded and sees both the full oracle $u$ and the full target instance $I = f_{\mathbf{r}}(u)$ (but not $\mathbf{r}$)—**every** total search problem $F \in \mathsf{TFNP}^{\mathrm{dt}}$ (with verifier depth $v = \mathrm{polylog}(N)$ and $|\mathcal{O}| = M \le 2^{\mathrm{polylog}(N)}$) admits, for every $K = 2^{\mathrm{polylog}(N)}$, a private-coin reduction to $\mathsf{UEoPL}_T$ (grid parameter $T = 1 + \max\{KM + 1,\; M^2 \lceil \log_2(K^2 M)\rceil\}$) of pointer query depth at most $2v$, decoder query depth $0$, complexity $O(v + \log M + \log K) = \mathrm{polylog}(N)$, and **worst-case** private-coin error strictly less than $2/K$ (in particular $2^{-\mathrm{polylog}(N)}$).
   By right-composition with zero-error deterministic reductions (Lemma 1.2), **no separation between any $\mathsf{TFNP}^{\mathrm{dt}}$ problem and any class containing $\mathsf{UEoPL}^{\mathrm{dt}}$—including $\mathsf{UEoPL}^{\mathrm{dt}}$, $\mathsf{EoPL}^{\mathrm{dt}} = \mathsf{CLS}^{\mathrm{dt}}$, $\mathsf{PPAD}^{\mathrm{dt}}$, $\mathsf{PPADS}^{\mathrm{dt}}$, $\mathsf{PPA}_q^{\mathrm{dt}}$ ($\forall q \ge 2$), $\mathsf{PPP}^{\mathrm{dt}}$, and $\mathsf{PLS}^{\mathrm{dt}}$—holds under unrestricted black-box private-coin reductions**, neither in the worst case nor in Romantica. We also give a direct $5$-line depth-$v$ private-coin reduction to $\mathsf{PPP}$ achieving the exact Bayes-optimal error $\frac{M - C}{M(KC + 1)} < \frac{1}{K+1}$ (Proposition 1.4).
   In particular, any private-coin separation in Romantica targeting $\mathsf{PLS}$ or any class containing $\mathsf{UEoPL}$ *must* restrict the number of private random bits (or expose the white-box circuit description of $f_{\mathbf{r}}$).

2. **Theorem 2 (Private-to-Public Compiler & Sharp Private-Coin Randomness Lower Bounds Against $\mathsf{PLS}$).**
   When the private-coin reduction is restricted to $|\mathrm{supp}(\mathbf{r})| \le 2^s$ private coin strings, a general Private-to-Public Compiler (Lemma 2.1) combined with a direct, grid-size-independent $\mathsf{PLS}$-to-Strategy contradiction lemma (Lemma 2.2) proves that every private-coin ROM reduction $(f_{\mathbf{r}}, g_{\mathbf{r}})$ of pointer depth $d_f$, decoder depth $d_g$, and arbitrary target grid size $M \ge 2$ from $\mathsf{PWPP}$ (`Pigeon` on $[N]^{2N}$) to $\mathsf{PLS}_M$ satisfies
   $$\mathrm{err}_{\mathrm{priv}}(\mathrm{id}, f, g) \ge \left(1 - \frac{W}{N}\right)^W \ge 1 - \frac{W^2}{N}, \qquad W := 2d_f + 2^s(d_g + 2) \le N.$$
   Consequently, any private-coin ROM reduction of depth $d_f, d_g = \mathrm{polylog}(N)$ from $\mathsf{PWPP}$ to $\mathsf{PLS}$ achieving error $\le 1/3$ requires $s \ge \frac{1}{2}\log_2 N - O(\log\log N)$ private random bits (and for $s \le (\frac{1}{2} - \eta)\log_2 N$, error is $1 - N^{-\Omega(1)}$).

3. **Theorem 3 (New Subclass Separations in Romantica: $\mathsf{PPA}_q \not\subseteq \mathsf{PLS}$ for Every Integer $q \ge 2$).**
   For every integer $q \ge 2$—in particular every odd prime $p \ge 3$, for which $\mathsf{PPA}_p$ is incomparable with both $\mathsf{PPA} = \mathsf{PPA}_2$ and $\mathsf{PWPP}$—we construct an explicit uniform problem $F^{(p)}_N \in \mathsf{PPA}_p$ ($\mathrm{ZeroEdge}^{(p)}_G$ on the folded Reed–Solomon hypergraph $G$ of `2611.05308v1` Theorem 10 (`thm:graph-existence`), via a rectangular-box $\mathrm{Mod}_p$ encoding with exact DP ranking/unranking) and prove that every public-coin ROM reduction of query depth $d_f, d_g \le \exp((\log N)^{1/4 - o(1)})$—and every bounded-coin private-coin ROM reduction of depth $\mathrm{polylog}(N)$ using $s \le c\,(\log N / \log\log N)^{1/4}\log\log N$ private random bits—from $F^{(p)}_N$ to $\mathsf{PLS}$ has error $1 - \exp(-\Omega(\frac{\log N}{p\log\log N}))$. Since $\mathsf{PPA}_p \subseteq \mathsf{PPA}_q$ whenever $p \mid q$ (Lemma 3.1), this yields $\mathsf{PPA}_q \not\subseteq_{\mathrm{pub\text{-}ROM}} \mathsf{PLS}$ (and bounded-coin $\mathsf{PPA}_q \not\subseteq_{\mathrm{priv\text{-}ROM}, s} \mathsf{PLS}$) for every fixed integer $q \ge 2$.

**Explicit Scope of What Remains Open.** Our results leave open: (i) private-coin ROM separations against $\mathsf{PLS}$ in the intermediate polynomial-randomness regime $\omega(\log N) \le s \le \mathrm{polylog}(N)$ against computationally unbounded $(u, I)$-solvers (or in the white-box circuit-description model); (ii) private-coin separations targeting $\mathsf{PWPP}$ (which does not contain $\mathsf{UEoPL}$); and (iii) public-coin Romantica separations requiring lower bounds beyond $\mathsf{PLS}$ (such as $\mathsf{PPAD} \not\subseteq_{\mathrm{pub\text{-}ROM}} \mathsf{PLS}$, $\mathsf{PLS} \not\subseteq_{\mathrm{pub\text{-}ROM}} \mathsf{PPAD}/\mathsf{PPA}/\mathsf{PPP}/\mathsf{PWPP}$, or $\mathsf{PWPP}/\mathsf{PPA} \not\subseteq_{\mathrm{pub\text{-}ROM}} \mathsf{PPA}_q/\mathsf{PPAD}$, the latter encountering the approximate Nullstellensatz / $\mathrm{AC}^0[p]$-Frege barrier discussed in `2611.05308v1` §1.2.2).

---

## Section 1: Formal Model and Definitions

We follow the decision-tree ROM formulation of `arXiv:2611.05308v1` §2.1 (`sec:tfnp-rom-def-short`), §4 (`sec:ueopl`), §5 (`sec:PLS_separations`), and Appendix A (`glossary`).

### 1.1 Total Search Problems in $\mathsf{TFNP}^{\mathrm{dt}}$
A *total search problem* is a family $F = \{F_N\}_{N \ge 1}$ with $F_N \subseteq \Sigma_N^N \times \mathcal{O}_N$ such that for every $u \in \Sigma_N^N$ the solution set
$$\mathrm{Sol}_{F_N}(u) := \{o \in \mathcal{O}_N \mid (u, o) \in F_N\}$$
is nonempty. We say $F \in \mathsf{TFNP}^{\mathrm{dt}}$ if $|\mathcal{O}_N| \le 2^{\mathrm{polylog}(N)}$ and for each $o \in \mathcal{O}_N$ there is a decision tree $V_{N, o}\colon \Sigma_N^N \to \{0, 1\}$ of depth $v = v(N) \le \mathrm{polylog}(N)$ deciding $(u, o) \in F_N$. We write $M := |\mathcal{O}_N|$ and $C(u) := |\mathrm{Sol}_{F_N}(u)| \ge 1$.

### 1.2 Canonical Complete Problems
We recall the exact definitions from `2611.05308v1` Definition 3 (`def:ueopl`) and Appendix A (`glossary`), plus the standard canonical problem for $\mathsf{PPA}_q$ (Papadimitriou 1994; Göös–Kamath–Robere–Sokolov 2019):

- **$\mathsf{PLS}_T$ ($\mathrm{Sink-of-DAG}$ on $[T] \times [T]$, $T \ge 2$):** Input is $\mathrm{Succ}_{t, j} \in [T] \cup \{\bot\}$ for $(t, j) \in [T] \times [T]$. Node $(t, j)$ is *active* if $\mathrm{Succ}_{t, j} \neq \bot$. Solutions are:
  1. $(1, 1)$ if $(1, 1)$ is inactive;
  2. $(T, j)$ if $(T, j)$ is active;
  3. $(t, j)$ with $t < T$ if $(t, j)$ is active and $(t + 1, \mathrm{Succ}_{t, j})$ is inactive.

- **$\mathsf{UEoPL}_T$ ($\mathrm{Unique End of Potential Line}$ on $[T] \times [T]$, $T \ge 2$; `2611.05308v1` Def. 3):** Input is $\mathrm{Succ}_{t, j} \in [T] \cup \{\bot\}$ for $(t, j) \in [T] \times [T]$ and $\mathrm{Pred}_{t, j} \in [T] \cup \{\bot\}$ for $(t, j) \in \{2, \dots, T\} \times [T]$. A node $(t, j)$ with $t < T$ is *active* iff $\mathrm{Succ}_{t, j} = k \neq \bot$ and $\mathrm{Pred}_{t + 1, k} = j$; a node $(T, j)$ is *active* iff $\mathrm{Succ}_{T, j} \neq \bot$. Node $(t, j)$ is a *proper sink* if it is inactive and some active node has $(t, j)$ as its successor; node $(t, j)$ is a *proper source* if it is active, $t < T$, and no active node has $(t, j)$ as its successor. Solutions are:
  1. $(1, 1)$ if $(1, 1)$ is inactive;
  2. $(T, j)$ if $(T, j)$ is active;
  3. $(t, j)$ if $(t, j)$ is a proper sink;
  4. $(t, j)$ if $(t, j) \neq (1, 1)$ and $(t, j)$ is a proper source;
  5. $\{(t, j_1), (t, j_2)\}$ with $j_1 \neq j_2$ if both $(t, j_1)$ and $(t, j_2)$ are active.
  *(Removing Type 5 yields $\mathsf{EoPL}_T$.)*

- **$\mathsf{PPP}_H$ ($\mathrm{Pigeon}$ on $[H]^{H+1}$):** Input is $P \in [H]^{H+1}$; a solution is $\{p_1, p_2\} \in \binom{[H+1]}{2}$ with $P(p_1) = P(p_2)$.
- **$\mathsf{PWPP}_N$ ($\mathrm{WeakPigeon}$ on $[N]^{2N}$):** Input is $u \in [N]^{2N}$; a solution is $\{i, j\} \in \binom{[2N]}{2}$ with $u_i = u_j$.
- **$\mathsf{PPA}_q$ ($\mathrm{Mod}_q$ on $[M']$ with $M' \not\equiv 0 \pmod q$, $q \ge 2$):** Input is a function $P\colon [M'] \to \binom{[M']}{q} \cup \{\bot\}$ (assigning to each $x \in [M']$ either $\bot$ or a $q$-element subset of $[M']$). A solution is any $x \in [M']$ such that $P(x) = \bot$, or $x \notin P(x)$, or $P(y) \neq P(x)$ for some $y \in P(x)$. Totality holds immediately: if no solution exists, $\{P(x) : x \in [M']\}$ partitions $[M']$ into disjoint $q$-element blocks, contradicting $q \nmid M'$. (For $q = 2$, this is equivalent to $\mathrm{Lonely}$ in `2611.05308v1` Appendix A.)

### 1.3 Public-Coin and Private-Coin Black-Box Reductions
Let $F \subseteq \Sigma^N \times \mathcal{O}$ and $R \subseteq \Gamma^m \times \mathcal{O}'$ be total search problems.

- A **public (deterministic) reduction** $(f, g)$ from $F$ to $R$ of pointer depth $d_f$, decoder depth $d_g$, and complexity $c = \max(d_f, d_g) + \log_2 m$ consists of decision trees $f = (f_1, \dots, f_m)$ of depth $\le d_f$ defining $f(u) \in \Gamma^m$ and decision trees $g = (g_z)_{z \in \mathcal{O}'}$ of depth $\le d_g$ mapping $z \in \mathcal{O}'$ to $g_z(u) \in \mathcal{O} \cup \{\bot\}$. Its public-coin error over $\mathbf{u} \sim \Sigma^N$ is
  $$\mathrm{err}_{\mathrm{pub}}(\mathrm{id}, f, g) := \Pr_{\mathbf{u} \sim \Sigma^N}\!\Big[\exists z \in \mathrm{Sol}_R(f(\mathbf{u})) : (\mathbf{u}, g_z(\mathbf{u})) \notin F\Big].$$
  When $\mathrm{err}_{\mathrm{pub}} = 0$ on all $u \in \Sigma^N$, $(f, g)$ is a *zero-error deterministic reduction*.

- A **black-box private-coin reduction** $(f_{\mathbf{r}}, g_{\mathbf{r}})$ from $F$ to $R$ over a finite probability space $(\mathcal{R}, \mu)$ of private coins $\mathbf{r}$ consists of a public reduction $(f_r, g_r)$ of depth $(d_f, d_g)$ and target size $m$ for each $r \in \mathcal{R}$.
  A **solver** $A$ for $R$ is an arbitrary (computationally unbounded, possibly randomized) mapping taking $(u, I) \in \Sigma^N \times \Gamma^m$ (both the full oracle $u$ and the full target instance $I = f_{\mathbf{r}}(u)$, *without* $\mathbf{r}$) to a valid solution $A(u, I) \in \mathrm{Sol}_R(I)$.
  For any fixed $u \in \Sigma^N$ and $I$ in the support of $f_{\mathbf{r}}(u)$, the conditional failure probability of a solution $z \in \mathrm{Sol}_R(I)$ is
  $$\mathrm{fail}(u, I, z) := \Pr_{\mathbf{r}' \sim \mu \mid f_{\mathbf{r}'}(u) = I}\!\Big[(u, g_{\mathbf{r}', z}(u)) \notin F\Big].$$
  By linearity of expectation, the supremum over all randomized solvers $A$ is attained by the deterministic Bayes-optimal solver $A^*(u, I) \in \arg\max_{z \in \mathrm{Sol}_R(I)} \mathrm{fail}(u, I, z)$. Thus:
  - The **worst-case private-coin error** is
    $$\mathrm{err}_{\mathrm{priv}}^{\mathrm{wc}}(f, g) := \max_{u \in \Sigma^N} \sup_A \Pr_{\mathbf{r} \sim \mu}\!\Big[(u, g_{\mathbf{r}, A(u, f_{\mathbf{r}}(u))}(u)) \notin F\Big] = \max_{u \in \Sigma^N} \mathbb{E}_{\mathbf{r} \sim \mu}\!\left[\max_{z \in \mathrm{Sol}_R(f_{\mathbf{r}}(u))} \mathrm{fail}(u, f_{\mathbf{r}}(u), z)\right].$$
  - The **Romantica (average-case) private-coin error** for a locally samplable distribution $\omega(\mathbf{u})$ ($\mathbf{u} \sim \Sigma^t$) is
    $$\mathrm{err}_{\mathrm{priv}}(\omega, f, g) := \sup_A \Pr_{\mathbf{u} \sim \Sigma^t,\, \mathbf{r} \sim \mu}\!\Big[(\omega(\mathbf{u}), g_{\mathbf{r}, A(\mathbf{u}, f_{\mathbf{r}}(\mathbf{u}))}(\mathbf{u})) \notin F\Big] = \mathbb{E}_{\mathbf{u}, \mathbf{r}}\!\left[\max_{z \in \mathrm{Sol}_R(f_{\mathbf{r}}(\mathbf{u}))} \mathrm{fail}_\omega(\mathbf{u}, f_{\mathbf{r}}(\mathbf{u}), z)\right].$$
    When $\omega = \mathrm{id}$, $\mathrm{err}_{\mathrm{priv}}(\mathrm{id}, f, g) \le \mathrm{err}_{\mathrm{priv}}^{\mathrm{wc}}(f, g)$. More generally, absorbing $\omega$ into $F' = \{(u, o) \mid (\omega(u), o) \in F\}$ multiplies the verifier depth by $\mathrm{depth}(\omega) = \mathrm{polylog}(N)$, so worst-case private-coin reducibility for all of $\mathsf{TFNP}^{\mathrm{dt}}$ immediately implies Romantica private-coin reducibility for every locally samplable distribution $\omega$.
  - We say $(f_{\mathbf{r}}, g_{\mathbf{r}})$ uses at most **$s$ private random bits** if $|\mathrm{supp}(\mu)| \le 2^s$.

---

## Section 2: Unconditional Black-Box Private-Coin Collapse ($\mathsf{TFNP}^{\mathrm{dt}} \subseteq_{\mathrm{priv}} \mathsf{UEoPL}^{\mathrm{dt}}$)

### Theorem 1 (Private-Coin Collapse of $\mathsf{TFNP}^{\mathrm{dt}}$ into $\mathsf{UEoPL}^{\mathrm{dt}}$)
Let $F \subseteq \Sigma^N \times \mathcal{O}$ be any total search problem with $|\mathcal{O}| = M \ge 1$ and solution-verifier depth $v \ge 1$. Let $K \ge 1$ be any integer parameter, and set
$$W := KM + 1, \qquad T := 1 + \max\!\Big\{W,\; M^2 \cdot \big\lceil \log_2(K^2 M) \big\rceil\Big\}.$$
(Notice $T \ge W + 1 \ge 3$ and $\log_2 T = O(\log M + \log K)$.)
Then there exists a black-box private-coin reduction $(f_{\mathbf{r}}, g_{\mathbf{r}})$ from $F$ to $\mathsf{UEoPL}_T$ such that:
1. Every pointer $\mathrm{Succ}_{t, j}$ and $\mathrm{Pred}_{t, j}$ of $f_r(u)$ is computed by a decision tree over $u$ of depth at most **$2v$**, and every decoder $g_{r, z}$ makes **$0$ queries** to $u$ (depth $0$).
2. For every input $u \in \Sigma^N$ (with $C := |\mathrm{Sol}_F(u)| \ge 1$) and every computationally unbounded solver $A\colon \Sigma^N \times \mathrm{Inst}(\mathsf{UEoPL}_T) \to \mathrm{Sol}(\mathsf{UEoPL}_T)$,
   $$\Pr_{\mathbf{r}}\!\Big[\big(u,\, g_{\mathbf{r}, A(u, f_{\mathbf{r}}(u))}(u)\big) \notin F\Big] \le \frac{1}{K C + 1} + K C \left(1 - \frac{C^2}{M^2}\right)^{T - 1} \le \frac{1}{K + 1} + \frac{1}{K} < \frac{2}{K}.$$

### Proof of Theorem 1

#### Step 1: Track Set and Private Coin Space
Define the set of $W = KM + 1$ *tracks*
$$\mathcal{K} := \{0\} \sqcup (\mathcal{O} \times [K]),$$
consisting of one *main track* $0$ and $K$ duplicate *solution-candidate tracks* $(o, c)$ for each candidate $o \in \mathcal{O}$ and copy index $c \in [K]$.

Let the private coin $\mathbf{r} = \big(\{\mathbf{o}_{k, t}\}_{k \in \mathcal{K},\, t \in [T]},\; \{\bm{\sigma}_t\}_{t \in [T]}\big)$ be drawn **uniformly at random** from the finite product space $\mathcal{R}$ defined by:
- For every track $k \in \mathcal{K}$ and every row $t \in [T]$, an independent uniformly random probe $\mathbf{o}_{k, t} \sim \mathrm{Unif}(\mathcal{O})$.
- At row $t = 1$, a uniformly random bijection $\bm{\sigma}_1\colon \mathcal{K} \to [W]$ conditioned on $\bm{\sigma}_1(0) = 1$.
- For each row $t \in \{2, \dots, T\}$, an independent uniformly random bijection $\bm{\sigma}_t\colon \mathcal{K} \to [W]$.

*(Here $|\mathcal{R}| = M^{WT} \cdot (W - 1)! \cdot (W!)^{T - 1}$, and $\mu$ is the uniform distribution on $\mathcal{R}$.)*

#### Step 2: Construction of the $\mathsf{UEoPL}_T$ Instance $f_r(u)$
Fix $r = (\{o_{k, t}\}, \{\sigma_t\}) \in \mathcal{R}$ and $u \in \Sigma^N$. For each track $k \in \mathcal{K}$ and row $t \in [T]$, define the binary track-activity bit $A_t(k; u, r) \in \{0, 1\}$ by:
- For the main track $k = 0$:
  $$A_t(0; u, r) := \mathbf{1}\!\big[(u, o_{0, t}) \notin F\big] \qquad (\text{decided in } \le v \text{ queries to } u).$$
- For a candidate track $k = (o, c) \in \mathcal{O} \times [K]$:
  $$A_t((o, c); u, r) := \mathbf{1}\!\big[(u, o) \in F\big] \cdot \mathbf{1}\!\big[(u, o_{(o, c), t}) \notin F\big] \qquad (\text{decided in } \le 2v \text{ queries to } u).$$
Intuitively, every non-solution track $(o, c)$ with $(u, o) \notin F$ is identically inactive on all $T$ rows; meanwhile, the main track $0$ and every valid solution track $k \in S(u) := \mathrm{Sol}_F(u) \times [K]$ independently experience "breaks" ($A_t(k) = 0$) at each row $t$ with the exact same probability $p(u) := C(u)/M$.

We embed the $W$ tracks into columns $[W] \subseteq [T]$ of the $T \times T$ grid, leaving padding columns $\{W + 1, \dots, T\}$ completely inactive:
- For every $(t, j) \in [T] \times \{W + 1, \dots, T\}$: set $\mathrm{Succ}_{t, j} := \bot$ (and $\mathrm{Pred}_{t, j} := \bot$ for $t \ge 2$).
- For every $t \in [T]$ and $j \in [W]$, let $k := \sigma_t^{-1}(j) \in \mathcal{K}$, and set:
  $$\mathrm{Succ}_{t, j}(u) := \begin{cases} \sigma_{t+1}(k) & \text{if } t < T \text{ and } A_t(k; u, r) = 1, \\ 1 & \text{if } t = T \text{ and } A_T(k; u, r) = 1, \\ \bot & \text{if } A_t(k; u, r) = 0, \end{cases}$$
  and for $t \in \{2, \dots, T\}$ and $j \in [W]$ (still with $k = \sigma_t^{-1}(j)$):
  $$\mathrm{Pred}_{t, j}(u) := \begin{cases} \sigma_{t-1}(k) & \text{if } A_{t-1}(k; u, r) = 1, \\ \bot & \text{if } A_{t-1}(k; u, r) = 0. \end{cases}$$

Each pointer $\mathrm{Succ}_{t, j}$ and $\mathrm{Pred}_{t, j}$ evaluates a single bit $A_\tau(k; u, r)$, so its decision-tree depth over $u$ is at most **$2v$**.

**Claim 1.1 (Exact Activity Characterization).** *In $I = f_r(u)$, a node $(t, j) \in [T] \times [T]$ is active in the sense of $\mathsf{UEoPL}_T$ if and only if $j \in [W]$ and $A_t(\sigma_t^{-1}(j); u, r) = 1$. Moreover, for $t \ge 2$, $(t, j)$ has an active predecessor in row $t - 1$ if and only if $j \in [W]$ and $A_{t-1}(\sigma_t^{-1}(j); u, r) = 1$ (in which case its unique active predecessor is $(t - 1, \sigma_{t-1}(\sigma_t^{-1}(j)))$).*

*Proof.* Columns $j > W$ have $\mathrm{Succ}_{t, j} = \bot$ and are never the value of any $\mathrm{Succ}_{t-1, \cdot}$, so they are inactive and have no active predecessors. For $t = T$ and $j \in [W]$, $(T, j)$ is active iff $\mathrm{Succ}_{T, j} \neq \bot \iff A_T(\sigma_T^{-1}(j)) = 1$. For $t < T$ and $j = \sigma_t(k) \in [W]$: if $A_t(k) = 0$ then $\mathrm{Succ}_{t, j} = \bot$ (inactive); if $A_t(k) = 1$ then $\mathrm{Succ}_{t, j} = j' := \sigma_{t+1}(k) \in [W]$, and since $\sigma_{t+1}^{-1}(j') = k$ and $A_{(t+1)-1}(k) = A_t(k) = 1$, we have $\mathrm{Pred}_{t+1, j'} = \sigma_t(k) = j$, so $(t, j)$ is active. Finally, for $t \ge 2$ and $j = \sigma_t(k) \in [W]$, the only node in row $t - 1$ that can point to $(t, j)$ is $(t - 1, \sigma_{t-1}(k))$, which is active and points to $(t, j)$ iff $A_{t-1}(k) = 1$. $\square$

#### Step 3: Zero-Query Decoder $g_{r, z}$ and Classification of Solutions
Given $r$ and any valid solution $z \in \mathrm{Sol}_{\mathsf{UEoPL}_T}(f_r(u))$, define $g_{r, z}$ (using **zero** queries to $u$) according to the five $\mathsf{UEoPL}_T$ solution types:
1. **Type 1 ($z = (1, 1)$ inactive):** Output $o_{0, 1}$.
   *Soundness:* Since $\sigma_1(0) = 1$, Claim 1.1 gives $A_1(0) = 0$, so $(u, o_{0, 1}) \in F$.
2. **Type 3 ($z = (t, j)$ is a proper sink):** Compute $k = \sigma_t^{-1}(j)$. Output $o$ if $k = (o, c) \in \mathcal{O} \times [K]$, or $o_{0, t}$ if $k = 0$.
   *Soundness:* By Claim 1.1, $t \ge 2$, $j \in [W]$, $A_{t-1}(k) = 1$, and $A_t(k) = 0$. If $k = (o, c)$, $A_{t-1}(o, c) = 1 \implies (u, o) \in F$. If $k = 0$, $A_t(0) = 0 \implies (u, o_{0, t}) \in F$.
3. **Type 4 ($z = (t, j) \neq (1, 1)$ with $t < T$ is a proper source):** Compute $k = \sigma_t^{-1}(j)$. Output $o$ if $k = (o, c) \in \mathcal{O} \times [K]$, or $o_{0, t-1}$ if $k = 0$.
   *Soundness:* By Claim 1.1, $j \in [W]$ and $A_t(k) = 1$. If $k = (o, c)$, $A_t(o, c) = 1 \implies (u, o) \in F$. If $k = 0$, then since $(t, j) \neq (1, 1)$ and $\sigma_1(0) = 1$, we must have $t \ge 2$; since $(t, j)$ has no active predecessor, Claim 1.1 gives $A_{t-1}(0) = 0 \implies (u, o_{0, t-1}) \in F$.
4. **Type 5 ($z = \{(t, j_1), (t, j_2)\}$ with $j_1 < j_2$ both active):** Compute $k_1 = \sigma_t^{-1}(j_1)$ and $k_2 = \sigma_t^{-1}(j_2)$. Since $j_1 \neq j_2$, $k_1 \neq k_2$, so at least one of $k_1, k_2$ is not $0$; take the first non-$0$ entry $(o, c)$ and output $o$.
   *Soundness:* By Claim 1.1, $A_t(o, c) = 1 \implies (u, o) \in F$.
5. **Type 2 ($z = (T, j)$ active in row $T$):** Compute $k = \sigma_T^{-1}(j)$. If $k = (o, c) \in \mathcal{O} \times [K]$, output $o$; if $k = 0$, output $\bot$.
   *Soundness:* By Claim 1.1, $j \in [W]$ and $A_T(k) = 1$. If $k = (o, c)$, $(u, o) \in F$.

Therefore, **the unique valid solution of $f_r(u)$ on which $g_{r, z}$ can ever fail is the Type-2 solution $z = (T, \sigma_T(0))$** (when $A_T(0) = 1$).

#### Step 4: Graph-Preserving Swap Involution $\Phi_{k^*}$ and Exact Error Bound
Fix an arbitrary input $u \in \Sigma^N$ (with $C = |\mathrm{Sol}_F(u)| \ge 1$) and any deterministic solver $A\colon \Sigma^N \times \mathrm{Inst}(\mathsf{UEoPL}_T) \to \mathrm{Sol}(\mathsf{UEoPL}_T)$. Let $S(u) := \mathrm{Sol}_F(u) \times [K]$, so $|S(u)| = K C$.

For each valid solution track $k^* \in S(u)$ and each $r = (\{o_{k, t}\}, \{\sigma_t\}) \in \mathcal{R}$, define the first simultaneous break of Track $0$ and Track $k^*$ strictly before row $T$:
$$t^*(r; k^*) := \min\big\{t \in \{1, \dots, T - 1\} \;\big|\; (u, o_{0, t}) \in F \;\land\; (u, o_{k^*, t}) \in F\big\},$$
and let $E_{k^*} := \{r \in \mathcal{R} \mid t^*(r; k^*) \text{ exists}\}$. Define the map $\Phi_{k^*}\colon E_{k^*} \to E_{k^*}$ sending $r = (\{o_{k, t}\}, \{\sigma_t\})$ to $r' = (\{o'_{k, t}\}, \{\sigma'_t\})$ by:
- For all $t \le t^*(r; k^*)$: leave $o'_{k, t} := o_{k, t}$ (all $k \in \mathcal{K}$) and $\sigma'_t := \sigma_t$ unchanged.
- For all $t > t^*(r; k^*)$: swap Track $0$ and Track $k^*$ in both probes and column assignments, leaving all other tracks unchanged:
  $$o'_{0, t} := o_{k^*, t}, \quad o'_{k^*, t} := o_{0, t}, \quad \sigma'_t(0) := \sigma_t(k^*), \quad \sigma'_t(k^*) := \sigma_t(0),$$
  and $o'_{k, t} := o_{k, t}$, $\sigma'_t(k) := \sigma_t(k)$ for all $k \notin \{0, k^*\}$.

We verify four exact properties of $\Phi_{k^*}$:

1. **Well-defined involution on $E_{k^*}$:** Since $t^*(r; k^*) \ge 1$, the condition $t > t^*(r; k^*)$ implies $t \ge 2$, so $\sigma'_1 = \sigma_1$ preserves $\sigma'_1(0) = 1$, and $r' \in \mathcal{R}$. Because $t^*(r; k^*)$ depends only on $\{(o_{0, t}, o_{k^*, t}) : t \le t^*(r; k^*)\}$, which $\Phi_{k^*}$ leaves unchanged, $r' \in E_{k^*}$ with $t^*(r'; k^*) = t^*(r; k^*)$. Swapping $0$ and $k^*$ twice for $t > t^*(r; k^*)$ restores $r$, so $\Phi_{k^*}(\Phi_{k^*}(r)) = r$.
2. **Exact graph invariance ($f_{\Phi_{k^*}(r)}(u) = f_r(u)$):** Let $t^* := t^*(r; k^*)$ and write $A_t(k) = A_t(k; u, r)$, $A'_t(k) = A_t(k; u, r')$. Since $k^* = (o^*, c^*) \in S(u)$ has $(u, o^*) \in F$, for every $t \in [T]$ we have $A_t(k^*) = \mathbf{1}[(u, o_{k^*, t}) \notin F]$ and $A'_t(k^*) = \mathbf{1}[(u, o'_{k^*, t}) \notin F]$. Hence:
   - For $t \le t^*$: $A'_t(k) = A_t(k)$ for all $k \in \mathcal{K}$, and $\sigma'_t = \sigma_t$.
   - For $t > t^*$: $A'_t(0) = A_t(k^*)$, $A'_t(k^*) = A_t(0)$, and $A'_t(k) = A_t(k)$ for $k \notin \{0, k^*\}$, while $\sigma'_t$ applies the exact same swap $0 \leftrightarrow k^*$.
   - **Check $\mathrm{Succ}_{t, j}$ for $j \in [W]$:**
     - If $t < t^*$: $\sigma'_t = \sigma_t$, $\sigma'_{t+1} = \sigma_{t+1}$ (as $t + 1 \le t^*$), and $A'_t = A_t$, so $\mathrm{Succ}'_{t, j} = \mathrm{Succ}_{t, j}$.
     - If $t = t^*$: let $k = \sigma_{t^*}^{-1}(j) = (\sigma'_{t^*})^{-1}(j)$. If $k \in \{0, k^*\}$, then by definition of $t^*$, $A_{t^*}(k) = A'_{t^*}(k) = 0$, so $\mathrm{Succ}'_{t^*, j} = \bot = \mathrm{Succ}_{t^*, j}$. If $k \notin \{0, k^*\}$, then $A'_{t^*}(k) = A_{t^*}(k)$ and $\sigma'_{t^*+1}(k) = \sigma_{t^*+1}(k)$, so $\mathrm{Succ}'_{t^*, j} = \mathrm{Succ}_{t^*, j}$.
     - If $t > t^*$: let $k = \sigma_t^{-1}(j)$ and $k' = (\sigma'_t)^{-1}(j)$ (so $k' = \tau(k)$ where $\tau = (0\;\;k^*)$). Then $A'_t(k') = A_t(k)$ and (if $t < T$) $\sigma'_{t+1}(k') = \sigma_{t+1}(k)$, so $\mathrm{Succ}'_{t, j} = \mathrm{Succ}_{t, j}$.
   - **Check $\mathrm{Pred}_{t, j}$ for $t \in \{2, \dots, T\}$ and $j \in [W]$:**
     - If $t \le t^*$: $\sigma'_t = \sigma_t$, $\sigma'_{t-1} = \sigma_{t-1}$, and $A'_{t-1} = A_{t-1}$, so $\mathrm{Pred}'_{t, j} = \mathrm{Pred}_{t, j}$.
     - If $t = t^* + 1$: let $k = \sigma_{t^*+1}^{-1}(j)$ and $k' = (\sigma'_{t^*+1})^{-1}(j) = \tau(k)$. If $k \in \{0, k^*\}$, then $k' \in \{0, k^*\}$ too, and $A_{t^*}(k) = A'_{t^*}(k') = 0$, so $\mathrm{Pred}'_{t^*+1, j} = \bot = \mathrm{Pred}_{t^*+1, j}$. If $k \notin \{0, k^*\}$, then $k' = k$, $A'_{t^*}(k) = A_{t^*}(k)$, and $\sigma'_{t^*}(k) = \sigma_{t^*}(k)$, so $\mathrm{Pred}'_{t^*+1, j} = \mathrm{Pred}_{t^*+1, j}$.
     - If $t > t^* + 1$: both $t > t^*$ and $t - 1 > t^*$, so $k' = \tau(k)$ satisfies $A'_{t-1}(k') = A_{t-1}(k)$ and $\sigma'_{t-1}(k') = \sigma_{t-1}(k)$, giving $\mathrm{Pred}'_{t, j} = \mathrm{Pred}_{t, j}$.
   - Columns $j > W$ are identically $\bot$ in both instances. Thus $f_{\Phi_{k^*}(r)}(u) = f_r(u)$ identically.
3. **Failure-to-success injection:** Let $E_{\mathrm{all}} := \bigcap_{k^* \in S(u)} E_{k^*}$, let
   $$B_{\mathrm{all}} := \{r \in \mathcal{R} \mid (u, g_{r, A(u, f_r(u))}(u)) \notin F\}, \qquad B := B_{\mathrm{all}} \cap E_{\mathrm{all}}.$$
   By Step 3, every $r \in B$ satisfies $A(u, f_r(u)) = (T, \sigma_T(0))$. Define $\Psi\colon B \times S(u) \to \mathcal{R}$ by $\Psi(r, k^*) := \Phi_{k^*}(r)$.
   - *Image lies in $\mathcal{R} \setminus B_{\mathrm{all}}$:* For any $(r, k^*) \in B \times S(u)$, write $r' = \Phi_{k^*}(r)$. Since $f_{r'}(u) = f_r(u)$, $A(u, f_{r'}(u)) = A(u, f_r(u)) = (T, \sigma_T(0)) = (T, \sigma'_T(k^*))$ (as $T > t^*(r; k^*)$). Hence $g_{r', A(u, f_{r'}(u))}$ decodes track $k^* = (o^*, c^*) \in S(u)$ to $o^* \in \mathrm{Sol}_F(u)$, so $r' \notin B_{\mathrm{all}}$.
   - *Injectivity:* Suppose $\Phi_{k_1}(r_1) = \Phi_{k_2}(r_2) = r'$ for $(r_1, k_1), (r_2, k_2) \in B \times S(u)$. Then $f_{r_1}(u) = f_{r'}(u) = f_{r_2}(u) =: I$, so $A(u, I) = (T, j)$ for a single $j \in [W]$. Under $r' = \Phi_{k_1}(r_1)$ we have $(\sigma'_T)^{-1}(j) = k_1$, while under $r' = \Phi_{k_2}(r_2)$ we have $(\sigma'_T)^{-1}(j) = k_2$; hence $k_1 = k_2 =: k^*$. Since $\Phi_{k^*}$ is an involution on $E_{k^*}$ and $r_1, r_2 \in B \subseteq E_{k^*}$, we obtain $r_1 = \Phi_{k^*}(r') = r_2$.

   Because $\mathbf{r}$ is uniform on $\mathcal{R}$ and $B \subseteq B_{\mathrm{all}}$ is disjoint from $\mathcal{R} \setminus B_{\mathrm{all}}$, injectivity of $\Psi$ yields
   $$|B| \cdot |S(u)| \le |\mathcal{R} \setminus B_{\mathrm{all}}| \le |\mathcal{R}| - |B| \implies \Pr_{\mathbf{r}}[\mathbf{r} \in B] = \frac{|B|}{|\mathcal{R}|} \le \frac{1}{|S(u)| + 1} = \frac{1}{K C + 1}.$$
4. **Tail bound on $\mathcal{R} \setminus E_{\mathrm{all}}$:** For each fixed $k^* \in S(u)$, the $T - 1$ pairs $(\mathbf{o}_{0, t}, \mathbf{o}_{k^*, t})$ ($t = 1, \dots, T - 1$) are mutually independent and each hits $\mathrm{Sol}_F(u) \times \mathrm{Sol}_F(u)$ with probability $(C/M)^2$. By a union bound over $k^* \in S(u)$,
   $$\Pr_{\mathbf{r}}[\mathbf{r} \notin E_{\mathrm{all}}] \le \sum_{k^* \in S(u)} \Pr_{\mathbf{r}}[\mathbf{r} \notin E_{k^*}] = K C \left(1 - \frac{C^2}{M^2}\right)^{T - 1}.$$
   To verify the final bound $\le 1/K$ for all $K \ge 1, M \ge 1, 1 \le C \le M$:
   - If $K = M = 1$, then $C = 1$, $T - 1 \ge 2$, and $1 - C^2/M^2 = 0$, so the term is $0 \le 1/K$.
   - If $K^2 M \ge 2$, then $\lceil \log_2(K^2 M) \rceil \ge \log_2(K^2 M) = \frac{\ln(K^2 M)}{\ln 2} > \ln(K^2 M)$, so $T - 1 \ge M^2 \ln(K^2 M)$. Using $1 - x \le e^{-x}$ and $1 \le C \le M$,
     $$K C \left(1 - \frac{C^2}{M^2}\right)^{T - 1} \le K M \exp\!\big(-C^2 \ln(K^2 M)\big) = K M (K^2 M)^{-C^2} \le K M (K^2 M)^{-1} = \frac{1}{K}.$$

Combining Steps 3 and 4,
$$\Pr_{\mathbf{r}}[\mathbf{r} \in B_{\mathrm{all}}] \le \Pr_{\mathbf{r}}[\mathbf{r} \in B] + \Pr_{\mathbf{r}}[\mathbf{r} \notin E_{\mathrm{all}}] \le \frac{1}{K C + 1} + K C \left(1 - \frac{C^2}{M^2}\right)^{T - 1} \le \frac{1}{K + 1} + \frac{1}{K} < \frac{2}{K}. \quad \square$$

### Lemma 1.2 (Right Composition with Zero-Error Deterministic Reductions)
Suppose $(f_{\mathbf{r}}, g_{\mathbf{r}})$ is a private-coin reduction from $F$ to $R$ of depth $(d_f, d_g)$ and worst-case error $\le \varepsilon$, and $(h_1, h_2)$ is a zero-error deterministic reduction from $R$ to $S$ of depth $(d_1, d_2)$. Then the composed private-coin reduction $(F_{\mathbf{r}}, G_{\mathbf{r}})$ defined by $F_r(u) := h_1(f_r(u))$ and $G_{r, y}(u) := g_{r, h_2(f_r(u), y)}(u)$ has pointer depth $\le d_f d_1$, decoder depth $\le d_f d_2 + d_g$, and worst-case private-coin error $\le \varepsilon$ against every unbounded solver $B(u, J) \in \mathrm{Sol}_S(J)$.

*Proof.* Given any solver $B(u, J) \in \mathrm{Sol}_S(J)$, define a solver $A(u, I) := h_2(I, B(u, h_1(I)))$ for $R$. Because $h_1$ and $h_2$ are deterministic (independent of $\mathbf{r}$), $A$ depends only on $(u, I)$; because $(h_1, h_2)$ has zero error, $A(u, I) \in \mathrm{Sol}_R(I)$ for every $I$. Moreover, $G_{r, B(u, F_r(u))}(u) = g_{r, A(u, f_r(u))}(u)$ pointwise, so $\Pr_{\mathbf{r}}[(u, G_{\mathbf{r}, B(u, F_{\mathbf{r}}(u))}(u)) \notin F] = \Pr_{\mathbf{r}}[(u, g_{\mathbf{r}, A(u, f_{\mathbf{r}}(u))}(u)) \notin F] \le \varepsilon$. $\square$

### Corollary 1.3 (Collapse of Every Standard $\mathsf{TFNP}^{\mathrm{dt}}$ Subclass Containing $\mathsf{UEoPL}^{\mathrm{dt}}$)
Since $\mathsf{UEoPL}^{\mathrm{dt}} \subseteq \mathsf{EoPL}^{\mathrm{dt}} = \mathsf{CLS}^{\mathrm{dt}} = \mathsf{PPAD}^{\mathrm{dt}} \cap \mathsf{PLS}^{\mathrm{dt}}$ and $\mathsf{PPAD}^{\mathrm{dt}} \subseteq \mathsf{PPADS}^{\mathrm{dt}} \subseteq \mathsf{PPP}^{\mathrm{dt}}$ as well as $\mathsf{PPAD}^{\mathrm{dt}} \subseteq \mathsf{PPA}_q^{\mathrm{dt}}$ for every integer $q \ge 2$ (all via zero-error deterministic $\mathrm{polylog}$-complexity reductions), Theorem 1 and Lemma 1.2 imply:
> Under unrestricted black-box private-coin reductions, **every** $F \in \mathsf{TFNP}^{\mathrm{dt}}$ reduces with complexity $\mathrm{polylog}(N)$ and worst-case error $2^{-\mathrm{polylog}(N)}$ to every class $\mathcal{C} \in \{\mathsf{UEoPL}^{\mathrm{dt}},\, \mathsf{EoPL}^{\mathrm{dt}},\, \mathsf{CLS}^{\mathrm{dt}},\, \mathsf{PPAD}^{\mathrm{dt}},\, \mathsf{PPADS}^{\mathrm{dt}},\, \mathsf{PPA}_q^{\mathrm{dt}}\;(\forall q \ge 2),\, \mathsf{PPP}^{\mathrm{dt}},\, \mathsf{PLS}^{\mathrm{dt}}\}$—both in the worst case and in Romantica over every locally samplable distribution $\omega(\mathbf{u})$.

*(Direct $\mathsf{PLS}_T$ variant: dropping $\mathrm{Pred}$ from Theorem 1 gives a direct private-coin reduction to $\mathsf{PLS}_T$ with the identical depth $2v$, decoder depth $0$, and error bound $< 2/K$.)*

### Proposition 1.4 (Direct 5-Line Private-Coin Reduction to $\mathsf{PPP}$ with Exact Error)
For any $F \subseteq \Sigma^N \times \mathcal{O}$ ($|\mathcal{O}| = M$, verifier depth $v$) and any $K \ge 1$, let $H := 2KM$. Define the private-coin reduction to $\mathsf{PPP}_H$ (`Pigeon` from $H + 1$ to $H$) with private coin $\mathbf{r} = (\mathbf{h}_0, \bm{\pi}_{\mathrm{in}}, \bm{\pi}_{\mathrm{out}}) \sim \mathrm{Unif}\big((\mathcal{O} \times [K] \times \{0, 1\}) \times S_{H+1} \times S_H\big)$:
- Index the $H + 1$ pre-permutation pigeons by $\{0\} \sqcup (\mathcal{O} \times [K] \times \{0, 1\})$ and the $H$ pre-permutation holes by $\mathcal{O} \times [K] \times \{0, 1\}$.
- Define the raw map $\psi(u; h_0)$ by $\psi(0) := h_0$, and for $(o, c, b) \in \mathcal{O} \times [K] \times \{0, 1\}$ (using $v$ queries to test $(u, o) \in F$): $\psi(o, c, b) := (o, c, 0)$ if $(u, o) \in F$, and $\psi(o, c, b) := (o, c, b)$ if $(u, o) \notin F$.
- Output the permuted instance $f_r(u)(p) := \pi_{\mathrm{out}}(\psi(\pi_{\mathrm{in}}^{-1}(p)))$ (depth $v$). Given any colliding pair $\{p_1, p_2\}$ with $f_r(u)(p_1) = f_r(u)(p_2)$, the $0$-query decoder $g_{r, \{p_1, p_2\}}$ computes $q_1 = \pi_{\mathrm{in}}^{-1}(p_1)$ and $q_2 = \pi_{\mathrm{in}}^{-1}(p_2)$, takes a non-$0$ element $(o, c, b) \in \{q_1, q_2\}$, and outputs $o$.

Then for every $u \in \Sigma^N$ (with $C = |\mathrm{Sol}_F(u)| \ge 1$), the **exact** Bayes-optimal private-coin error against all unbounded $(u, I)$-solvers is
$$\mathrm{err}_{\mathrm{priv}}^{\mathrm{opt}}(u) = \frac{M - C}{M(K C + 1)} < \frac{1}{K + 1}.$$

*Proof.* Write $h_0 = (o_0, c_0, b_0)$.
- **Case 1 ($o_0 \in \mathrm{Sol}_F(u)$, probability $C/M$):** If $b_0 = 1$, hole $(o_0, c_0, 1)$ receives only pigeon $0$ (no collision involving $0$), so every colliding pair consists of $(o, c, 0)$ and $(o, c, 1)$ with $o \in \mathrm{Sol}_F(u)$. If $b_0 = 0$, pigeon $0$ joins $(o_0, c_0, 0)$ and $(o_0, c_0, 1)$ in a size-$3$ fiber whose non-$0$ elements both carry $o_0 \in \mathrm{Sol}_F(u)$. In both subcases, $g$ succeeds with probability $1$ on every colliding pair.
- **Case 2 ($o_0 \notin \mathrm{Sol}_F(u)$, probability $(M - C)/M$):** The instance $I = f_r(u)$ has exactly $KC + 1$ fibers of size $2$—namely $KC$ valid fibers $\{\pi_{\mathrm{in}}(o, c, 0), \pi_{\mathrm{in}}(o, c, 1)\}$ for $(o, c) \in \mathrm{Sol}_F(u) \times [K]$ and one failing fiber $\{\pi_{\mathrm{in}}(0), \pi_{\mathrm{in}}(o_0, c_0, b_0)\}$—plus $2K(M - C) - 1$ singleton fibers and $KC$ empty holes. (Case 1 is completely disjoint from Case 2 in fiber-size multiset: Case 1 has either $KC$ size-$2$ fibers or one size-$3$ fiber and $KC - 1$ size-$2$ fibers.) Conditioned on Case 2 and any instance $I$, for each $(o, c) \in \mathrm{Sol}_F(u) \times [K]$, composing $\pi_{\mathrm{in}}$ on the right with the involution swapping $0 \leftrightarrow (o, c, 0)$ and $(o_0, c_0, b_0) \leftrightarrow (o, c, 1)$ and composing $\pi_{\mathrm{out}}$ on the right with the transposition swapping $(o_0, c_0, b_0) \leftrightarrow (o, c, 0)$ preserves $h_0$ and $I$ identically while moving the unique failing fiber to the $(o, c)$-th fiber. By exact symmetry, every colliding pair in $I$ fails with conditional probability $\frac{1}{KC + 1}$. Multiplying by $\Pr[\text{Case 2}] = \frac{M - C}{M}$ gives $\frac{M - C}{M(KC + 1)}$. $\square$

### Remark 1.5 (Compatibility with `2611.05308v1` Theorem 15: $\mathsf{UEoPL} = \mathsf{FP}$ in the Black-Box ROM)
Theorem 1 does *not* contradict `2611.05308v1` Theorem 15 (`thm:ueopl`), which shows that every depth-$q$ decision forest $\omega$ generating $\mathsf{UEoPL}_T$ instances can be solved in $\mathrm{poly}(q) \log T$ queries to $\mathbf{u}$. In Theorem 15, the query tree $T_\omega(\mathbf{u})$ depends on the explicit forest $\omega = f_r$, so it *knows* $r$—making it a **public-coin** solver (which trivially breaks Theorem 1 in $v$ queries by checking whether $(T, \sigma_T(0))$ is active!). By contrast, a private-coin solver $A(u, I)$ sees only $(u, I)$ and not $r$. Theorem 1 uses $\tilde{\Theta}(T \cdot KM)$ private random bits; Section 3 proves that restricting the private randomness to $s \ll \frac{1}{2}\log_2 N$ bits restores strong unconditional separations against $\mathsf{PLS}$.

---

## Section 3: Private-to-Public Compiler and Sharp Randomness Lower Bounds Against $\mathsf{PLS}$

### Lemma 2.1 (Private-to-Public Compiler for Bounded Coins)
Let $F \subseteq \Sigma^N \times \mathcal{O}$ have solution-verifier depth $v_F$, and let $R \subseteq \Gamma^m \times \mathcal{O}'$ be any total search problem. Suppose $(f_{\mathbf{r}}, g_{\mathbf{r}})$ is a private-coin ROM reduction over $\mathbf{u} \sim \Sigma^N$ from $F$ to $R$ of pointer depth $d_f$, decoder depth $d_g$, using at most $|\mathrm{supp}(\mu)| \le 2^s$ private coin values, with $\mathrm{err}_{\mathrm{priv}}(\mathrm{id}, f, g) \le \varepsilon$.
Then there exists a fixed coin $r^* \in \mathrm{supp}(\mu)$ and an **honest** deterministic decoder $G = (G_z)_{z \in \mathcal{O}'}$ of query depth at most $D := 2^s(d_g + v_F)$—meaning every leaf of $G_z$ either outputs a solution $y \in \mathcal{O}$ already certified by its root-to-leaf transcript (i.e., $(u', y) \in F$ for all $u'$ agreeing with that leaf) or outputs $\bot$—such that the public-coin reduction $(f_{r^*}, G)$ satisfies
$$\mathrm{err}_{\mathrm{pub}}(\mathrm{id}, f_{r^*}, G) \le \varepsilon.$$

*Proof.* Order the elements of $\mathrm{supp}(\mu) = \{r_1, \dots, r_L\}$ ($L \le 2^s$). For each $z \in \mathcal{O}'$, define the decision tree $G_z(u)$ to loop over $j = 1, \dots, L$: evaluate $y_j := g_{r_j, z}(u)$ (depth $\le d_g$) and run the source verifier $V_{y_j}(u)$ (depth $\le v_F$); if $V_{y_j}(u) = 1$, immediately output $y_j$; if all $L$ iterations reject, output $\bot$. Clearly $\mathrm{depth}(G_z) \le L(d_g + v_F) \le 2^s(d_g + v_F)$ and $G$ is honest.

For any $u \in \Sigma^N$ and $r \in \mathrm{supp}(\mu)$, let $I := f_r(u)$ and $\Phi(u, r) := \max_{z \in \mathrm{Sol}_R(I)} \mathrm{fail}(u, I, z) \in [0, 1]$. Suppose $(f_r, G)$ fails on $u$: then there exists $z \in \mathrm{Sol}_R(I)$ with $G_z(u) = \bot$, which means $(u, g_{r', z}(u)) \notin F$ for *every* $r' \in \mathrm{supp}(\mu)$, and in particular for every $r' \in \mathrm{supp}(\mu)$ with $f_{r'}(u) = I$. Hence $\mathrm{fail}(u, I, z) = 1$, so $\Phi(u, r) = 1$. Therefore, for every $r \in \mathrm{supp}(\mu)$,
$$\mathrm{err}_{\mathrm{pub}}(\mathrm{id}, f_r, G) \le \Pr_{\mathbf{u} \sim \Sigma^N}[\Phi(\mathbf{u}, r) = 1] \le \mathbb{E}_{\mathbf{u} \sim \Sigma^N}[\Phi(\mathbf{u}, r)].$$
Taking expectation over $\mathbf{r} \sim \mu$ gives $\mathbb{E}_{\mathbf{r}}[\mathrm{err}_{\mathrm{pub}}(\mathrm{id}, f_{\mathbf{r}}, G)] \le \mathbb{E}_{\mathbf{u}, \mathbf{r}}[\Phi(\mathbf{u}, \mathbf{r})] = \mathrm{err}_{\mathrm{priv}}(\mathrm{id}, f, g) \le \varepsilon$. Thus there exists $r^* \in \mathrm{supp}(\mu)$ with $\mathrm{err}_{\mathrm{pub}}(\mathrm{id}, f_{r^*}, G) \le \varepsilon$. $\square$

### Lemma 2.2 (Grid-Size-Independent $\mathsf{PLS}$-to-Strategy Contradiction)
Recall from `2611.05308v1` §5.2 that a *width-$W$ strategy* for a search problem $H \subseteq \Sigma^N \times \mathcal{O}_H$ is a nonempty downward-closed family $\mathcal{S} \subseteq (\Sigma \cup \{\star\})^N$ of partial assignments of width $|\mathrm{fix}(\rho)| \le W$ such that: (i) no $\rho \in \mathcal{S}$ fixes a solution of $H$ (for every $o \in \mathcal{O}_H$ there exists $u \in \mathrm{cube}(\rho)$ with $(u, o) \notin H$), and (ii) for every $\rho \in \mathcal{S}$ with $|\mathrm{fix}(\rho)| < W$ and every $i \in [N] \setminus \mathrm{fix}(\rho)$, there exists $a \in \Sigma$ with $\rho \cup \{u_i = a\} \in \mathcal{S}$.

Let $F \subseteq \Sigma^N \times \mathcal{O}$ and let $(f, G)$ be a public reduction from $F$ to $\mathsf{PLS}_M$ ($M \ge 2$) with pointer depth $d_f$ and an honest decoder $G$ of depth $D$. Set
$$W := 2 d_f + D.$$
Then there exists a DNF $B$ of width at most $W$ over $\Sigma^N$ such that $\Pr_{\mathbf{u} \sim \Sigma^N}[B(\mathbf{u}) = 1] = \mathrm{err}_{\mathrm{pub}}(\mathrm{id}, f, G)$ and $F \lor B$ admits **no** width-$W$ strategy.

*Proof.* For each candidate $\mathsf{PLS}_M$ solution $o \in [M] \times [M]$, define the decision tree $H_o$ over $\Sigma^N$:
- If $o = (1, 1)$: evaluate $\mathrm{Succ}_{1, 1}(u)$ (depth $\le d_f$). If $\mathrm{Succ}_{1, 1}(u) = \bot$, run $G_{(1, 1)}(u)$ (depth $\le D$) and accept iff it outputs $\bot$; else (if $M \ge 2$ and $\mathrm{Succ}_{1, 1}(u) = k \neq \bot$), evaluate $\mathrm{Succ}_{2, k}(u)$ (depth $\le d_f$), and if $\mathrm{Succ}_{2, k}(u) = \bot$, run $G_{(1, 1)}(u)$ and accept iff it outputs $\bot$.
- If $o = (i, j)$ with $1 \le i < M$ and $(i, j) \neq (1, 1)$: evaluate $\mathrm{Succ}_{i, j}(u)$ (depth $\le d_f$); if $\mathrm{Succ}_{i, j}(u) = k \neq \bot$, evaluate $\mathrm{Succ}_{i+1, k}(u)$ (depth $\le d_f$); if $\mathrm{Succ}_{i+1, k}(u) = \bot$, run $G_{(i, j)}(u)$ (depth $\le D$) and accept iff it outputs $\bot$.
- If $o = (M, j)$: evaluate $\mathrm{Succ}_{M, j}(u)$ (depth $\le d_f$); if $\mathrm{Succ}_{M, j}(u) \neq \bot$, run $G_{(M, j)}(u)$ (depth $\le D$) and accept iff it outputs $\bot$.

Let $B$ be the disjunction over all $o \in [M]^2$ and all accepting root-to-leaf transcripts $\tau$ of $H_o$ of the conjunction $\bigwedge_{i \in \mathrm{fix}(\tau)} [u_i = \tau_i]$. Since $\mathrm{depth}(H_o) \le 2 d_f + D = W$ and $G$ is honest, every term of $B$ has width at most $W$, and $B(u) = 1 \iff \exists o \in \mathrm{Sol}_{\mathsf{PLS}_M}(f(u))$ with $(u, G_o(u)) \notin F$, so $\Pr_{\mathbf{u}}[B(\mathbf{u}) = 1] = \mathrm{err}_{\mathrm{pub}}(\mathrm{id}, f, G)$.

Suppose for contradiction that $\mathcal{S}$ is a width-$W$ strategy for $F \lor B$. Since $\mathcal{S}$ is nonempty and downward-closed, $\star^N \in \mathcal{S}$. Given any $\rho \in \mathcal{S}$ and any decision tree $T$ of depth $\Delta$ with $|\mathrm{fix}(\rho)| + \Delta \le W$, repeatedly applying the extension property along the variables queried by $T$ (skipping variables already in $\mathrm{fix}(\rho)$) reaches a partial assignment $\rho' \in \mathcal{S}$ extending $\rho$ with $|\mathrm{fix}(\rho')| \le |\mathrm{fix}(\rho)| + \Delta$ that determines the leaf of $T$.

We walk down the rows of $\mathsf{PLS}_M$ starting at $j_1 := 1$:
- At row $1$: extend $\star^N$ along the tree for $\mathrm{Succ}_{1, 1}$ (depth $\le d_f \le W$) to obtain $\rho_1 \in \mathcal{S}$ with $|\mathrm{fix}(\rho_1)| \le d_f$ fixing $\mathrm{Succ}_{1, 1}$. If $\mathrm{Succ}_{1, 1} = \bot$, extend $\rho_1$ along $G_{(1, 1)}$ to $\rho' \in \mathcal{S}$ of width $\le d_f + D \le W$: if $G_{(1, 1)}$ outputs $y \neq \bot$, honesty implies $\rho'$ fixes the solution $y$ of $F$; if $G_{(1, 1)}$ outputs $\bot$, every $u \in \mathrm{cube}(\rho')$ makes $H_{(1, 1)}(u)$ accept along a fixed leaf, so $\rho'$ fixes a satisfied term of $B$—contradicting $\rho' \in \mathcal{S}$. Hence $\mathrm{Succ}_{1, 1} = j_2 \in [M]$.
- Inductively, for $i = 1, \dots, M - 1$, given $\rho_i \in \mathcal{S}$ of width $\le d_f$ fixing $\mathrm{Succ}_{i, j_i} = j_{i+1} \in [M]$, extend $\rho_i$ along the tree for $\mathrm{Succ}_{i+1, j_{i+1}}$ (depth $\le d_f$) to obtain $\tilde{\rho} \in \mathcal{S}$ of width $\le 2d_f$.
  - If $\mathrm{Succ}_{i+1, j_{i+1}} = \bot$, extend $\tilde{\rho}$ along $G_{(i, j_i)}$ (depth $\le D$) to obtain $\rho' \in \mathcal{S}$ of width $\le 2d_f + D = W$. By honesty of $G$ and the definition of $H_{(i, j_i)}$, $\rho'$ fixes either a solution of $F$ or a satisfied term of $B$, contradicting $\rho' \in \mathcal{S}$.
  - Otherwise $\mathrm{Succ}_{i+1, j_{i+1}} = j_{i+2} \in [M]$ (or $\neq \bot$ when $i + 1 = M$). Let $\rho_{i+1} \subseteq \tilde{\rho}$ retain only the at most $d_f$ coordinates queried by the tree for $\mathrm{Succ}_{i+1, j_{i+1}}$. By downward closure of $\mathcal{S}$, $\rho_{i+1} \in \mathcal{S}$ and $|\mathrm{fix}(\rho_{i+1})| \le d_f$.
- At row $i = M$, we hold $\rho_M \in \mathcal{S}$ of width $\le d_f$ fixing $\mathrm{Succ}_{M, j_M} \neq \bot$. Extending $\rho_M$ along $G_{(M, j_M)}$ (depth $\le D$) produces $\rho' \in \mathcal{S}$ of width $\le d_f + D \le W$ fixing either a solution of $F$ or a satisfied term of $B$ via $H_{(M, j_M)}$, a contradiction. $\square$

### Theorem 2 (Private-Coin Randomness Lower Bound for $\mathsf{PWPP} \to \mathsf{PLS}$ in Romantica)
Let $(f_{\mathbf{r}}, g_{\mathbf{r}})$ be any private-coin ROM reduction from $\mathsf{PWPP}_N$ ($\mathrm{WeakPigeon}$ on $[N]^{2N}$, verifier depth $v_F = 2$) to $\mathsf{PLS}_M$ ($M \ge 2$ arbitrary) of pointer depth $d_f$, decoder depth $d_g$, and $|\mathrm{supp}(\mu)| \le 2^s$. Set $W := 2 d_f + 2^s(d_g + 2)$. If $W \le N$, then
$$\mathrm{err}_{\mathrm{priv}}(\mathrm{id}, f, g) \ge \left(1 - \frac{W}{N}\right)^W \ge 1 - \frac{W^2}{N}.$$
In particular, if $d_f, d_g \le \frac{1}{4}\sqrt{\delta N}$ and $\mathrm{err}_{\mathrm{priv}}(\mathrm{id}, f, g) \le 1 - \delta$ (for $\delta \in (0, 1)$), then
$$s \ge \frac{1}{2}\log_2(\delta N) - \log_2(d_g + 2) - 1.$$
For $d_f, d_g = \mathrm{polylog}(N)$ and $\delta = 2/3$ (error $\le 1/3$), any private-coin ROM reduction from $\mathsf{PWPP}_N$ to $\mathsf{PLS}$ requires $s \ge \frac{1}{2}\log_2 N - O(\log\log N)$ private random bits.

*Proof.* By Lemma 2.1, there is a fixed $r^*$ and an honest decoder $G$ of depth $D = 2^s(d_g + 2)$ with $\mathrm{err}_{\mathrm{pub}}(\mathrm{id}, f_{r^*}, G) \le \mathrm{err}_{\mathrm{priv}}(\mathrm{id}, f, g)$. By Lemma 2.2, there is a width-$W$ DNF $B$ with $\Pr_{\mathbf{u}}[B(\mathbf{u}) = 1] = \mathrm{err}_{\mathrm{pub}}(\mathrm{id}, f_{r^*}, G)$ such that $\mathsf{PWPP}_N \lor B$ has no width-$W$ strategy. On the other hand, the family $\mathcal{F}$ of all partial injections in $([N] \cup \{\star\})^{2N}$ of width $\le W$ is a $W$-robust width-$W$ strategy for $\mathsf{PWPP}_N$ (`2611.05308v1` Lemma 37 (`lem:pwpp-lb-random-res`)). By `2611.05308v1` Lemma 31 (`lem:robust-delayer`), if $\Pr_{\mathbf{u}}[B(\mathbf{u}) = 1] < (1 - W/N)^W$, then $\mathsf{PWPP}_N \lor B$ has a width-$W$ strategy—contradiction. Hence $\mathrm{err}_{\mathrm{priv}}(\mathrm{id}, f, g) \ge \Pr_{\mathbf{u}}[B(\mathbf{u}) = 1] \ge (1 - W/N)^W \ge 1 - W^2/N$ (by Bernoulli's inequality for $0 \le W \le N$). For $\mathrm{err}_{\mathrm{priv}} \le 1 - \delta$, either $W > N \ge \sqrt{\delta N}$ or $W^2/N \ge \delta$, so $W \ge \sqrt{\delta N}$ unconditionally; if $d_f \le \frac{1}{4}\sqrt{\delta N}$ then $2^s(d_g + 2) = W - 2 d_f \ge \frac{1}{2}\sqrt{\delta N}$, yielding the stated lower bound on $s$. $\square$

---

## Section 4: New Subclass Separations in Romantica ($\mathsf{PPA}_q \not\subseteq \mathsf{PLS}$ for Every $q \ge 2$)

We recall the hypergraph construction of `2611.05308v1` Theorem 10 (`thm:graph-existence`):

**Fact 3.0 (`2611.05308v1` Theorem 10 (`thm:graph-existence`)).** *For every sufficiently large power of $4$, $\ell$, there is $N = \ell^{2\ell - 1}$ ($\log_2 N = (2\ell - 1)\log_2 \ell$) and an explicit $\ell$-uniform hypergraph $G = ([N], E)$ (coming from a punctured folded Reed–Solomon code over $\mathbb{F}_{\ell^2}$ with $m = \ell - 1$, $d = \tau m$, $|E| = \ell^{2(d+1)}$, and distinguished edge $e^* = [\ell] \in E$) such that, for $\tau := 3\ell / 8$:*
1. *$E$ is $(3\tau/2,\, \ell^{\ell^{1/4}},\, \ell^{2\sqrt{\ell}})$-well-spread (in particular $(\ell,\, \ell^{\ell^{1/4}},\, \ell^{2\sqrt{\ell}})$-well-spread);*
2. *$E$ is efficiently $\tau$-balanced over $\mathbb{Z}$: there is a $\mathrm{poly}(\ell)$-time computable signing $\epsilon\colon E \to \{+1, -1\}$ with $\epsilon_{e^*} = +1$, and for every $S \subseteq [N]$ with $|S| \le \tau$ a $\mathrm{poly}(\ell)$-time computable involution $\sigma_S\colon E_S \to E_S$ (where $E_S := \{e \in E : e \supseteq S\}$) satisfying $\epsilon_{\sigma_S(e)} = -\epsilon_e$ for all $e \in E_S$;*
3. *every $e \in E \setminus \{e^*\}$ satisfies $|e \cap e^*| \le \tau$; moreover, each edge $e \in E$ is canonically ordered as $e = (v_1(e), \dots, v_\ell(e))$ by its $\ell$ layers.*

### Lemma 3.1 ($\mathsf{PPA}_p \subseteq \mathsf{PPA}_q$ Whenever $p \mid q$)
Let $q \ge 2$ be any integer and $p \mid q$ a prime factor, with $k := q / p \ge 1$. Then $\mathrm{Mod}_p$ zero-error deterministically reduces to $\mathrm{Mod}_q$ with query depth $1$ and complexity $O(\log M' + \log q)$.

*Proof.* Given an instance $P\colon [M'] \to \binom{[M']}{p} \cup \{\bot\}$ of $\mathrm{Mod}_p$ with $M' = pt + r$ ($1 \le r \le p - 1$), define $P'\colon [M'] \times [k] \to \binom{[M'] \times [k]}{q} \cup \{\bot\}$ by $P'(x, i) := P(x) \times [k]$ if $P(x) \neq \bot$ and $P'(x, i) := \bot$ otherwise. The domain size is $k M' = qt + kr$ with $1 \le kr \le k(p - 1) = q - k < q$, so $q \nmid k M'$. If $P'(x, i)$ violates a $\mathrm{Mod}_q$ constraint: (a) $P'(x, i) = \bot \implies P(x) = \bot$; (b) $(x, i) \notin P'(x, i) \implies x \notin P(x)$; (c) $(y, j) \in P'(x, i)$ with $P'(y, j) \neq P'(x, i) \implies y \in P(x)$ with $P(y) \neq P(x)$. In every case, decoding $(x, i) \mapsto x$ outputs a valid solution to $\mathrm{Mod}_p$ in $0$ queries. $\square$

### Construction of $F^{(p)}_N = \mathrm{ZeroEdge}^{(p)}_G$
Fix any prime $p \ge 2$ and any $\ell$-uniform hypergraph $G = ([N], E)$ satisfying Fact 3.0 with $\tau \ge p - 1$. Set
$$r := \left\lfloor \frac{\tau}{p - 1} \right\rfloor = \left\lfloor \frac{3\ell}{8(p - 1)} \right\rfloor \ge 1, \qquad \Sigma := \mathbb{F}_p^r \quad (|\Sigma| = p^r).$$
For any $u \in \Sigma^N$, define $h_u\colon [N] \to \mathbb{F}_p^r$ by $h_u(v) := 0^r$ for $v \in e^*$ and $h_u(v) := u_v$ for $v \in [N] \setminus e^*$. Define the search problem $F^{(p)}_N \subseteq \Sigma^N \times (E \setminus \{e^*\})$ by:
$$(u, e) \in F^{(p)}_N \iff \sum_{v \in e} h_u(v) = 0^r \in \mathbb{F}_p^r.$$
Verifying $(u, e) \in F^{(p)}_N$ takes at most $\ell$ queries to $u$.

### Lemma 3.2 (Uniform Containment $F^{(p)}_N \in \mathsf{PPA}_p$)
For every prime $p \ge 2$ and every explicit $\ell$-partite $\ell$-uniform hypergraph $G = ([\ell] \times \Gamma, E)$ ($N = \ell |\Gamma|$) that is efficiently $\tau$-balanced over $\mathbb{Z}$ with $r(p - 1) \le \tau$ and $\ell = \mathrm{polylog}(N)$ (as in Fact 3.0), the problem $F^{(p)}_N$ is total and uniformly polynomial-time (hence $\mathrm{polylog}(N)$-complexity) zero-error reducible to $\mathrm{Mod}_p$ (with query depth $\ell$ and universe size $\log_2 |V_{\mathrm{box}}| = O(\ell^2 \log \ell + \ell \log p) = \mathrm{polylog}(N)$ for every fixed prime $p$).

*Proof.* Represent each coordinate $h_u(v)_j \in \{0, 1, \dots, p - 1\}$ ($v \in [N]$, $j \in [r]$) as the exact sum of $p - 1$ Boolean threshold indicators:
$$h_u(v)_j = \sum_{a = 1}^{p - 1} \mathbf{1}\!\big[h_u(v)_j \ge a\big] \in \{0, 1, \dots, p - 1\}.$$
For each edge $e \in E$, define the polynomial over $\mathbb{F}_p$:
$$p_e(u) := \prod_{j = 1}^{r} \left(1 - \left(\sum_{v \in e} \sum_{a = 1}^{p - 1} \mathbf{1}\!\big[h_u(v)_j \ge a\big]\right)^{p - 1}\right) \in \mathbb{F}_p.$$
By Fermat's Little Theorem, $p_e(u) = 1 \pmod p$ if $\sum_{v \in e} h_u(v) = 0^r \pmod p$ and $p_e(u) = 0 \pmod p$ otherwise; in particular $p_{e^*}(u) = 1 \pmod p$ identically.

**1. Indexed monomial occurrences and rectangular box domain.**
Define the index set
$$\mathcal{U}_{\mathrm{idx}} := \Big(\{\bot\} \cup \big([\ell] \times [p - 1]\big)^{p - 1}\Big)^r, \qquad |\mathcal{U}_{\mathrm{idx}}| = \Big(1 + \big(\ell(p - 1)\big)^{p - 1}\Big)^r.$$
For any edge $e = (v_1(e), \dots, v_\ell(e)) \in E$ and $\iota = (\iota_1, \dots, \iota_r) \in \mathcal{U}_{\mathrm{idx}}$, interpret each non-$\bot$ coordinate $\iota_j = ((i_{j, 1}, a_{j, 1}), \dots, (i_{j, p-1}, a_{j, p-1}))$ as selecting the vertices $v_{i_{j, t}}(e) \in e$ and thresholds $a_{j, t} \in [p - 1]$. Define:
- the $\{0, 1\}$-valued monomial evaluation
  $$m_{e, \iota}(u) := \prod_{j : \iota_j \neq \bot} \prod_{t = 1}^{p - 1} \mathbf{1}\!\big[h_u(v_{i_{j, t}}(e))_j \ge a_{j, t}\big] \in \{0, 1\},$$
- the vertex support $S(e, \iota) := \{v_{i_{j, t}}(e) \mid j \in [r],\; \iota_j \neq \bot,\; t \in [p - 1]\} \subseteq e$, which satisfies $|S(e, \iota)| \le r(p - 1) \le \tau$,
- the sign $c(e, \iota) := \epsilon_e \cdot (-1)^{|\{j \in [r] : \iota_j \neq \bot\}|} \in \{+1, -1\}$,
- and the active multiplicity $\mu(e, \iota) \in \{1, p - 1\}$ given by $\mu(e, \iota) := 1$ if $c(e, \iota) = +1$, and $\mu(e, \iota) := p - 1$ if $c(e, \iota) = -1$.

Notice two exact identities:
$$\mu(e, \iota) \equiv c(e, \iota) \pmod p, \qquad \sum_{\iota \in \mathcal{U}_{\mathrm{idx}}} c(e, \iota)\, m_{e, \iota}(u) \equiv \epsilon_e\, p_e(u) \pmod p.$$
Crucially, because $G$ is $\ell$-partite (layer $i \in [\ell]$ of any edge $e \supseteq S$ determines the exact layer index of every vertex in $S$), for any $e \in E$ and $\iota \in \mathcal{U}_{\mathrm{idx}}$ with $e' := \sigma_{S(e, \iota)}(e)$, every vertex $v \in S(e, \iota)$ lies in $e \cap e'$ at the *exact same layer* $i \in [\ell]$! Hence $(e', \iota)$ represents the exact same vertex-threshold monomial ($S(e', \iota) = S(e, \iota)$ and $m_{e', \iota}(u) = m_{e, \iota}(u)$ for all $u$), while $\epsilon_{e'} = -\epsilon_e$ gives $c(e', \iota) = -c(e, \iota)$ and therefore:
$$\mu(e, \iota) + \mu(e', \iota) = p, \qquad \big(p - \mu(e, \iota)\big) + \big(p - \mu(e', \iota)\big) = p.$$

Define the rectangular-box vertex set of our $\mathrm{Mod}_p$ instance by removing the single distinguished element $v^* := (e^*, \bot^r, 1)$:
$$V_{\mathrm{box}} := \big(E \times \mathcal{U}_{\mathrm{idx}} \times [p]\big) \setminus \{v^*\}.$$
Its cardinality is
$$|V_{\mathrm{box}}| = |E| \cdot |\mathcal{U}_{\mathrm{idx}}| \cdot p - 1 \equiv p - 1 \not\equiv 0 \pmod p,$$
and $V_{\mathrm{box}}$ admits a trivial $\mathrm{poly}(\ell, p)$-time mixed-radix bijection with $[|V_{\mathrm{box}}|]$ (each element has bit-length $O(\ell^2 \log \ell + \ell \log(\ell p))$).

**2. Local partition $P_u\colon V_{\mathrm{box}} \to \binom{V_{\mathrm{box}}}{p} \cup \{\bot\}$.**
Given $x = (e, \iota, \alpha) \in V_{\mathrm{box}}$, compute $e' := \sigma_{S(e, \iota)}(e)$ and $\mu := \mu(e, \iota)$ (note $e' \neq e$ since $\epsilon_{e'} = -\epsilon_e$):

- **Case 1 (Unused slot: $\alpha > \mu(e, \iota)$):** Pair the $p - \mu(e, \iota)$ unused slots of $(e, \iota)$ with the $p - \mu(e', \iota)$ unused slots of $(e', \iota)$:
  $$P_u(e, \iota, \alpha) := \big\{(e, \iota, \beta) : \mu(e, \iota) < \beta \le p\big\} \cup \big\{(e', \iota, \beta) : \mu(e', \iota) < \beta \le p\big\}.$$
  *Check:* This set has exact size $(p - \mu(e, \iota)) + (p - \mu(e', \iota)) = p$, uses $0$ queries to $u$, is symmetric between $(e, \iota)$ and $(e', \iota)$ because $\sigma_{S(e, \iota)}$ is an involution, and never contains $v^* = (e^*, \bot^r, 1)$ because $\mu(e^*, \bot^r) = 1$ (so $\alpha = 1$ is a *used* slot, not an unused slot!).

- **Case 2 (Used slot $\alpha \le \mu(e, \iota)$ with $m_{e, \iota}(u) = 0$):** Pair the $\mu(e, \iota)$ used slots of $(e, \iota)$ with the $\mu(e', \iota)$ used slots of $(e', \iota)$:
  $$P_u(e, \iota, \alpha) := \big\{(e, \iota, \beta) : 1 \le \beta \le \mu(e, \iota)\big\} \cup \big\{(e', \iota, \beta) : 1 \le \beta \le \mu(e', \iota)\big\}.$$
  *Check:* Since $m_{e', \iota}(u) = m_{e, \iota}(u) = 0$, both $(e, \iota)$ and $(e', \iota)$ fall into Case 2; neither can equal $(e^*, \bot^r)$ because $m_{e^*, \bot^r}(u) = 1 \neq 0$ (empty product); the block lies entirely inside $V_{\mathrm{box}}$, has exact size $\mu(e, \iota) + \mu(e', \iota) = p$, and is symmetric across all its $p$ members.

- **Case 3 (Used slot $\alpha \le \mu(e, \iota)$ with $m_{e, \iota}(u) = 1$):**
  First observe that necessarily $e \neq e^*$: for $e = e^*$, $h_u(v) = 0^r$ for all $v \in e^*$, so $m_{e^*, \iota}(u) = 0$ for every $\iota \neq \bot^r$; and for $\iota = \bot^r$, $\mu(e^*, \bot^r) = 1$, so the sole used slot $(e^*, \bot^r, 1) = v^*$ was excluded from $V_{\mathrm{box}}$.
  Query all $\ell$ vertices of $e$ to check whether $\sum_{v \in e} h_u(v) = 0^r \pmod p$:
  - **Subcase 3a ($\sum_{v \in e} h_u(v) = 0^r \pmod p$, i.e., $(u, e) \in F^{(p)}_N$):** Set $P_u(e, \iota, \alpha) := \bot$.
  - **Subcase 3b ($\sum_{v \in e} h_u(v) \neq 0^r \pmod p$, so $p_e(u) = 0 \pmod p$):** Let
    $$\mathcal{A}(e; u) := \big\{(\iota', \beta) \in \mathcal{U}_{\mathrm{idx}} \times [p] \;\big|\; m_{e, \iota'}(u) = 1,\; 1 \le \beta \le \mu(e, \iota')\big\}.$$
    Its cardinality satisfies
    $$L(e; u) := |\mathcal{A}(e; u)| = \sum_{\iota' : m_{e, \iota'}(u) = 1} \mu(e, \iota') \equiv \sum_{\iota' \in \mathcal{U}_{\mathrm{idx}}} c(e, \iota') m_{e, \iota'}(u) \equiv \epsilon_e\, p_e(u) \equiv 0 \pmod p.$$
    Moreover, $\{\iota' \in \mathcal{U}_{\mathrm{idx}} : m_{e, \iota'}(u) = 1\} = \prod_{j=1}^r A_j$ is a product set, where $A_j := \{\bot\} \cup Q_j^{p - 1}$ and $Q_j := \{(i, a) \in [\ell] \times [p - 1] \mid h_u(v_i(e))_j \ge a\}$ (each $A_j$ ordered lexicographically with $\bot$ first, with $s_j := |Q_j|^{p - 1}$). Using the $O(r)$-step suffix dynamic program $E_r = 1, O_r = 0$, $E_{j-1} = E_j + s_j O_j$, $O_{j-1} = O_j + s_j E_j$ (tracking the number of suffix completions of even/odd non-$\bot$ weight), the number of elements of $\mathcal{A}(e; u)$ in any prefix subtree at depth $j$ with prefix parity $\pi \in \{0, 1\}$ is $\mu_{\mathrm{even}} E_j + \mu_{\mathrm{odd}} O_j$ (for $\pi = 0$) or $\mu_{\mathrm{odd}} E_j + \mu_{\mathrm{even}} O_j$ (for $\pi = 1$), where $(\mu_{\mathrm{even}}, \mu_{\mathrm{odd}}) = (1, p - 1)$ if $\epsilon_e = +1$ and $(p - 1, 1)$ if $\epsilon_e = -1$. This yields an explicit $\mathrm{poly}(\ell, p)$-time bijection $\mathrm{rank}\colon \mathcal{A}(e; u) \to \{0, \dots, L(e; u) - 1\}$ with inverse $\mathrm{unrank}$. Set
    $$P_u(e, \iota, \alpha) := \Big\{\big(e,\, \mathrm{unrank}(p \lfloor \mathrm{rank}(\iota, \alpha) / p \rfloor + t)\big) \;\Big|\; t \in \{0, 1, \dots, p - 1\}\Big\}.$$
    Since $p \mid L(e; u)$, this partitions $\{e\} \times \mathcal{A}(e; u) \subseteq V_{\mathrm{box}}$ into valid consistent blocks of exact size $p$.

**3. Correctness and decoding.**
Every vertex in Cases 1, 2, and 3b belongs to a valid consistent $p$-block inside $V_{\mathrm{box}}$. Hence every solution $x = (e, \iota, \alpha) \in V_{\mathrm{box}}$ of the $\mathrm{Mod}_p$ instance $P_u$ must lie in Subcase 3a, where $e \in E \setminus \{e^*\}$ satisfies $(u, e) \in F^{(p)}_N$. Decoding $(e, \iota, \alpha) \mapsto e$ takes $0$ queries and has zero error. In particular, totality of $\mathrm{Mod}_p$ implies totality of $F^{(p)}_N$. $\square$

### Lemma 3.3 ($b$-Robust Strategy for $F^{(p)}_N$)
Let $G = ([N], E)$ be an $\ell$-uniform hypergraph that is $(\ell, W + \ell, b)$-well-spread with $e^* = [\ell] \in E$, and let $p \ge 2$, $r \ge 1$. Then $F^{(p)}_N \subseteq (\mathbb{F}_p^r)^N \times (E \setminus \{e^*\})$ admits a $b$-robust width-$W$ strategy (in the sense of `2611.05308v1` §5.2).

*Proof.* Say that a partial assignment $\rho \in (\mathbb{F}_p^r \cup \{\star\})^N$ *reveals* an edge $e \in E \setminus \{e^*\}$ if $e \setminus e^* \subseteq \mathrm{fix}(\rho)$ and $\sum_{v \in e \setminus e^*} \rho(v) = 0^r \in \mathbb{F}_p^r$. Define
$$\mathcal{F} := \big\{\rho \in (\mathbb{F}_p^r \cup \{\star\})^N \;\big|\; |\mathrm{fix}(\rho)| \le W \text{ and } \rho \text{ reveals no edge } e \in E \setminus \{e^*\}\big\}.$$
- **Nonempty and downward-closed:** $\star^N \in \mathcal{F}$ because every $e \in E \setminus \{e^*\}$ has $|e| = |e^*| = \ell$ and $e \neq e^*$, so $e \setminus e^* \neq \emptyset$. Clearly if $\rho' \subseteq \rho$ and $\rho \in \mathcal{F}$, then $\rho' \in \mathcal{F}$.
- **No $\rho \in \mathcal{F}$ fixes a solution:** Fix $\rho \in \mathcal{F}$ and any $e \in E \setminus \{e^*\}$. If $e \setminus e^* \subseteq \mathrm{fix}(\rho)$, then $\sum_{v \in e \setminus e^*} \rho(v) \neq 0^r$, so $(u, e) \notin F^{(p)}_N$ for all $u \in \mathrm{cube}(\rho)$. Otherwise there exists a free vertex $v_0 \in (e \setminus e^*) \setminus \mathrm{fix}(\rho)$; assigning all other free vertices in $e \setminus e^*$ arbitrarily and choosing $u_{v_0} \in \mathbb{F}_p^r$ so that $\sum_{v \in e \setminus e^*} u_v \neq 0^r$ (possible since $|\mathbb{F}_p^r| = p^r \ge 2$) yields $u \in \mathrm{cube}(\rho)$ with $(u, e) \notin F^{(p)}_N$.
- **$b$-robust extension property:** Fix $\rho \in \mathcal{F}$ with $|\mathrm{fix}(\rho)| < W$ and any $v \in [N] \setminus \mathrm{fix}(\rho)$.
  - If $v \in e^*$, then extending $\rho$ at $v$ never affects whether any $e \in E \setminus \{e^*\}$ is revealed, so all $p^r \ge p^r - b$ values $\alpha \in \mathbb{F}_p^r$ satisfy $\rho \cup \{u_v = \alpha\} \in \mathcal{F}$.
  - If $v \notin e^*$, let $S := \mathrm{fix}(\rho) \cup e^* \cup \{v\}$. Since $|S| \le (W - 1) + \ell + 1 = W + \ell$, $(\ell, W + \ell, b)$-well-spreadness implies that the set $E_{\mathrm{hit}} := \{e \in E \setminus \{e^*\} : v \in e \subseteq S\}$ has size $|E_{\mathrm{hit}}| \le b$. Any edge $e \in E \setminus \{e^*\}$ not containing $v$ cannot be revealed by $\rho \cup \{u_v = \alpha\}$ (since $\rho$ does not reveal it), and any edge $e \ni v$ with $e \not\subseteq S$ still has a free vertex in $e \setminus e^*$. For each $e \in E_{\mathrm{hit}}$, there is a *unique* value $\alpha_e := -\sum_{z \in e \setminus (e^* \cup \{v\})} \rho(z) \in \mathbb{F}_p^r$ for which $\rho \cup \{u_v = \alpha_e\}$ reveals $e$. Hence for every $\alpha \in \mathbb{F}_p^r \setminus \{\alpha_e : e \in E_{\mathrm{hit}}\}$—at least $p^r - |E_{\mathrm{hit}}| \ge p^r - b$ values—we have $\rho \cup \{u_v = \alpha\} \in \mathcal{F}$. $\square$

### Theorem 3 ($\mathsf{PPA}_q \not\subseteq \mathsf{PLS}$ in Romantica for Every Integer $q \ge 2$)
Let $q \ge 2$ be any fixed integer and let $p \mid q$ be its smallest prime factor. Let $G = ([N], E)$ be the explicit hypergraph of Fact 3.0 for sufficiently large power-of-$4$ parameter $\ell$ ($N = \ell^{2\ell - 1}$, $\tau = 3\ell / 8$, $b = \ell^{2\sqrt{\ell}}$), and set $r = \lfloor \frac{3\ell}{8(p-1)} \rfloor$. Then $F^{(p)}_N \in \mathsf{PPA}_p \subseteq \mathsf{PPA}_q$, and for **every** private-coin ROM reduction $(f_{\mathbf{r}}, g_{\mathbf{r}})$ over $\mathbf{u} \sim (\mathbb{F}_p^r)^N$ from $F^{(p)}_N$ to $\mathsf{PLS}_M$ ($M \ge 2$ arbitrary) of pointer depth $d_f$, decoder depth $d_g$, and $|\mathrm{supp}(\mu)| \le 2^s$ satisfying
$$W := 2 d_f + 2^s(d_g + \ell) \le \ell^{\ell^{1/4}} - \ell,$$
we have
$$\mathrm{err}_{\mathrm{priv}}(\mathrm{id}, f, g) \ge \left(1 - \frac{\ell^{2\sqrt{\ell}}}{p^r}\right)^W \ge 1 - \frac{W \cdot \ell^{2\sqrt{\ell}}}{p^r}.$$
In particular:
1. **(Public-coin ROM separation, $s = 0$):** No public-coin ROM reduction of query depth $d_f, d_g \le \exp((\log N)^{1/4 - o(1)})$ reduces $\mathsf{PPA}_q$ to $\mathsf{PLS}$; every such reduction has error $1 - \exp\!\left(-\Omega\!\left(\frac{\log N}{p \log\log N}\right)\right)$.
2. **(Bounded-coin private-coin ROM separation):** No private-coin ROM reduction of depth $d_f, d_g = \mathrm{polylog}(N)$ using $s \le \frac{1}{2}\ell^{1/4}\log_2 \ell = \Omega\!\left((\log N / \log\log N)^{1/4}\log\log N\right)$ private random bits reduces $\mathsf{PPA}_q$ to $\mathsf{PLS}$; every such reduction has error $1 - \exp\!\left(-\Omega\!\left(\frac{\log N}{p \log\log N}\right)\right)$.

*(As in `2611.05308v1` §2.1 fn. 2, uniform $\mathbf{u} \sim (\mathbb{F}_p^r)^N$ is locally samplable from a binary random oracle within total variation distance $(N p^r)^{-\Omega(1)}$ using $O(\log(N p^r)) = \mathrm{polylog}(N)$ binary queries per coordinate, transferring the separation directly to the binary ROM.)*

*Proof.* Membership $F^{(p)}_N \in \mathsf{PPA}_p \subseteq \mathsf{PPA}_q$ follows from Lemmas 3.2 and 3.1. Since $F^{(p)}_N$ has solution-verifier depth $v_F = \ell$, Lemma 2.1 produces a fixed coin $r^*$ and an honest decoder $G$ of depth $D = 2^s(d_g + \ell)$ with $\mathrm{err}_{\mathrm{pub}}(\mathrm{id}, f_{r^*}, G) \le \mathrm{err}_{\mathrm{priv}}(\mathrm{id}, f, g)$. Lemma 2.2 gives a width-$W$ DNF $B$ ($W = 2 d_f + 2^s(d_g + \ell)$) with $\Pr_{\mathbf{u}}[B(\mathbf{u}) = 1] = \mathrm{err}_{\mathrm{pub}}(\mathrm{id}, f_{r^*}, G)$ such that $F^{(p)}_N \lor B$ has no width-$W$ strategy. Since $W + \ell \le \ell^{\ell^{1/4}}$, Fact 3.0 and Lemma 3.3 yield a $b$-robust width-$W$ strategy for $F^{(p)}_N$ with $b = \ell^{2\sqrt{\ell}}$ and alphabet size $|\Sigma| = p^r$. Applying `2611.05308v1` Lemma 31 (`lem:robust-delayer`) forces
$$\mathrm{err}_{\mathrm{priv}}(\mathrm{id}, f, g) \ge \Pr_{\mathbf{u}}[B(\mathbf{u}) = 1] \ge \left(1 - \frac{b}{p^r}\right)^W \ge 1 - \frac{W \cdot b}{p^r}$$
(noting $b < p^r$ for sufficiently large $\ell$, since $\log_2 b = 2\sqrt{\ell}\log_2 \ell = o(\ell) = o(r \log_2 p)$). For any $W \le \ell^{\ell^{1/4}} = 2^{\ell^{1/4}\log_2 \ell}$,
$$\frac{W \cdot b}{p^r} \le 2^{(\ell^{1/4} + 2\sqrt{\ell})\log_2 \ell - r \log_2 p} = \exp\!\left(-\Omega\!\left(\frac{\ell \log p}{p}\right)\right) = \exp\!\left(-\Omega\!\left(\frac{\log N}{p \log\log N}\right)\right)$$
since $\log_2 N = (2\ell - 1)\log_2 \ell$. Setting $s = 0$ gives (1), and setting $d_f, d_g = \mathrm{poly}(\ell)$ with $s \le \frac{1}{2}\ell^{1/4}\log_2 \ell$ ensures $W = 2 d_f + 2^s(d_g + \ell) \le \ell^{\ell^{1/4}} - \ell$ for sufficiently large $\ell$, giving (2). $\square$

---

## Section 5: Verification Certificate

The accompanying zero-float exact-arithmetic script `targets/fleming-2611.05308-tfnp-rom-sep/verify.py` verifies every quantitative claim and construction across six independent suites:
1. **Theorem 1 Exhaustive Bayes-Optimal Verification & Involution Check:** Exhaustively enumerates the full private-coin space $\mathcal{R}$ for concrete $\mathsf{UEoPL}_T$ and $\mathsf{PLS}_T$ instances, directly verifying Claim 1.1, all 5 $\mathsf{UEoPL}$ solution decoders, exact graph invariance $f_{\Phi_{k^*}(r)}(u) = f_r(u)$ and involution property $\Phi_{k^*}^2 = \mathrm{id}$ for every $r \in E_{k^*}$, injectivity of $\Psi$, and exact `Fraction` Bayes-optimal error strictly below our analytical upper bound; also checks the closed-form tail inequality $KC(1 - C^2/M^2)^{T-1} \le 1/K$ across boundary cases $K \ge 1, M \ge 1, 1 \le C \le M$.
2. **Proposition 1.4 Direct $\mathsf{PPP}$ Collapse Exact Verification:** Exhaustively enumerates all $(h_0, \pi_{\mathrm{in}}, \pi_{\mathrm{out}})$ and confirms the exact `Fraction` Bayes-optimal error equals $\frac{M - C}{M(KC + 1)}$ to the bit.
3. **Lemma 2.1 Private-to-Public Compiler & Razborov Subspace Bound Check:** Tests exact `Fraction` compiler inequality $\mathrm{err}_{\mathrm{pub}}(f_{r^*}, G) \le \mathrm{err}_{\mathrm{priv}}(f, g)$ across adversarial private-coin matrices, verifies Bernoulli bounds in Theorem 2, and verifies exact Vandermonde subspace dimension counts for Razborov's embedding over $\mathbb{Q}$.
4. **Lemma 3.1 ($\mathsf{PPA}_p \subseteq \mathsf{PPA}_q$) Exact Verification:** Tests the block-duplication reduction for $(p, q) \in \{(2, 6), (3, 6), (3, 9), (5, 15)\}$ across valid/invalid $\mathrm{Mod}_p$ instances.
5. **Lemma 3.2 Rectangular-Box $\mathrm{Mod}_p$ Construction & DP Rank/Unrank:** Builds the full $V_{\mathrm{box}}$ instance and explicit DP rank/unrank partition $P_u$ on concrete efficiently balanced hypergraphs for $p = 2, 3, 5$, verifying $|V_{\mathrm{box}}| \equiv p - 1 \pmod p$, exact size-$p$ block consistency on all non-solution edges, and exact solution extraction on all $\mathrm{Mod}_p$ solutions.
6. **Theorem 3 Folded-RS & Asymptotic Parameter Verification:** Exact integer/rational verification of Fact 2 (`fact:YZcode`) inequalities and $W \cdot b / p^r \ll 1$ for primes $p \in \{2, 3, 5, 7, 11\}$.
