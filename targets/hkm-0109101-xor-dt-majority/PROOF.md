# Two-Sided and One-Sided Error Randomized XOR Decision Tree Complexity of `MAJORITY` (Resolution of HKM01 §6 Bullet 3) and Exact Reductions for Balanced Inputs (Bullet 4)

**Primary Source:** Thomas P. Hayes, Samuel Kutin, and Dieter van Melkebeek, *"On the Quantum Black-Box Complexity of Majority"*, `arXiv:quant-ph/0109101v3` (October 2002); *Algorithmica* 34(4):480–501, 2002, §2 (`main.tex` L233–322, with §2.1 starting at L273) and §6 ("Open Questions", `main.tex` L1410–1464).

**Status Summary (Label: written proof, verified on exact small cases & inequalities by `verify.py`; not externally peer-reviewed):**
- **HKM01 §6 Bullet 3 (Two-Sided and One-Sided Error `XOR` Decision Trees for `MAJORITY`):** **COMPLETELY RESOLVED UNCONDITIONALLY** (Theorems 1, 2, and 3 below).
  - In HKM01's worst-case depth model, **neither** two-sided error $\epsilon \in (0, \tfrac{1}{2})$ **nor** one-sided error $\epsilon \in (0, 1)$ can reduce the leading constant below $\tfrac{2}{3}$: for every $N \ge 2$ and every $\epsilon \in (0, \tfrac{1}{2})$,
    $$R_\epsilon^{\mathrm{XOR}}(\mathrm{MAJORITY}_N) \;\ge\; \frac{2}{3}N - 26\!\left(\frac{1}{2} - \epsilon\right)^{-2/3} N^{2/3}(\log_2 N)^{2/3},$$
    improving HKM01's trivial $\tfrac{1}{2}N$ lower bound in the §6 table to $\tfrac{2}{3}N - O(N^{2/3}(\log N)^{2/3})$ even for any constant $\epsilon < \tfrac{1}{2}$ (and at $\epsilon = N^{-2}$), and proving the same $\tfrac{2}{3}N - O((1-\epsilon)^{-2/3} N^{2/3}(\log N)^{2/3})$ bound for both false-positive and false-negative one-sided error $\epsilon \in (0, 1)$.
  - In sharp contrast, when cost is measured by **expected** queries on a worst-case input, error relaxation reduces the leading constant by the exact sharp linear factor $1 - 2\epsilon$ (two-sided) or $1 - \epsilon$ (one-sided):
    $$\overline{R}_\epsilon^{\mathrm{XOR}}(\mathrm{MAJORITY}_N) = (1 - 2\epsilon)\frac{2}{3}N \pm O\!\left(N^{4/5}(\log N)^{2/5}\right), \qquad \overline{R}_\epsilon^{\mathrm{XOR,1\text{-}sided}}(\mathrm{MAJORITY}_N) = (1 - \epsilon)\frac{2}{3}N \pm O\!\left(N^{4/5}(\log N)^{2/5}\right).$$
- **HKM01 §6 Bullet 4 (Balanced-Input Zero-Sided Error Lower Bound $\tfrac{2}{3}N - O(\log N)$):** **PARTIAL PROGRESS / STILL OPEN UNCONDITIONALLY** (Section 5 below). We establish an exact reduction of Bullet 4 (for full HKM01 `XOR` decision trees — allowing both single-bit queries $X_i$ and pairwise `XOR` queries $X_i \oplus X_j$, distinct from arbitrary-arity `PARITY` decision trees — weak `MAJORITY`, even and odd $N$) to a pure pairwise balanced weight-merging game with additive loss at most $\tfrac{1}{2}\log_2(\tfrac{\pi N}{2}) + o(1)$, prove Exact Equal-Pair Invariance ($E_{\mathrm{OP}}(N) \ge \tfrac{2}{3}N - \tfrac{1}{6}\log_2 N - \tfrac{1}{3}$), identify an Abstract-Tree Capacity Barrier at $\tfrac{2}{3}N - \Theta(\sqrt{N\log N})$, and prove Equal-Pair Optimality unconditionally in $\mathbb{Z}/5\mathbb{Z}$ and $\mathbb{Z}/7\mathbb{Z}$ (formulating Conjecture EPO for $\mathbb{Z}$).

---

## 1. Exact Model, Quoted Questions, and Main Theorems

### 1.1 Definitions from HKM01 (§2, `main.tex` L233–309; §2.1 starts at L273)

For $N \ge 1$ and $X = X_0 X_1 \cdots X_{N-1} \in \{0,1\}^N$, define the signed discrepancy
$$D(X) := \#\{i : X_i = 1\} - \#\{i : X_i = 0\} = 2|X| - N \in \{-N, -N+2, \dots, N\}.$$
Following HKM01 (`main.tex` L235–238), the Boolean function $\mathrm{MAJORITY}_N : \{0,1\}^N \to \{0,1\}$ is defined (weak tie-breaking) by
$$\mathrm{MAJORITY}_N(X) := \begin{cases} 1 & \text{if } D(X) \ge 0 \text{ (i.e., } |X| \ge N/2\text{)}, \\ 0 & \text{if } D(X) < 0 \text{ (i.e., } |X| < N/2\text{)}. \end{cases}$$

An **`XOR` decision tree** $T$ on $\{0,1\}^N$ (`main.tex` L276–287) is a binary decision tree whose internal nodes each query either a single input bit $X_i$ ($0 \le i \le N-1$) or the pairwise `XOR` $X_i \oplus X_j$ ($0 \le i, j \le N-1$), at unit cost per query (as distinct from arbitrary-arity `PARITY` decision trees). Its **cost** (or **depth**) is the maximum number of queries made over all $X \in \{0,1\}^N$.

A **randomized `XOR` decision tree** $\mathcal{T}$ (`main.tex` L291–298) is a probability distribution over deterministic `XOR` decision trees. Following HKM01, we distinguish two cost measures:
1. **Worst-case depth** (`main.tex` L296–298, HKM01's primary definition of *cost*): the maximum depth of any deterministic tree $T$ in the support of $\mathcal{T}$. Denote the minimum worst-case depth by:
   - $R_\epsilon^{\mathrm{XOR}}(\mathrm{MAJORITY}_N)$ for **two-sided error $\epsilon$**: $\Pr_{T \sim \mathcal{T}}[T(X) = \mathrm{MAJORITY}_N(X)] \ge 1 - \epsilon$ for every $X \in \{0,1\}^N$.
   - $R_\epsilon^{\mathrm{XOR,RP}}(\mathrm{MAJORITY}_N)$ for **false-negative one-sided error $\epsilon$**: $\Pr[T(X) = 0] = 1$ whenever $\mathrm{MAJORITY}_N(X) = 0$, and $\Pr[T(X) = 1] \ge 1 - \epsilon$ whenever $\mathrm{MAJORITY}_N(X) = 1$.
   - $R_\epsilon^{\mathrm{XOR,coRP}}(\mathrm{MAJORITY}_N)$ for **false-positive one-sided error $\epsilon$**: $\Pr[T(X) = 1] = 1$ whenever $\mathrm{MAJORITY}_N(X) = 1$, and $\Pr[T(X) = 0] \ge 1 - \epsilon$ whenever $\mathrm{MAJORITY}_N(X) = 0$.
   - $R_\epsilon^{\mathrm{XOR,0}}(\mathrm{MAJORITY}_N)$ for **zero-sided error $\epsilon$**: $\mathcal{T}$ outputs $\mathrm{MAJORITY}_N(X)$ with probability $\ge 1 - \epsilon$ and `"I don't know"` otherwise.
2. **Expected query cost:** $\max_{X \in \{0,1\}^N} \mathbb{E}_{T \sim \mathcal{T}}[\text{queries}(T, X)]$, denoted $\overline{R}_\epsilon^{\mathrm{XOR}}(\mathrm{MAJORITY}_N)$, $\overline{R}_\epsilon^{\mathrm{XOR,RP}}(\mathrm{MAJORITY}_N)$, and $\overline{R}_\epsilon^{\mathrm{XOR,coRP}}(\mathrm{MAJORITY}_N)$ respectively.

### 1.2 Quoted Open Questions (HKM01 §6, `main.tex` L1453–1464)

- **Bullet 3:** *"In this paper, we focused on the exact and zero-sided error settings. The results in the table for two-sided error `XOR` decision trees trivially follow from the classical lower bound (Theorem~\ref{thm:lb:two:clas}) and the upper bound in the zero-sided error setting (Corollary~\ref{cor:GP}). Can we exploit the two-sided error relaxation? How about the one-sided error setting?"*
- **Bullet 4:** *"The $O(\sqrt{N})$ term in the lower bound for the cost of a zero-sided error randomized `XOR` decision tree comes from the average size of the discrepancy of a random input. It seems likely that, if we restrict to balanced inputs, we can improve this lower bound to $\frac{2}{3}N - O(\log N)$. Can we do so?"*

### 1.3 Main Theorems

**Theorem 1 (Two-Sided Error Worst-Case Depth Lower Bound — Resolves Bullet 3, Part 1).**
*For every integer $N \ge 2$ and every $\epsilon \in (0, \tfrac{1}{2})$ with advantage $\gamma := \tfrac{1}{2} - \epsilon > 0$,*
$$R_\epsilon^{\mathrm{XOR}}(\mathrm{MAJORITY}_N) \;\ge\; \frac{2}{3} N - 26\,\gamma^{-2/3} N^{2/3} (\log_2 N)^{2/3}.$$
*In particular, for every constant $\epsilon \in (0, \tfrac{1}{2})$ and for $\epsilon = N^{-2}$ (the HKM01 §6 table),*
$$\frac{2}{3}N - O\!\left(N^{2/3}(\log N)^{2/3}\right) \;\le\; R_\epsilon^{\mathrm{XOR}}(\mathrm{MAJORITY}_N) \;\le\; \frac{2}{3}N + O\!\left(\sqrt{N\log(\epsilon^{-1}\log N)}\right).$$

**Corollary 2 (One-Sided Error Worst-Case Depth Lower Bound — Resolves Bullet 3, Part 2).**
*For every integer $N \ge 2$ and every $\epsilon \in (0, 1)$, both false-negative and false-positive one-sided error randomized `XOR` decision trees satisfy*
$$\min\!\left(R_\epsilon^{\mathrm{XOR,RP}}(\mathrm{MAJORITY}_N),\; R_\epsilon^{\mathrm{XOR,coRP}}(\mathrm{MAJORITY}_N)\right) \;\ge\; \frac{2}{3} N - 26\!\left(\frac{1-\epsilon}{2}\right)^{-2/3} N^{2/3} (\log_2 N)^{2/3}.$$

**Theorem 3 (Exact Threshold in the Expected-Query Model).**
*For every integer $N \ge 2$:*
1. *For every two-sided error $\epsilon \in (0, \tfrac{1}{2})$,*
   $$(1 - 2\epsilon)\frac{2}{3}N - 29\,N^{4/5}(\log_2 N)^{2/5} \;\le\; \overline{R}_\epsilon^{\mathrm{XOR}}(\mathrm{MAJORITY}_N) \;\le\; (1 - 2\epsilon)\!\left(\frac{2}{3}N + 2\log_2 N\right).$$
2. *For every one-sided error $\epsilon \in (0, 1)$ and $\mathrm{type} \in \{\mathrm{RP}, \mathrm{coRP}\}$,*
   $$(1 - \epsilon)\frac{2}{3}N - 29\,N^{4/5}(\log_2 N)^{2/5} \;\le\; \overline{R}_\epsilon^{\mathrm{XOR,type}}(\mathrm{MAJORITY}_N) \;\le\; (1 - \epsilon)\!\left(\frac{2}{3}N + 2\log_2 N\right).$$

---

## 2. Component-Forest State Representation

**Lemma 1 (Component-Forest Representation of `XOR` Decision Trees).**
*Let $T$ be any deterministic `XOR` decision tree on $\{0,1\}^N$. Introduce an auxiliary reference vertex $\mathrm{ref}$ with fixed value $X_{\mathrm{ref}} := 0$, and identify each single-bit query $X_i$ with $X_i \oplus X_{\mathrm{ref}}$. At any node $v$ of $T$, the queries along the root-to-$v$ path define a $\{0,1\}$-edge-labeled graph $G_v$ on vertex set $V = \{0, \dots, N-1\} \cup \{\mathrm{ref}\}$. Suppose $v$ is reachable by at least one input $X \in \{0,1\}^N$. Then:*
1. *Let $C_0$ be the connected component of $G_v$ containing $\mathrm{ref}$, and let $C_1, \dots, C_m$ be the remaining connected components of $G_v$. The values of all bits in $C_0 \setminus \{\mathrm{ref}\}$ are uniquely determined at $v$; let $s_0(v) := \sum_{i \in C_0 \setminus \{\mathrm{ref}\}} (2X_i - 1) \in \mathbb{Z}$ be their signed discrepancy.*
2. *Each component $C_j$ ($1 \le j \le m$) is uniquely partitioned by the $0$/$1$-labeled paths in $G_v$ into two color classes $C_j = A_j \sqcup B_j$ with $|A_j| \ge |B_j|$, so that on every input $X$ reaching $v$, either ($X_i = 1$ for $i \in A_j$, $X_i = 0$ for $i \in B_j$) or ($X_i = 0$ for $i \in A_j$, $X_i = 1$ for $i \in B_j$). Define the component imbalance $\Delta_j := |A_j| - |B_j| \ge 0$, and let $\sigma_j(X) \in \{+1, -1\}$ be $+1$ in the first case and $-1$ in the second.*
3. *The map $X \mapsto (\sigma_1(X), \dots, \sigma_m(X))$ is a bijection from $\{X \in \{0,1\}^N : X \text{ reaches } v\}$ onto $\{\pm 1\}^m$. In particular, under $X \sim \mathrm{Unif}(\{0,1\}^N)$ conditioned on reaching $v$, the signs $\sigma_1, \dots, \sigma_m$ are i.i.d. uniform in $\{\pm 1\}$, and*
   $$D(X) \;=\; s_0(v) + \sum_{j=1}^m \sigma_j \Delta_j.$$
4. *Let $W(v)$ be the multiset of strictly positive imbalances $\Delta_j > 0$ among $C_1, \dots, C_m$, with $p(v) := |W(v)|$, $z(v) := m - p(v)$ the number of zero-imbalance components, and $k(v) := p(v) + \mathbf{1}[s_0(v) \ne 0]$. At any internal node $v$ querying $(u, w)$ (where $w = \mathrm{ref}$ for a single-bit query):*
   - *If $u, w$ lie in the same connected component of $G_v$ (a redundant query), then one child receives all inputs reaching $v$ with identical state $(s_0(v); W(v))$, and the other child is unreachable.*
   - *If $u, w$ lie in distinct components of $G_v$, then under $\mathrm{Unif}(\{0,1\}^N)$ conditioned on reaching $v$, the two children $v_+, v_-$ each have probability $\tfrac{1}{2}$, and the state transitions as:*
     - *Merging $C_i, C_j$ ($i, j \ge 1$): removes $\Delta_i, \Delta_j$ from $W(v)$ (if positive) and inserts $\Delta_i + \Delta_j$ in $v_+$ and $|\Delta_i - \Delta_j|$ in $v_-$ (omitting $0$).*
     - *Merging $C_i$ ($i \ge 1$) with $C_0$: removes $\Delta_i$ from $W(v)$ (if positive) and sets $s_0(v_+) = s_0(v) + \Delta_i$ and $s_0(v_-) = s_0(v) - \Delta_i$ (up to swapping the labels $v_+, v_-$).*

*Proof.* Every edge $(u, w)$ with label $b \in \{0,1\}$ imposes the linear constraint $X_u \oplus X_w = b$ over $\mathbb{F}_2$. Since $v$ is reachable, the system of constraints along the root-to-$v$ path is consistent, so every cycle in $G_v$ has even label-sum. Fixing $X_{\mathrm{ref}} = 0$ uniquely determines $X_i$ for all $i \in C_0$. On each component $C_j$ ($j \ge 1$), choosing the value of a single representative vertex $r_j \in A_j$ uniquely determines all $X_i$ ($i \in C_j$), and the two choices $X_{r_j} \in \{0,1\}$ correspond to $\sigma_j \in \{+1, -1\}$, giving discrepancy $\sigma_j(|A_j| - |B_j|) = \sigma_j \Delta_j$. Because there are no edges between distinct components, the choices of $(\sigma_1, \dots, \sigma_m) \in \{\pm 1\}^m$ are completely independent, proving (1)–(3). For (4), querying $(u, w)$ in distinct components imposes $X_u \oplus X_w = b$, which constrains the relative sign of the two components to one of two opposite orientations; each orientation occurs on exactly half of $\{\pm 1\}^m$, and merges their signed discrepancies into either sum or difference. $\square$

---

## 3. Proof of Theorem 1 and Corollary 2 (Worst-Case Depth Lower Bounds)

### 3.1 Reduction from Odd $N$ to Even $N$

**Lemma 2 (Odd-to-Even Reduction).**
*For every odd integer $N = 2n + 1 \ge 3$ and every error model $\mathcal{M} \in \{\text{two-sided } \epsilon,\; \mathrm{RP}\text{-}\epsilon,\; \mathrm{coRP}\text{-}\epsilon,\; \text{zero-sided } \epsilon\}$, any randomized `XOR` decision tree $\mathcal{T}$ computing $\mathrm{MAJORITY}_{2n+1}$ under model $\mathcal{M}$ induces a randomized `XOR` decision tree $\mathcal{T}'$ computing $\mathrm{MAJORITY}_{2n}$ under the same error model $\mathcal{M}$ with at most the same worst-case depth and at most the same expected query cost on every input.*

*Proof.* Given $Y \in \{0,1\}^{2n}$, form $X = (Y, 1) \in \{0,1\}^{2n+1}$. Then $|X| = |Y| + 1$, so $|X| \ge n + 1 \iff |Y| \ge n$, i.e., $\mathrm{MAJORITY}_{2n+1}(Y, 1) = \mathrm{MAJORITY}_{2n}(Y)$ for all $Y \in \{0,1\}^{2n}$. To simulate any deterministic tree $T$ in the support of $\mathcal{T}$ on $Y$: answer any query $X_{2n}$ with constant $1$ and any query $X_{2n} \oplus X_{2n}$ with constant $0$ (0 queries); answer any query $X_i \oplus X_{2n}$ or $X_{2n} \oplus X_i$ ($i < 2n$) by querying $Y_i$ and negating the answer (1 query); answer all remaining queries (involving only indices $< 2n$) directly on $Y$ (1 query). The resulting distribution $\mathcal{T}'$ has the exact same output distribution on $Y$ as $\mathcal{T}$ on $(Y, 1)$ and makes at most as many queries. $\square$

### 3.2 Two Martingale Concentration Lemmas under $\mathrm{Unif}(\{0,1\}^N)$

We recall **Azuma–Hoeffding's inequality**: if $d \ge 1$ and $X_0 = 0, X_1, \dots, X_d$ is a martingale with respect to a filtration $(\mathcal{F}_s)_{s=0}^d$ such that for each $s \in \{1, \dots, d\}$, there exist $\mathcal{F}_{s-1}$-measurable random variables $a_s \le b_s$ with $X_s - X_{s-1} \in [a_s, b_s]$ almost surely and $b_s - a_s \le c$, then by Hoeffding's Lemma ($\mathbb{E}[e^{\lambda (X_s - X_{s-1})} \mid \mathcal{F}_{s-1}] \le \exp(\lambda^2 c^2 / 8)$ for all $\lambda \in \mathbb{R}$) and Markov's inequality, for every $t > 0$,
$$\Pr[X_d \ge t] \;\le\; \exp\!\left(-\frac{2 t^2}{d c^2}\right) \qquad \text{and} \qquad \Pr[X_d \le -t] \;\le\; \exp\!\left(-\frac{2 t^2}{d c^2}\right).$$

Let $T$ be any deterministic `XOR` decision tree on $\{0,1\}^N$ of depth at most $d$ (with $d \ge 1$). Run $T$ on $X \sim \mathrm{Unif}(\{0,1\}^N)$, producing a random path of nodes $v_0, v_1, \dots, v_\tau$, where $\tau = \tau(X) \le d$ is the depth of the leaf $\ell(X) = v_\tau$ reached by $X$. Extend the process to $s \in \{0, 1, \dots, d\}$ by freezing $v_s := v_\tau$ for $s > \tau$, and let $\mathcal{F}_s$ be the $\sigma$-algebra generated by the first $s$ query outcomes.

**Lemma 3 (Lower Tail on Remaining Positive Components).**
*Suppose $1 \le d \le \tfrac{2}{3}N - \Delta$ with $\Delta > 1$. Then under $X \sim \mathrm{Unif}(\{0,1\}^N)$,*
$$\mathbb{P}_{\mathrm{unif}}\!\left[p(v_\tau) < \frac{\Delta}{2}\right] \;\le\; \exp\!\left(-\frac{2(\Delta - 1)^2}{d}\right).$$

*Proof.* Set $k_s := k(v_s) = p(v_s) + \mathbf{1}[s_0(v_s) \ne 0]$ and $Z_s := k_s + \tfrac{3}{2} (s \wedge \tau)$ for $0 \le s \le d$, so $Z_0 = k_0 = N$. Inspecting every query type in Lemma 1(4) at an active step $s < \tau$:
- *Equal nonzero merge* (merging $C_i, C_j$ with $\Delta_i = \Delta_j > 0$, or merging $C_i$ with $C_0$ when $|s_0| = \Delta_i > 0$): one child has $k_{s+1} = k_s - 1$ and the other (where the two weights cancel to $0$) has $k_{s+1} = k_s - 2$, each with conditional probability $\tfrac{1}{2}$. Thus $Z_{s+1} - Z_s \in \{-\tfrac{1}{2}, +\tfrac{1}{2}\}$ with conditional mean $0$.
- *Unequal nonzero merge* (merging $C_i, C_j$ with $\Delta_i \ne \Delta_j$ and $\Delta_i, \Delta_j > 0$, or merging $C_i$ with $C_0$ when $s_0 \ne 0$, $\Delta_i > 0$, and $|s_0| \ne \Delta_i$): both children have $k_{s+1} = k_s - 1$, so $Z_{s+1} - Z_s = +\tfrac{1}{2}$ deterministically.
- *Merging $C_i$ with $C_0$ when $s_0 = 0$, query touching a zero-imbalance component, or redundant query*: $k_{s+1} = k_s$ deterministically, so $Z_{s+1} - Z_s = +\tfrac{3}{2}$ deterministically.

For $s \ge \tau$, $Z_{s+1} - Z_s = 0$. Define the martingale $M_0 := 0$ and $M_{s+1} - M_s := (Z_{s+1} - Z_s) - \mathbb{E}[Z_{s+1} - Z_s \mid \mathcal{F}_s]$. Since $\mathbb{E}[Z_{s+1} - Z_s \mid \mathcal{F}_s] \ge 0$ at every step, $Z_d - Z_0 \ge M_d$. Moreover, $M_{s+1} - M_s$ is either $0$ or takes values in $[-\tfrac{1}{2}, +\tfrac{1}{2}]$, so $b_s - a_s \le 1$. Since $\tau \le d \le \tfrac{2}{3}N - \Delta$, we have
$$k_\tau \;=\; Z_d - \frac{3}{2}\tau \;\ge\; N + M_d - \frac{3}{2}d \;\ge\; \frac{3}{2}\Delta + M_d.$$
Because $p(v_\tau) \ge k_\tau - 1$, the event $\{p(v_\tau) < \tfrac{\Delta}{2}\}$ implies $k_\tau < \tfrac{\Delta}{2} + 1$, hence $M_d < -(\Delta - 1)$. Azuma–Hoeffding with $c = 1$ gives $\mathbb{P}_{\mathrm{unif}}[M_d \le -(\Delta - 1)] \le \exp(-2(\Delta - 1)^2 / d)$. $\square$

**Lemma 4 (Truncated-Variance Supermartingale Concentration).**
*For any integer $d \ge 1$ and any real $M_0 \ge \tfrac{1}{2}$, define $g(u) := \min(u^2, 4 M_0^2)$ for $u \ge 0$, and*
$$\Phi_{M_0}(v) \;:=\; g(|s_0(v)|) + \sum_{w \in W(v)} g(w).$$
*Then $(\Phi_{M_0}(v_s))_{s=0}^d$ is a supermartingale under $X \sim \mathrm{Unif}(\{0,1\}^N)$ with $\Phi_{M_0}(v_0) = N$, and for every $t > 0$,*
$$\mathbb{P}_{\mathrm{unif}}\!\left[\Phi_{M_0}(v_\tau) \ge N + t\right] \;\le\; \exp\!\left(-\frac{t^2}{8 d M_0^4}\right).$$
*In particular, setting $M_0 := \sqrt{2 N / \Delta}$ (assuming $0 < \Delta < \tfrac{2}{3}N$, so $M_0 > \sqrt{3} > \tfrac{1}{2}$) and $t := N$ yields*
$$\mathbb{P}_{\mathrm{unif}}\!\left[\Phi_{M_0}(v_\tau) \ge 2 N\right] \;\le\; \exp\!\left(-\frac{\Delta^2}{32 d}\right).$$

*Proof.* First we verify that for all reals $a, b \ge 0$:
$$\text{(i)}\quad \frac{1}{2}\bigl(g(a+b) + g(|a-b|)\bigr) \;\le\; g(a) + g(b), \qquad \text{(ii)}\quad 0 \;\le\; g(a+b) - g(|a-b|) \;\le\; 4 M_0^2.$$
Inequality (ii) is immediate because $0 \le |a - b| \le a + b$ and $g$ is nondecreasing with image $[0, 4 M_0^2]$. For (i):
- If $a + b \le 2 M_0$, then $a, b, |a-b|, a+b \le 2 M_0$, so $\tfrac{1}{2}(g(a+b) + g(|a-b|)) = \tfrac{1}{2}((a+b)^2 + (a-b)^2) = a^2 + b^2 = g(a) + g(b)$.
- If $a + b > 2 M_0$ and $\max(a, b) \le 2 M_0$, then $g(a+b) = 4 M_0^2 < (a+b)^2$ and $g(|a-b|) \le (a-b)^2$, so $\tfrac{1}{2}(g(a+b) + g(|a-b|)) < \tfrac{1}{2}((a+b)^2 + (a-b)^2) = a^2 + b^2 = g(a) + g(b)$.
- If $\max(a, b) > 2 M_0$, then $g(a) + g(b) \ge 4 M_0^2 \ge \tfrac{1}{2}(g(a+b) + g(|a-b|))$.

At the root, $s_0(v_0) = 0$ and $W(v_0) = \{1^N\}$, so $\Phi_{M_0}(v_0) = N \min(1, 4 M_0^2) = N$. At any step $s < \tau$:
- On a redundant query, a query touching a zero-imbalance component, or a query merging $C_i$ ($i \ge 1$) with $C_0$ when $s_0(v_s) = 0$ (which replaces $\Delta_i \in W$ by $|s_0'| = \Delta_i$), $\Phi_{M_0}$ is unchanged on both children.
- On a merge of two positive weights $a, b > 0$ (either two components in $W(v_s)$, or $|s_0(v_s)|$ and $\Delta_i \in W(v_s)$), the two equally likely children change $\Phi_{M_0}$ by $g(a+b) - g(a) - g(b)$ and $g(|a-b|) - g(a) - g(b)$ respectively (noting $g(0) = 0$). By (i), $\mathbb{E}[\Phi_{M_0}(v_{s+1}) - \Phi_{M_0}(v_s) \mid \mathcal{F}_s] \le 0$.

Define the martingale $N_0 := 0$ and $N_{s+1} - N_s := (\Phi_{M_0}(v_{s+1}) - \Phi_{M_0}(v_s)) - \mathbb{E}[\Phi_{M_0}(v_{s+1}) - \Phi_{M_0}(v_s) \mid \mathcal{F}_s]$. By the supermartingale property, $\Phi_{M_0}(v_\tau) - N = \Phi_{M_0}(v_d) - \Phi_{M_0}(v_0) \le N_d$. At every step, $N_{s+1} - N_s$ is either $0$ or takes the two symmetric values $\pm \tfrac{1}{2}(g(a+b) - g(|a-b|)) \in [-2 M_0^2, +2 M_0^2]$ by (ii), giving interval width $c = 4 M_0^2$. Azuma–Hoeffding gives
$$\mathbb{P}_{\mathrm{unif}}[\Phi_{M_0}(v_\tau) \ge N + t] \;\le\; \mathbb{P}_{\mathrm{unif}}[N_d \ge t] \;\le\; \exp\!\left(-\frac{2 t^2}{d (4 M_0^2)^2}\right) = \exp\!\left(-\frac{t^2}{8 d M_0^4}\right).$$
Substituting $M_0^4 = 4 N^2 / \Delta^2$ and $t = N$ yields $\exp(-\Delta^2 / (32 d))$. $\square$

### 3.3 Smooth Odd Test Function and Hard Distribution

Let $N = 2n \ge 2$ be even, and let $B, K \ge 1$ be integers. Let $U_1, \dots, U_K \stackrel{\mathrm{i.i.d.}}{\sim} \mathrm{Unif}(\{0, 1, \dots, B - 1\})$, and define $g : \mathbb{Z} \to [0, 1]$ to be the probability mass function of $2 + 2(U_1 + \dots + U_K)$:
$$g(x) \;:=\; \Pr\!\left[2 + 2\sum_{r=1}^K U_r = x\right].$$
Set $L := 1 + K(B - 1)$. Then $g$ is supported on $\{2, 4, \dots, 2L\} \subseteq 2\mathbb{Z}_{>0}$, satisfies $g(x) \ge 0$ and $\sum_{x \in \mathbb{Z}} g(x) = 1$. Define the odd test function
$$h(x) \;:=\; g(x) - g(-x) \in [-1, 1] \qquad (x \in \mathbb{Z}),$$
and define the normalizing constant $Z := \mathbb{E}_{X \sim \mathrm{Unif}(\{0,1\}^N)}[g(D(X))]$.

**Lemma 5 (Elementary Normalization Bound and Hard Distribution).**
*If $N = 2n \ge 2$ is even and $L \le \tfrac{1}{2}\sqrt{N}$, then*
$$Z \;=\; \mathbb{E}_{\mathrm{unif}}[g(D(X))] \;\ge\; \frac{1}{2\sqrt{2 N}}.$$
*Consequently, $\nu(X) := \frac{g(|D(X)|)}{2 Z \cdot 2^N}$ defines a probability distribution on $\{0,1\}^N$ assigning total mass $\tfrac{1}{2}$ to $\{X : D(X) > 0\} \subseteq \mathrm{MAJORITY}_N^{-1}(1)$ and total mass $\tfrac{1}{2}$ to $\{X : D(X) < 0\} \subseteq \mathrm{MAJORITY}_N^{-1}(0)$. For any deterministic `XOR` decision tree $T : \{0,1\}^N \to \{0, 1\}$ with leaf set $\mathcal{L}(T)$, letting $\tilde{T}(\ell) := 2 T(\ell) - 1 \in \{-1, +1\}$ and $p_{\mathrm{unif}}(\ell) := \mathbb{P}_{\mathrm{unif}}[X \text{ reaches } \ell]$,*
$$\frac{1}{2} - \mathrm{err}_\nu(T) \;=\; \frac{1}{4 Z} \sum_{\ell \in \mathcal{L}(T)} p_{\mathrm{unif}}(\ell)\,\tilde{T}(\ell)\,\mathbb{E}_{\mathrm{unif}}[h(D(X)) \mid \ell] \;\le\; \frac{\sqrt{N}}{\sqrt{2}} \sum_{\ell \in \mathcal{L}(T)} p_{\mathrm{unif}}(\ell)\,\Bigl|\mathbb{E}_{\mathrm{unif}}[h(D(X)) \mid \ell]\Bigr|.$$

*Proof.* First, let $a_n := \binom{2n}{n} 2^{-2n}$. Then $a_1^2 = \tfrac{1}{4}$, and for all $n \ge 1$,
$$\frac{a_{n+1}^2}{a_n^2} = \left(\frac{2n+1}{2n+2}\right)^2 = \frac{4n^2 + 4n + 1}{4n^2 + 8n + 4} > \frac{4n^2 + 4n}{4n^2 + 8n + 4} = \frac{n}{n+1}.$$
By induction on $n$, $a_n^2 \ge \tfrac{1}{4n} = \tfrac{1}{2N}$, so $\binom{2n}{n} 2^{-2n} \ge \tfrac{1}{\sqrt{2N}}$. Second, for every integer $k \in \{1, \dots, L\}$ (noting $k \le L \le \tfrac{1}{2}\sqrt{N} \le n$), Bernoulli's product inequality ($\prod_{j=1}^k (1 - x_j) \ge 1 - \sum_{j=1}^k x_j$ for $x_j \in [0, 1]$) gives
$$\frac{\binom{2n}{n+k}}{\binom{2n}{n}} = \prod_{j=1}^k \frac{n - j + 1}{n + j} = \prod_{j=1}^k \left(1 - \frac{2j - 1}{n + j}\right) \ge 1 - \sum_{j=1}^k \frac{2j - 1}{n} = 1 - \frac{k^2}{n} = 1 - \frac{2 k^2}{N} \ge 1 - \frac{2(N/4)}{N} = \frac{1}{2}.$$
Hence for every $x = 2k \in \{2, 4, \dots, 2L\}$, $\mathbb{P}_{\mathrm{unif}}[D(X) = x] = \binom{2n}{n+k} 2^{-2n} \ge \tfrac{1}{2\sqrt{2N}}$. Since $\sum_{x} g(x) = 1$, it follows that $Z \ge \tfrac{1}{2\sqrt{2N}}$, and $1/(4Z) \le \sqrt{N}/\sqrt{2}$.

By symmetry of $\mathrm{Unif}(\{0,1\}^N)$ under bit complementation ($D(\overline{X}) = -D(X)$), $\mathbb{E}_{\mathrm{unif}}[g(-D(X))] = Z$, so $\nu$ puts mass $\tfrac{1}{2}$ on $D(X) > 0$ and $\tfrac{1}{2}$ on $D(X) < 0$. Finally, for any $X$ with $D(X) \ne 0$, $\mathbf{1}[T(X) = \mathrm{MAJORITY}_N(X)] = \tfrac{1}{2}(1 + \tilde{T}(X)\operatorname{sgn}(D(X)))$, so
$$\frac{1}{2} - \mathrm{err}_\nu(T) = \frac{1}{2} \mathbb{E}_{X \sim \nu}\bigl[\tilde{T}(X)\operatorname{sgn}(D(X))\bigr] = \frac{1}{4 Z} \mathbb{E}_{X \sim \mathrm{Unif}}\bigl[\tilde{T}(X)\,g(|D(X)|)\operatorname{sgn}(D(X))\bigr] = \frac{1}{4 Z} \mathbb{E}_{X \sim \mathrm{Unif}}\bigl[\tilde{T}(X)\,h(D(X))\bigr].$$
Conditioning on the leaf $\ell(X)$ and applying the triangle inequality completes the proof. $\square$

### 3.4 Fourier Advantage Bound on Good Leaves

**Lemma 6 (Fourier Bound on Good Leaves).**
*Let $N = 2n$ be even, $0 < \Delta < \tfrac{2}{3}N$, $M_0 := \sqrt{2N/\Delta}$, $M := 2 M_0 = \sqrt{8N/\Delta}$, $B := \lceil 2 M \rceil$, $K := \lceil 2 \log_2 N \rceil$, and $L := 1 + K(B - 1)$. Call a leaf $\ell \in \mathcal{L}(T)$ **good** if $p(\ell) \ge \tfrac{\Delta}{2}$ and $\Phi_{M_0}(\ell) < 2 N$. Then for every good leaf $\ell$,*
$$\Bigl|\mathbb{E}_{\mathrm{unif}}[h(D(X)) \mid \ell]\Bigr| \;\le\; \frac{16(L + 1)}{\pi \Delta} + \frac{2}{N^2}.$$

*Proof.* Define the discrete Fourier transform $\hat{g}(\theta) := \sum_{x \in \mathbb{Z}} g(x) e^{-i x \theta}$. Since $g$ is the distribution of $2 + 2(U_1 + \dots + U_K)$ with $U_r \stackrel{\mathrm{i.i.d.}}{\sim} \mathrm{Unif}(\{0, \dots, B-1\})$,
$$\hat{g}(\theta) = e^{-2i\theta} \left(\frac{1}{B} \sum_{u=0}^{B-1} e^{-2iu\theta}\right)^K = e^{-2i\theta} \left(e^{-i(B-1)\theta} \frac{\sin(B\theta)}{B\sin\theta}\right)^K = e^{-i(L+1)\theta} \left(\frac{\sin(B\theta)}{B\sin\theta}\right)^K,$$
where the ratio $\frac{\sin(B\theta)}{B\sin\theta}$ is understood by continuity as $1$ at $\theta = 0$. Therefore,
$$\hat{h}(\theta) := \sum_{x \in \mathbb{Z}} h(x) e^{-i x \theta} = \hat{g}(\theta) - \hat{g}(-\theta) = -2 i \sin\bigl((L+1)\theta\bigr) \left(\frac{\sin(B\theta)}{B\sin\theta}\right)^K.$$
For every even integer $y \in 2\mathbb{Z}$, since $h$ is supported on $2\mathbb{Z}$ and $\tfrac{1}{\pi}\int_{-\pi/2}^{\pi/2} e^{i(y-x)\theta}\,d\theta = \mathbf{1}[y = x]$ for all $x, y \in 2\mathbb{Z}$,
$$h(y) = \frac{1}{\pi} \int_{-\pi/2}^{\pi/2} \hat{h}(\theta)\, e^{i y \theta}\, d\theta.$$
Because $N$ is even, $D(X) = s_0(\ell) + \sum_{j=1}^{p(\ell)} \sigma_j \Delta_j$ is even for every $X$ reaching $\ell$. Taking expectation over $\sigma_1, \dots, \sigma_{p(\ell)} \stackrel{\mathrm{i.i.d.}}{\sim} \mathrm{Unif}(\{\pm 1\})$ (Lemma 1(3)) and applying Fubini's theorem yields
$$\mathbb{E}_{\mathrm{unif}}[h(D(X)) \mid \ell] = \frac{1}{\pi} \int_{-\pi/2}^{\pi/2} \hat{h}(\theta)\, e^{i s_0(\ell) \theta} \prod_{j=1}^{p(\ell)} \cos(\Delta_j \theta)\, d\theta,$$
hence
$$\Bigl|\mathbb{E}_{\mathrm{unif}}[h(D(X)) \mid \ell]\Bigr| \;\le\; \frac{1}{\pi} \int_{-\pi/2}^{\pi/2} |\hat{h}(\theta)| \prod_{j=1}^{p(\ell)} |\cos(\Delta_j \theta)|\, d\theta.$$

Now suppose $\ell$ is good: $p(\ell) \ge \tfrac{\Delta}{2}$ and $\Phi_{M_0}(\ell) < 2 N$. Every weight $\Delta_j > M = 2 M_0$ contributes $g(\Delta_j) = 4 M_0^2$ to $\Phi_{M_0}(\ell)$, so the number of indices $j$ with $\Delta_j > M$ is strictly less than
$$\frac{2 N}{4 M_0^2} = \frac{N}{2(2N/\Delta)} = \frac{\Delta}{4}.$$
Hence at least $p(\ell) - \tfrac{\Delta}{4} \ge \tfrac{\Delta}{4}$ weights satisfy $1 \le \Delta_j \le M$. Split the integral over $[-\tfrac{\pi}{2}, \tfrac{\pi}{2}]$ into two regions:

- **Region A ($|\theta| \le \tfrac{\pi}{2M}$):** For every $u \in [0, \tfrac{\pi}{2})$, $\frac{d}{du}(\ln\cos u + \tfrac{u^2}{2}) = u - \tan u \le 0$, so $0 \le \cos u \le e^{-u^2/2}$ on $[-\tfrac{\pi}{2}, \tfrac{\pi}{2}]$. For each of the at least $\tfrac{\Delta}{4}$ indices $j$ with $1 \le \Delta_j \le M$, we have $|\Delta_j \theta| \le \tfrac{\pi}{2}$, whence $|\cos(\Delta_j \theta)| \le e^{-\Delta_j^2 \theta^2 / 2} \le e^{-\theta^2 / 2}$. Bounding all other factors $|\cos(\Delta_j \theta)| \le 1$ gives $\prod_{j=1}^{p(\ell)} |\cos(\Delta_j \theta)| \le e^{-\Delta \theta^2 / 8}$. Since $|\frac{\sin(B\theta)}{B\sin\theta}| = |\frac{1}{B}\sum_{u=0}^{B-1} e^{-2iu\theta}| \le 1$ and $|\sin((L+1)\theta)| \le (L+1)|\theta|$, we have $|\hat{h}(\theta)| \le 2(L+1)|\theta|$, and thus
  $$\frac{1}{\pi} \int_{-\pi/(2M)}^{\pi/(2M)} |\hat{h}(\theta)| \prod_{j=1}^{p(\ell)} |\cos(\Delta_j \theta)|\, d\theta \;\le\; \frac{4(L+1)}{\pi} \int_0^\infty \theta\, e^{-\Delta \theta^2 / 8}\, d\theta \;=\; \frac{16(L+1)}{\pi \Delta}.$$

- **Region B ($\tfrac{\pi}{2M} \le |\theta| \le \tfrac{\pi}{2}$):** By concavity of $\sin$ on $[0, \tfrac{\pi}{2}]$, $|\sin\theta| \ge \tfrac{2}{\pi}|\theta|$ on $[-\tfrac{\pi}{2}, \tfrac{\pi}{2}]$. Together with $|\sin((L+1)\theta)| \le 1$ and $|\sin(B\theta)| \le 1$, this implies
  $$|\hat{h}(\theta)| \;\le\; 2 \left(\frac{\pi}{2 B |\theta|}\right)^K \;\le\; 2 \left(\frac{M}{B}\right)^K \;\le\; 2 \cdot 2^{-K} \;\le\; \frac{2}{N^2},$$
  since $B = \lceil 2M \rceil \ge 2M$ and $K = \lceil 2 \log_2 N \rceil \ge 2 \log_2 N$. Because the integration region has measure at most $\pi$ and $\prod |\cos(\Delta_j \theta)| \le 1$, Region B contributes at most $\tfrac{2}{N^2}$.

Summing Regions A and B proves Lemma 6. $\square$

### 3.5 Completion of the Proof of Theorem 1 and Corollary 2

*Proof of Theorem 1.* First suppose $N = 2n \ge 2$ is even, and set
$$\Delta \;:=\; 25\,\gamma^{-2/3} N^{2/3} (\log_2 N)^{2/3}.$$
We will prove $R_{1/2 - \gamma}^{\mathrm{XOR}}(\mathrm{MAJORITY}_N) > \tfrac{2}{3}N - \Delta$. If $\Delta \ge \tfrac{2}{3}N$, the claim holds trivially because any randomized `XOR` decision tree achieving two-sided error $\epsilon < \tfrac{1}{2}$ on the nonconstant function $\mathrm{MAJORITY}_N$ ($N \ge 2$) cannot be supported solely on constant (depth-$0$) trees (otherwise it errs with probability at least $\tfrac{1}{2}$ on $0^N$ or $1^N$), and hence has worst-case depth at least $1 > 0 \ge \tfrac{2}{3}N - \Delta$. Assume therefore that $\Delta < \tfrac{2}{3}N$.

We verify the elementary parameter inequalities implied by $\Delta < \tfrac{2}{3}N$ and $\gamma \in (0, \tfrac{1}{2}]$:
1. Since $\gamma \le \tfrac{1}{2}$ and $2^2 = 4 > \tfrac{27}{8} = (\tfrac{3}{2})^3$, we have $\gamma^{-2/3} \ge 2^{2/3} > \tfrac{3}{2}$, so $\tfrac{2}{3}N > \Delta > \tfrac{75}{2} N^{2/3} (\log_2 N)^{2/3}$. Thus $N^{1/3} > \tfrac{225}{4} (\log_2 N)^{2/3} > 56 (\log_2 N)^{2/3}$, i.e., $N > 56^3 (\log_2 N)^2 = 175{,}616\,(\log_2 N)^2$. Bootstrapping from $\log_2 N \ge 1$: $N > 175{,}616 > 2^{17} \implies \log_2 N > 17 \implies N > 175{,}616 \cdot 17^2 = 50{,}753{,}024 > 2^{25} \implies \log_2 N > 25 \implies N > 175{,}616 \cdot 25^2 = 109{,}760{,}000 > 10^8 > 2^{26}$, so $N > 10^8$ and $\log_2 N > 26$.
2. From $\Delta < \tfrac{2}{3}N$, we obtain $\gamma > (\tfrac{75}{2})^{3/2} N^{-1/2} \log_2 N > 200 N^{-1/2} \log_2 N > N^{-1/2}$ (since $(\tfrac{75}{2})^3 = \tfrac{421875}{8} > 40{,}000 = 200^2$).
3. With $M_0 = \sqrt{2N/\Delta}$, $M = 2 M_0$, $B = \lceil 2M \rceil$, $K = \lceil 2\log_2 N \rceil$, and $L = 1 + K(B-1)$: since $\Delta < \tfrac{2}{3}N$, $M_0 > \sqrt{3} > 1$ and $M > 2\sqrt{3} > 3$, so $B < 2M + 1 < \tfrac{7}{3}M$. Since $\log_2 N > 26$, $K \ge 53 > 2$ and $K < 2\log_2 N + 1 < \tfrac{21}{10}\log_2 N$. Therefore
   $$L + 1 = K B - (K - 2) < K B < \frac{49}{10} M \log_2 N < 5 \sqrt{\frac{8 N}{\Delta}}\,\log_2 N.$$
4. Using $\Delta > 37 N^{2/3} (\log_2 N)^{2/3}$ and the fact that $(\log_2 x)^2 / x$ is decreasing for $x \ge 8$ (its derivative is $\frac{\log_2 x}{x^2}(\frac{2}{\ln 2} - \log_2 x) < 0$ for $\log_2 x > 3$):
   $$\frac{L}{\sqrt{N}} < 5\sqrt{\frac{8}{37}}\left(\frac{(\log_2 N)^2}{N}\right)^{1/3} < 3\left(\frac{26^2}{2^{26}}\right)^{1/3} = 3\left(\frac{676}{67{,}108{,}864}\right)^{1/3} < \frac{1}{2},$$
   so $L < \tfrac{1}{2}\sqrt{N}$ and Lemma 5 applies.

Now let $T$ be any deterministic `XOR` decision tree of depth $d \le \tfrac{2}{3}N - \Delta$. If $d = 0$, then $T$ is constant, so $\mathrm{err}_\nu(T) = \tfrac{1}{2} > \epsilon$ immediately because $\nu$ assigns mass $\tfrac{1}{2}$ to each of $\mathrm{MAJORITY}_N^{-1}(1)$ and $\mathrm{MAJORITY}_N^{-1}(0)$. Assume therefore that $d \ge 1$. Partition $\mathcal{L}(T)$ into good leaves and bad leaves. On good leaves, apply Lemma 6; on bad leaves, use $|\mathbb{E}_{\mathrm{unif}}[h(D(X)) \mid \ell]| \le \|h\|_\infty \le 1$ together with the union bound from Lemmas 3 and 4. By Lemma 5,
$$\frac{1}{2} - \mathrm{err}_\nu(T) \;\le\; \frac{\sqrt{N}}{\sqrt{2}} \left[\frac{16(L + 1)}{\pi \Delta} + \frac{2}{N^2} + \exp\!\left(-\frac{2(\Delta - 1)^2}{d}\right) + \exp\!\left(-\frac{\Delta^2}{32 d}\right)\right].$$
We bound the four terms on the right-hand side:
- **Term 1:** Using $L + 1 < 5\sqrt{8N/\Delta}\,\log_2 N$, $\Delta = 25 \gamma^{-2/3} N^{2/3}(\log_2 N)^{2/3}$, and $\pi > 3$,
  $$\frac{\sqrt{N}}{\sqrt{2}} \cdot \frac{16(L+1)}{\pi \Delta} < \frac{160}{\pi} \cdot \frac{N \log_2 N}{\Delta^{3/2}} = \frac{160}{125\pi}\,\gamma < \frac{32}{75}\,\gamma < 0.43\,\gamma.$$
- **Term 2:** Using $N > 10^8$ and $\gamma > N^{-1/2}$,
  $$\frac{\sqrt{N}}{\sqrt{2}} \cdot \frac{2}{N^2} = \frac{\sqrt{2}}{N^{3/2}} < \frac{2}{N}\,\gamma < 0.01\,\gamma.$$
- **Terms 3 and 4:** Since $d \le \tfrac{2}{3}N$ and $\Delta > 37 N^{2/3} (\log_2 N)^{2/3} > 10^6$, we have $\Delta - 1 > \tfrac{1}{2}\Delta$, so
  $$\min\!\left(\frac{2(\Delta - 1)^2}{d},\; \frac{\Delta^2}{32 d}\right) \;\ge\; \frac{3 \Delta^2}{64 N} \;>\; \frac{3 \cdot 37^2}{64} N^{1/3} (\log_2 N)^{4/3} \;>\; 64 N^{1/3}.$$
  For all $x \ge 10^8$, $x^{1/3} > 3 \ln x$ (at $x = 10^8$, $x^{1/3} > 464 > 56 > 3 \ln(10^8)$, and $\frac{d}{dx}(x^{1/3} - 3\ln x) = \frac{x^{1/3} - 9}{3x} > 0$ for $x > 729$). Hence both exponentials are at most $e^{-3\ln N} = N^{-3}$, and Terms 3 + 4 contribute at most $\sqrt{2} N^{-5/2} < 0.01\,\gamma$.

Adding all four bounds gives $\tfrac{1}{2} - \mathrm{err}_\nu(T) < 0.45\,\gamma < \gamma = \tfrac{1}{2} - \epsilon$, so $\mathrm{err}_\nu(T) > \epsilon$ for **every** deterministic `XOR` decision tree $T$ of depth at most $\tfrac{2}{3}N - \Delta$. By Yao's minimax principle (averaging over $T \sim \mathcal{T}$), every randomized `XOR` decision tree computing $\mathrm{MAJORITY}_N$ with two-sided error at most $\epsilon$ has worst-case depth strictly greater than $\tfrac{2}{3}N - 25 \gamma^{-2/3} N^{2/3} (\log_2 N)^{2/3}$.

Finally, if $N \ge 3$ is odd, Lemma 2 gives
$$R_\epsilon^{\mathrm{XOR}}(\mathrm{MAJORITY}_N) \;\ge\; R_\epsilon^{\mathrm{XOR}}(\mathrm{MAJORITY}_{N-1}) \;\ge\; \frac{2}{3}(N - 1) - 25\gamma^{-2/3}(N-1)^{2/3}(\log_2(N-1))^{2/3}.$$
Since $\gamma^{-2/3} N^{2/3} (\log_2 N)^{2/3} \ge 2^{2/3} \cdot 3^{2/3} \cdot 1 > 3 > \tfrac{2}{3}$ for all $N \ge 3$ and $\gamma \le \tfrac{1}{2}$, absorbing $-\tfrac{2}{3}$ into the constant gives $R_\epsilon^{\mathrm{XOR}}(\mathrm{MAJORITY}_N) \ge \tfrac{2}{3}N - 26 \gamma^{-2/3} N^{2/3} (\log_2 N)^{2/3}$ for all integers $N \ge 2$. $\square$

*Proof of Corollary 2.* By Lemma 2, it suffices to consider even $N \ge 2$ (and absorb $-\tfrac{2}{3}$ into $25 \to 26$ for odd $N$). Let $\mathcal{T}$ be a randomized `XOR` decision tree computing $\mathrm{MAJORITY}_N$ with one-sided error at most $\epsilon \in (0, 1)$ (either $\mathrm{RP}$-type or $\mathrm{coRP}$-type) and worst-case depth $d$. Because the hard distribution $\nu$ of Lemma 5 places mass exactly $\tfrac{1}{2}$ on $\mathrm{MAJORITY}_N^{-1}(1)$ and $\tfrac{1}{2}$ on $\mathrm{MAJORITY}_N^{-1}(0)$,
$$\mathbb{E}_{T \sim \mathcal{T}}[\mathrm{err}_\nu(T)] \;=\; \frac{1}{2}\mathbb{E}_{X \sim \nu_+}[\Pr[\mathcal{T}(X) \ne 1]] + \frac{1}{2}\mathbb{E}_{X \sim \nu_-}[\Pr[\mathcal{T}(X) \ne 0]] \;\le\; \frac{\epsilon}{2} = \frac{1}{2} - \frac{1 - \epsilon}{2}.$$
Hence some deterministic tree $T$ in the support of $\mathcal{T}$ has depth $\le d$ and $\mathrm{err}_\nu(T) \le \tfrac{1}{2} - \tfrac{1-\epsilon}{2}$. Applying the deterministic bound in the proof of Theorem 1 with $\gamma := \tfrac{1-\epsilon}{2} \in (0, \tfrac{1}{2}]$ yields $d > \tfrac{2}{3}N - 25(\tfrac{1-\epsilon}{2})^{-2/3} N^{2/3} (\log_2 N)^{2/3}$ for even $N$, and $\ge \tfrac{2}{3}N - 26(\tfrac{1-\epsilon}{2})^{-2/3} N^{2/3} (\log_2 N)^{2/3}$ for all $N \ge 2$. $\square$

---

## 4. Proof of Theorem 3 (Sharp Expected-Query Complexity)

*Proof of Theorem 3.*

**Upper bounds.** By HKM01 (`main.tex` L181–183 for expected *queries*, and L1143–1148 for expected *comparisons*, with $\log = \log_2$ as in L252/L1114), the exact randomized greedy-pairing `XOR` decision tree $\mathcal{T}_{\mathrm{GP}}$ computes $\mathrm{MAJORITY}_N$ with zero error using at most $\tfrac{2}{3}N + 2\log_2 N$ expected queries on every $N$-bit input $X$.
- *Two-sided error $\epsilon \in (0, \tfrac{1}{2})$:* With probability $2\epsilon$, make $0$ queries and output a uniform random bit (error $\tfrac{1}{2}$); with probability $1 - 2\epsilon$, run $\mathcal{T}_{\mathrm{GP}}$ (error $0$). Total error is at most $2\epsilon \cdot \tfrac{1}{2} = \epsilon$, and expected cost on every input is at most $(1 - 2\epsilon)(\tfrac{2}{3}N + 2\log_2 N)$.
- *One-sided error $\epsilon \in (0, 1)$:* For $\mathrm{RP}$-type (resp. $\mathrm{coRP}$-type), with probability $\epsilon$ make $0$ queries and output $0$ (resp. $1$); with probability $1 - \epsilon$, run $\mathcal{T}_{\mathrm{GP}}$. The algorithm never errs on $0$-inputs (resp. $1$-inputs), errs with probability at most $\epsilon$ on $1$-inputs (resp. $0$-inputs), and has expected cost at most $(1 - \epsilon)(\tfrac{2}{3}N + 2\log_2 N)$ on every input.

**Lower bounds.** Set $\delta := N^{-1/5} (\log_2 N)^{2/5}$. Note that for all $N \ge 2$, $N^{4/5}(\log_2 N)^{2/5} \ge 1$ and $26\,\delta^{-2/3} N^{2/3} (\log_2 N)^{2/3} = 26\,N^{4/5}(\log_2 N)^{2/5}$.
1. *Two-sided error $\epsilon \in (0, \tfrac{1}{2})$:* Let $\mathcal{T}$ have two-sided error $\le \epsilon$ and expected query cost $\le E$ on every $X \in \{0,1\}^N$. If $\delta \ge \tfrac{1}{2} - \epsilon$, then $(1 - 2\epsilon)\tfrac{2}{3}N \le \tfrac{4}{3}\delta N = \tfrac{4}{3} N^{4/5}(\log_2 N)^{2/5}$, so the lower bound is non-positive and holds trivially. Assume $\delta < \tfrac{1}{2} - \epsilon$ and set $d := \lceil \tfrac{2}{3}N - 26\,N^{4/5}(\log_2 N)^{2/5} \rceil - 1$, so $d < \tfrac{2}{3}N - 26\,N^{4/5}(\log_2 N)^{2/5}$ strictly and $d \ge \tfrac{2}{3}N - 26\,N^{4/5}(\log_2 N)^{2/5} - 1$. If $d < 1$, then $\tfrac{2}{3}N \le 26\,N^{4/5}(\log_2 N)^{2/5} + 1 \le 27\,N^{4/5}(\log_2 N)^{2/5}$, so again the bound is non-positive and holds trivially. For $d \ge 1$, define the truncated randomized `XOR` decision tree $\mathcal{T}_d$ of worst-case depth $\le d$: run $\mathcal{T}$, and whenever it attempts a $(d+1)$-st query, abort and output a fresh uniform random bit. On any input $X$, let $A_X$ be the event that $\mathcal{T}$ makes more than $d$ queries; by Markov's inequality, $\Pr[A_X] \le E / d$. Hence
   $$\Pr[\mathcal{T}_d(X) \ne \mathrm{MAJORITY}_N(X)] = \Pr[\neg A_X \wedge \mathcal{T}(X) \ne \mathrm{MAJORITY}_N(X)] + \frac{1}{2}\Pr[A_X] \;\le\; \epsilon + \frac{E}{2d}.$$
   Since $d < \tfrac{2}{3}N - 26\,\delta^{-2/3} N^{2/3}(\log_2 N)^{2/3} \le R_{1/2 - \delta}^{\mathrm{XOR}}(\mathrm{MAJORITY}_N)$ by Theorem 1 (with advantage $\delta$), some input $X$ has error strictly greater than $\tfrac{1}{2} - \delta$, so $\epsilon + \frac{E}{2d} > \tfrac{1}{2} - \delta$, i.e., $E > (1 - 2\epsilon - 2\delta) d$. Since $0 < 1 - 2\epsilon - 2\delta < 1$ and $d \ge \tfrac{2}{3}N - 26 N^{4/5}(\log_2 N)^{2/5} - 1$,
   $$E \;>\; (1 - 2\epsilon)\frac{2}{3}N - \frac{4}{3}\delta N - 26\,N^{4/5}(\log_2 N)^{2/5} - 1 \;\ge\; (1 - 2\epsilon)\frac{2}{3}N - 29\,N^{4/5}(\log_2 N)^{2/5}.$$
2. *One-sided error $\epsilon \in (0, 1)$:* Consider $\mathrm{RP}$-type (the $\mathrm{coRP}$-type argument is symmetric, aborting to output $1$). If $2\delta \ge 1 - \epsilon$ or $d := \lceil \tfrac{2}{3}N - 26\,N^{4/5}(\log_2 N)^{2/5} \rceil - 1 < 1$, the lower bound is non-positive and trivial. Otherwise, define $\mathcal{T}_d$ by aborting at depth $d$ and outputting $0$. Then $\mathcal{T}_d$ still never errs on $0$-inputs, and on every $1$-input $X$ its error is at most $\epsilon + \Pr[A_X] \le \epsilon + \frac{E}{d}$. Since $d < \tfrac{2}{3}N - 26\,\delta^{-2/3} N^{2/3}(\log_2 N)^{2/3} \le R_{1 - 2\delta}^{\mathrm{XOR,RP}}(\mathrm{MAJORITY}_N)$ by Corollary 2 (at error $1 - 2\delta$, so $\frac{1 - (1 - 2\delta)}{2} = \delta$), we must have $\epsilon + \frac{E}{d} > 1 - 2\delta$, hence
   $$E \;>\; (1 - \epsilon - 2\delta) d \;\ge\; (1 - \epsilon)\frac{2}{3}N - 29\,N^{4/5}(\log_2 N)^{2/5}. \qquad \square$$

---

## 5. Partial Progress, Exact Reductions, and Obstructions for Bullet 4 (Balanced Inputs)

We now analyze HKM01 §6 Bullet 4: whether restricting to balanced inputs improves the zero-sided error lower bound $\tfrac{2}{3}N - \epsilon N - O(\sqrt{N})$ to $\tfrac{2}{3}N - \epsilon N - O(\log N)$. By HKM01's reduction (`main.tex` L1341–1347, converting a zero-sided error $\epsilon$ tree of cost $C$ to an exact randomized `XOR` decision tree of expected cost $\le C + \epsilon N$ on every input) and Lemma 2 (reducing odd $N$ to even $N - 1$), Bullet 4 reduces to lower-bounding the average cost $C_{\mathrm{bal}}(T) := \mathbb{E}_{X \sim \mathrm{Unif}(\mathrm{Bal}_N)}[\text{depth}_T(X)]$ of any exact deterministic `XOR` decision tree $T$ computing $\mathrm{MAJORITY}_N$ over balanced inputs $\mathrm{Bal}_N := \{X \in \{0,1\}^N : D(X) = 0\}$ for even $N = 2n$.

### 5.1 Exact Reduction to the Pure Pairwise Weight-Merging Game

For any finite multiset $W = \{w_1, \dots, w_k\}$ of positive integers, define
$$B(W) := \left|\left\{\sigma \in \{\pm 1\}^k : \sum_{i=1}^k \sigma_i w_i = 0\right\}\right|,$$
and define $F(W)$ recursively by $F(\emptyset) := 0$, $F(W) := 0$ whenever $B(W) = 0$, and for $W \ne \emptyset$ with $B(W) > 0$,
$$F(W) \;:=\; B(W) + \min_{1 \le i < j \le k} \Bigl(F(W_{ij}^+) + \alpha_{ij} F(W_{ij}^-)\Bigr),$$
where $W_{ij}^+ = (W \setminus \{w_i, w_j\}) \cup \{w_i + w_j\}$, $W_{ij}^- = (W \setminus \{w_i, w_j\}) \cup \{|w_i - w_j|\}$ (omitting $0$ when $w_i = w_j$), and $\alpha_{ij} = 2$ if $w_i = w_j$ and $\alpha_{ij} = 1$ if $w_i \ne w_j$. Equivalently, setting $C(W) := |W|\,B(W) - F(W)$ (the maximum total number of zero-sum connected components summed over $\sigma \in \mathcal{B}(W)$), the recurrence simplifies to $C(\emptyset) = 0$, $C(W) = 0$ if $B(W) = 0$, and
$$C(W) \;=\; \max_{1 \le i < j \le k} \begin{cases} C(W_{ij}^+) + C(W_{ij}^-) & \text{if } w_i \ne w_j, \\ 2 B(W \setminus \{w_i, w_i\}) + C(W_{ii}^+) + 2 C(W \setminus \{w_i, w_i\}) & \text{if } w_i = w_j. \end{cases}$$

**Theorem 4 (Exact Reduction of Bullet 4 — Weak-to-Strong and Single-Bit+Pairwise-XOR to Pure Pairwise).**
*For every even $N = 2n \ge 2$ and every deterministic exact `XOR` decision tree $T$ (allowing both single-bit queries $X_i$ and pairwise `XOR` queries $X_i \oplus X_j$, distinct from arbitrary-arity `PARITY` decision trees) computing weak $\mathrm{MAJORITY}_N$,*
$$C_{\mathrm{bal}}(T) \;\ge\; \frac{F(\{1^N\})}{\binom{N}{N/2}} - \log_2\!\left(\frac{2^N}{\binom{N}{N/2}}\right) \;=\; \frac{F(\{1^N\})}{\binom{N}{N/2}} - \frac{1}{2}\log_2\!\left(\frac{\pi N}{2}\right) - o(1).$$
*Moreover, for tie-certifying `XOR` decision trees (where every leaf containing a balanced input contains only balanced inputs), single-bit queries yield zero reduction in balanced-input cost: $\min_{T' \text{ tie-cert.}} C_{\mathrm{bal}}(T') = F(\{1^N\}) / \binom{N}{N/2}$ identically.*

*Proof.* Without loss of generality, $T$ makes no redundant queries, so at every leaf $\ell$ of depth $d(\ell)$, Lemma 1 gives $z(\ell) + p(\ell) = m(\ell) = N - d(\ell)$. Let $\ell$ be any leaf containing at least one balanced input $X \in \mathrm{Bal}_N$ ($D(X) = 0$). Since $\mathrm{MAJORITY}_N(X) = 1$, every $Y$ reaching $\ell$ must satisfy $D(Y) \ge 0$, hence $\min_{Y \in \ell} D(Y) = s_0(\ell) - \sum_{j=1}^{p(\ell)} \Delta_j(\ell) \ge 0$. On the other hand, $0 = D(X) = s_0(\ell) + \sum_{j=1}^{p(\ell)} \sigma_j(X)\Delta_j(\ell) \ge s_0(\ell) - \sum_{j=1}^{p(\ell)} \Delta_j(\ell) \ge 0$. Thus equality holds: $s_0(\ell) = \sum_{j=1}^{p(\ell)} \Delta_j(\ell)$, and an input $Y$ reaching $\ell$ is balanced if and only if $\sigma_j(Y) = -1$ for every $j \in \{1, \dots, p(\ell)\}$ (while the $z(\ell)$ zero-imbalance components have arbitrary signs). Therefore, the number of balanced inputs in $\ell$ is exactly
$$B(\ell) \;=\; 2^{z(\ell)} \;=\; 2^{N - d(\ell) - p(\ell)}.$$
Define probability distributions $\mu(\ell) := B(\ell)/\binom{N}{N/2}$ (on balanced-containing leaves) and $\nu_{\mathrm{leaf}}(\ell) := 2^{-d(\ell)}$ (on all leaves, summing to $1$ by Kraft's equality). Non-negativity of KL divergence gives
$$0 \;\le\; D_{\mathrm{KL}}(\mu \,\|\, \nu_{\mathrm{leaf}}) = \sum_{\ell: B(\ell)>0} \mu(\ell) \log_2 \frac{2^{N - d(\ell) - p(\ell)}/\binom{N}{N/2}}{2^{-d(\ell)}} = \log_2\!\left(\frac{2^N}{\binom{N}{N/2}}\right) - \mathbb{E}_{\mathrm{bal}}[p(\ell)],$$
hence $\mathbb{E}_{\mathrm{bal}}[p(\ell)] \le \log_2(2^N / \binom{N}{N/2})$.

Now convert $T$ to a tie-certifying `XOR` decision tree $T'$ by appending to every balanced-containing leaf $\ell$ of $T$ a sequence of $p(\ell)$ single-bit queries revealing the signs of the $p(\ell)$ positive components. On every balanced input $X \in \ell$, all $p(\ell)$ signs are $-1$, reducing the state to $s_0 = 0$ and $W = \emptyset$ (certifying $D(X) = 0$) at total balanced average cost
$$C_{\mathrm{bal}}(T') = C_{\mathrm{bal}}(T) + \mathbb{E}_{\mathrm{bal}}[p(\ell)] \;\le\; C_{\mathrm{bal}}(T) + \log_2\!\left(\frac{2^N}{\binom{N}{N/2}}\right).$$

Finally, we show that $C_{\mathrm{bal}}(T') \ge F(\{1^N\}) / \binom{N}{N/2}$ for every finite deterministic tie-certifying `XOR` decision tree $T'$ (even when single-bit queries are allowed). For any reachable node $v$ of $T'$ with Lemma 1 state $(s_0(v), W(v))$ and $z(v)$ zero-imbalance components, define the normalized remaining balanced depth-sum below $v$ by
$$F_{T'}(v) \;:=\; \frac{1}{2^{z(v)}} \sum_{\substack{X \in \mathrm{Bal}_N \\ X \text{ reaches } v}} \bigl(\mathrm{depth}_{T'}(X) - \mathrm{depth}_{T'}(v)\bigr).$$
At the root $r$ of $T'$, $s_0(r) = 0$, $W(r) = \{1^N\}$, and $z(r) = 0$, so $F_{T'}(r) = \binom{N}{N/2} C_{\mathrm{bal}}(T')$. For any $s_0 \in \mathbb{Z}$ and finite multiset $W$ of positive integers, set $B(s_0, W) := |\{\sigma \in \{\pm 1\}^{|W|} : s_0 + \sum_{w \in W} \sigma_w w = 0\}|$ and associate the augmented positive-weight multiset $\widehat{W}(s_0, W) := W \cup \{|s_0|\}$ if $s_0 \ne 0$, and $\widehat{W}(0, W) := W$. By Lemma 1(3), the number of balanced inputs reaching $v$ is $2^{z(v)} B(s_0(v), W(v))$, and by sign-negation symmetry ($B(-s_0, W) = B(s_0, W)$), we have the exact identity $B(\widehat{W}(s_0, W)) = 2^{\mathbf{1}[s_0 \ne 0]} B(s_0, W)$. Moreover, at every internal reachable node $v$, partitioning the balanced inputs reaching $v$ by their child $c$ gives the exact node identity
$$F_{T'}(v) \;=\; B(s_0(v), W(v)) + \sum_{c \text{ reachable child of } v} 2^{z(c) - z(v)} F_{T'}(c).$$

We prove $2^{\mathbf{1}[s_0(v) \ne 0]} F_{T'}(v) \ge F(\widehat{W}(s_0(v), W(v)))$ for every reachable node $v$ of $T'$ by structural induction on the height of the subtree rooted at $v$.
- *Base case (leaf $v$):* $F_{T'}(v) = 0$. If $B(s_0(v), W(v)) = 0$, then $B(\widehat{W}(s_0(v), W(v))) = 0$, so $F(\widehat{W}(s_0(v), W(v))) = 0$. Otherwise $v$ contains a balanced input, so because $T'$ is tie-certifying, every input reaching $v$ satisfies $D(X) = 0$, forcing $s_0(v) = 0$ and $W(v) = \emptyset$; hence $\widehat{W}(0, \emptyset) = \emptyset$ and $F(\emptyset) = 0$.
- *Inductive step (internal node $v$):* Write $s_0 := s_0(v)$, $W := W(v)$, $z := z(v)$, and $\widehat{W} := \widehat{W}(s_0, W)$. If $B(s_0, W) = 0$, then $F(\widehat{W}) = 0 \le 2^{\mathbf{1}[s_0 \ne 0]} F_{T'}(v)$ holds trivially. Assume $B(s_0, W) > 0$, and apply the induction hypothesis to each reachable child of $v$ (strictly smaller subtree height), inspecting every query type from Lemma 1(4):
  1. *Redundant query:* $v$ has one reachable child $c$ with the same $(s_0, W, z)$, so $2^{\mathbf{1}[s_0 \ne 0]} F_{T'}(v) = B(\widehat{W}) + 2^{\mathbf{1}[s_0 \ne 0]} F_{T'}(c) \ge B(\widehat{W}) + F(\widehat{W}) > F(\widehat{W})$.
  2. *Query touching a zero-imbalance component:* both children $v_\pm$ preserve $(s_0, W)$ and have $z(v_\pm) = z - 1$, so $2^{z(v_\pm) - z} = \tfrac{1}{2}$ and $2^{\mathbf{1}[s_0 \ne 0]} F_{T'}(v) = B(\widehat{W}) + \tfrac{1}{2} \cdot 2^{\mathbf{1}[s_0 \ne 0]} F_{T'}(v_+) + \tfrac{1}{2} \cdot 2^{\mathbf{1}[s_0 \ne 0]} F_{T'}(v_-) \ge B(\widehat{W}) + F(\widehat{W}) > F(\widehat{W})$.
  3. *Merging a positive component $C_i$ (imbalance $w_i \in W$) with $C_0$ when $s_0 = 0$:* both children $v_\pm$ have states $(\pm w_i, W \setminus \{w_i\})$ and $z(v_\pm) = z$, which leaves $\widehat{W}(s_0(v_\pm), W(v_\pm)) = W = \widehat{W}$ **unchanged** and partitions the balanced inputs via the exact identity $B(0, W) = B(w_i, W \setminus \{w_i\}) + B(-w_i, W \setminus \{w_i\})$. Since $s_0(v_\pm) = \pm w_i \ne 0$, the induction hypothesis gives $2 F_{T'}(v_\pm) \ge F(W)$, i.e., $F_{T'}(v_\pm) \ge \tfrac{1}{2} F(W)$, whence
     $$F_{T'}(v) \;=\; B(0, W) + F_{T'}(v_+) + F_{T'}(v_-) \;\ge\; B(0, W) + \frac{1}{2} F(W) + \frac{1}{2} F(W) \;=\; B(0, W) + F(W) \;>\; F(W).$$
  4. *Merging a positive component $C_i$ (imbalance $w_i \in W$) with $C_0$ when $s_0 \ne 0$:* both children $v_\pm$ have $W(v_\pm) = W \setminus \{w_i\}$ and $z(v_\pm) = z$, with reinforcing child $|s_0(v_+)| = |s_0| + w_i > 0$ and opposing child $|s_0(v_-)| = \bigl||s_0| - w_i\bigr|$. Thus $\widehat{W}_+ := \widehat{W}(s_0(v_+), W \setminus \{w_i\})$ and $\widehat{W}_- := \widehat{W}(s_0(v_-), W \setminus \{w_i\})$ are the exact pairwise-merge children of $\widehat{W} = W \cup \{|s_0|\}$ for pair $(|s_0|, w_i)$. Multiplying $F_{T'}(v) = B(s_0, W) + F_{T'}(v_+) + F_{T'}(v_-)$ by $2$ yields $2 F_{T'}(v) = B(\widehat{W}) + 2 F_{T'}(v_+) + 2 F_{T'}(v_-)$. When $|s_0| = w_i$, the cancelling child has $s_0(v_-) = 0$ (no factor $2$ on $F_{T'}(v_-)$ in the induction hypothesis, so $F_{T'}(v_-) \ge F(\widehat{W}_-)$ and hence $2 F_{T'}(v_-) \ge 2 F(\widehat{W}_-)$) while the reinforcing child has $s_0(v_+) \ne 0$ (so $2 F_{T'}(v_+) \ge F(\widehat{W}_+)$), giving $2 F_{T'}(v) \ge B(\widehat{W}) + F(\widehat{W}_+) + 2 F(\widehat{W}_-) \ge F(\widehat{W})$. When $|s_0| \ne w_i$, both children have $s_0(v_\pm) \ne 0$, giving $2 F_{T'}(v) \ge B(\widehat{W}) + F(\widehat{W}_+) + F(\widehat{W}_-) \ge F(\widehat{W})$.
  5. *Pairwise merge of two positive components $C_i, C_j$ (imbalances $w_i, w_j \in W$):* both children preserve $s_0$; $v_+$ has $z(v_+) = z$, whereas $v_-$ has $z(v_-) = z + 1$ when $w_i = w_j$ (creating a new zero-imbalance component, $2^{z(v_-) - z} = 2 = \alpha_{ij}$) and $z(v_-) = z$ when $w_i \ne w_j$ ($2^{z(v_-) - z} = 1 = \alpha_{ij}$). Thus $F_{T'}(v) = B(s_0, W) + F_{T'}(v_+) + \alpha_{ij} F_{T'}(v_-)$; multiplying by $2^{\mathbf{1}[s_0 \ne 0]}$ and applying the induction hypothesis yields $2^{\mathbf{1}[s_0 \ne 0]} F_{T'}(v) \ge B(\widehat{W}) + F(\widehat{W}_{ij}^+) + \alpha_{ij} F(\widehat{W}_{ij}^-) \ge F(\widehat{W})$.

Evaluating at the root $r$ gives $\binom{N}{N/2} C_{\mathrm{bal}}(T') = F_{T'}(r) \ge F(\{1^N\})$. Conversely, executing an optimal pairwise strategy for $F(\{1^N\})$ (stopping whenever $B(W(v)) = 0$ or $W(v) = \emptyset$) defines a tie-certifying pairwise `XOR` decision tree $T^*$ with $C_{\mathrm{bal}}(T^*) = F(\{1^N\}) / \binom{N}{N/2}$. $\square$

### 5.2 Exact Equal-Pair Invariance, Abstract-Tree Barrier, and Group-Theoretic Optimality

**Proposition 5 (Exact Equal-Pair Invariance and Oblivious-Pairing Lower Bound).**
1. *On any multiset $W$ consisting of powers of $2$ with $B(W) > 0$ (in particular $W = \{1^N\}$ for even $N$), every strategy that only queries equal pairs $(2^r, 2^r)$ achieves the exact same balanced average cost $E_{\mathrm{OP}}(W)$.*
2. *For all even $N \ge 2$, the balanced average cost $E_{\mathrm{OP}}(N) := E_{\mathrm{OP}}(\{1^N\})$ of oblivious pairing satisfies*
   $$\frac{2}{3}N - \frac{1}{6}\log_2 N - \frac{1}{3} \;\le\; E_{\mathrm{OP}}(N) \;\le\; \frac{2}{3}N.$$

*Proof.*
(1) Any nonempty power-of-2 multiset $W$ with $B(W) > 0$ must contain at least one equal pair (distinct powers of $2$ cannot sum to $0$ under $\pm 1$ signs since the largest strictly exceeds the sum of the rest). By induction on $|W|$, if $W$ contains two distinct equal pairs $(a, a)$ and $(b, b)$, then querying $(a, a)$ leaves $(b, b)$ intact in both children $W_+$ and $W_-$, so by induction querying $(a, a)$ then $(b, b)$ gives the same total cost $2 B(W) + F_{\mathrm{eq}}(W_{++}) + 2 F_{\mathrm{eq}}(W_{+-}) + 2 F_{\mathrm{eq}}(W_{-+}) + 4 F_{\mathrm{eq}}(W_{--})$ (with $B(U) = 0 \implies F_{\mathrm{eq}}(U) = 0$) as querying $(b, b)$ then $(a, a)$.

(2) In one phase of oblivious pairing on $N \ge 2$ balanced bits, $\tfrac{N}{2}$ disjoint pairs are queried; each pair is unequal with probability $\frac{2(N/2)^2}{N(N-1)} = \frac{N}{2(N-1)}$. Letting $c_1$ be the number of unequal pairs, the number of surviving weight-$2$ blocks is $N_1 = \tfrac{N}{2} - c_1$ (always even and balanced!), with
$$\mathbb{E}[N_1] = \frac{N}{2} - \frac{N^2}{4(N-1)} = \frac{N}{4} - \frac{1}{4} - \frac{1}{4(N-1)} \le \frac{N}{4}.$$
Hence $E_{\mathrm{OP}}(N) = \tfrac{N}{2} + \mathbb{E}[E_{\mathrm{OP}}(N_1)]$, which immediately yields $E_{\mathrm{OP}}(N) \le \tfrac{2}{3}N$ by induction. For the lower bound, define $h(0) := 0$, $h(x) := \tfrac{2}{3}x - \tfrac{1}{6}\log_2 x - \tfrac{1}{3}$ for $x \ge 2$, and extend $h$ linearly on $[0, 2]$. Direct check gives $h(2) = \tfrac{5}{6} \le 1 = E_{\mathrm{OP}}(2)$, $h(4) = 2 \le \tfrac{7}{3} = E_{\mathrm{OP}}(4)$, $h(6) < 3.24 < 3.6 = E_{\mathrm{OP}}(6)$, $h(8) = 4.5 < 4.885 < E_{\mathrm{OP}}(8)$. On $[2, \infty)$, $h''(x) = \frac{1}{6 x^2 \ln 2} > 0$, and $h'(2) = \tfrac{2}{3} - \tfrac{1}{12 \ln 2} > 0.54 > \tfrac{5}{12} = \frac{h(2) - h(0)}{2}$, so $h$ is convex and increasing on $[0, \infty)$. For every even $N \ge 10$, $\mathbb{E}[N_1] = \frac{N(N-2)}{4(N-1)} \ge \frac{80}{36} > 2$, so by induction and Jensen's inequality,
$$E_{\mathrm{OP}}(N) \ge \frac{N}{2} + \mathbb{E}[h(N_1)] \ge \frac{N}{2} + h(\mathbb{E}[N_1]) = \frac{2}{3}N - \frac{1}{6} - \frac{1}{6(N-1)} - \frac{1}{6}\log_2(\mathbb{E}[N_1]) - \frac{1}{3}$$
$$\ge \frac{2}{3}N - \frac{1}{6}\log_2\!\left(\frac{N}{4}\right) - \frac{1}{3} - \frac{1}{6} - \frac{1}{6(N-1)} = h(N) + \frac{1}{6}\!\left(1 - \frac{1}{N-1}\right) > h(N). \qquad \square$$

**Proposition 6 (Abstract-Tree Capacity Barrier for Bullet 4).**
*In any tie-certifying pairwise comparison tree $T$ on $\{1^N\}$ (without wasted queries on $0$-components), every balanced-containing leaf $\ell$ has $2 c(\ell) + u(\ell) = N$, depth $d(\ell) = N - c(\ell)$, and $B(\ell) = 2^{c(\ell)}$, where $c(\ell)$ (resp. $u(\ell)$) counts cancelling (resp. non-cancelling) steps along the path. However, an abstract binary tree whose internal nodes split $k \to (k-1, k-2)$ (with arbitrary alive leaves of capacity $2^{c(\ell)}$ summing to $\binom{N}{N/2}$) CAN place all $\binom{N}{N/2}$ balanced mass at depth $\tfrac{2}{3}N - \Theta(\sqrt{N\log N})$. Hence any proof of Bullet 4 must genuinely use the additive structure of the weight multisets $W_v$.*

*Proof.* Consider the full Fibonacci tree of equal-weight transitions $k \to (k-1, k-2)$ rooted at $k = N$. The number of leaves with exactly $c$ steps of size $-2$ and $u = N - 2c$ steps of size $-1$ is $a_c = \binom{N - c}{c}$, carrying total leaf capacity $a_c 2^c = \binom{N-c}{c} 2^c$. Define on $\alpha \in (0, \tfrac{1}{2})$ the entropy exponent
$$\phi(\alpha) \;:=\; \alpha + (1 - \alpha) H_2\!\left(\frac{\alpha}{1 - \alpha}\right) \;=\; \alpha + (1 - \alpha)\log_2(1 - \alpha) - \alpha\log_2\alpha - (1 - 2\alpha)\log_2(1 - 2\alpha).$$
Direct differentiation yields
$$\phi'(\alpha) \;=\; \log_2\!\left(\frac{2(1 - 2\alpha)^2}{\alpha(1 - \alpha)}\right), \qquad \phi''(\alpha) \;=\; \frac{1}{\ln 2}\!\left(-\frac{4}{1 - 2\alpha} - \frac{1}{\alpha} + \frac{1}{1 - \alpha}\right) \;<\; 0,$$
so $\phi$ is strictly concave on $(0, \tfrac{1}{2})$ and attains its unique maximum $\phi(\tfrac{1}{3}) = 1$ with exact second derivative $\phi''(\tfrac{1}{3}) = \frac{1}{\ln 2}(-12 - 3 + \tfrac{3}{2}) = -\tfrac{27}{2\ln 2}$. For $c = \tfrac{1}{3}N + t$ with $t = o(N^{2/3})$, Stirling's formula and Taylor expansion around $\alpha = \tfrac{1}{3}$ give
$$a_c 2^c \;=\; \Theta\!\left(\frac{1}{\sqrt{N}}\right) 2^{N \phi(1/3 + t/N)} \;=\; \Theta\!\left(\frac{2^N}{\sqrt{N}}\right) \exp\!\left(-\frac{27 t^2}{4 N} + O\!\left(\frac{|t|^3}{N^2}\right)\right).$$
Although any single slice $c = c^* := \lceil \tfrac{1}{3}N + c_0\sqrt{N\log_2 N}\rceil$ with $c_0 > 0$ has capacity $\Theta(\frac{2^N}{\sqrt{N}} N^{-\frac{27 c_0^2}{4\ln 2}}) = o(\binom{N}{N/2})$, summing over the **tail** $c \ge c^*$ recovers a factor of $\Theta(\sqrt{N/\log N})$. Specifically, fix any $0 < c_0 < \sqrt{\tfrac{2\ln 2}{27}}$ (so $\tfrac{27 c_0^2}{4\ln 2} < \tfrac{1}{2}$):
- *Lower bound:* Over the window $c \in [c^*, c^* + \lfloor\sqrt{N/\log_2 N}\rfloor]$ of length $\Theta(\sqrt{N/\log N})$, we have $t^2/N = c_0^2 \log_2 N + O(1)$ and $t^3/N^2 = o(1)$ uniformly, so each term has size $\Theta(\frac{2^N}{\sqrt{N}} N^{-\frac{27 c_0^2}{4\ln 2}})$ and the window sum is $\Omega(\frac{2^N}{\sqrt{\log N}} N^{-\frac{27 c_0^2}{4\ln 2}})$.
- *Matching upper bound:* For $c \ge c^*$, the consecutive ratio $r_c := \frac{a_{c+1} 2^{c+1}}{a_c 2^c} = \frac{2(N-2c)(N-2c-1)}{(c+1)(N-c)}$ is decreasing in $c$ with $1 - r_{c^*} = \frac{27 c_0}{2}\sqrt{\frac{\log_2 N}{N}}(1 + o(1))$, so $\sum_{c \ge c^*} a_c 2^c \le \frac{a_{c^*} 2^{c^*}}{1 - r_{c^*}} = O(\frac{2^N}{\sqrt{\log N}} N^{-\frac{27 c_0^2}{4\ln 2}})$.

Therefore,
$$\sum_{c \ge c^*} a_c 2^c \;=\; \Theta\!\left(\frac{2^N}{\sqrt{\log N}} N^{-\frac{27 c_0^2}{4\ln 2}}\right) \;\gg\; \Theta\!\left(\frac{2^N}{\sqrt{N}}\right) \;=\; \binom{N}{N/2}.$$
(Even if paths visiting $k = 1$ are forbidden—keeping only leaves whose final step is $2 \to 0$, with count $a'_c = \binom{N-1-c}{c-1} = \frac{c}{N-c} a_c \ge \tfrac{1}{2} a_c$ for $c \ge N/3$—the tail capacity changes by at most a factor of $2$.) Hence for all sufficiently large even $N$, we can assign capacities $0 \le B(\ell) \le 2^{c(\ell)}$ summing to $\binom{N}{N/2}$ solely among leaves with $c(\ell) \ge c^*$, placing all balanced mass at depth $d(\ell) = N - c(\ell) \le \tfrac{2}{3}N - c_0\sqrt{N\log_2 N}$. $\square$

**Conjecture EPO (Equal-Pair Optimality — Open for $\mathbb{Z}$).**
*For every finite multiset $W$ of positive integers containing an equal pair $(a, a)$, querying $(a, a)$ achieves the exact maximum $C(W)$ (equivalently, the exact minimum $F(W)$): for every $a \ne b$ and every multiset $R$,*
$$2 B(b, R) + C(2a, b, R) + 2 C(b, R) \;\ge\; C(a, a+b, R) + C(a, |a-b|, R).$$

By Theorem 4 and Proposition 5, **Conjecture EPO immediately resolves Bullet 4 in the exact sharp form** $C_{\mathrm{bal}}(T) \ge E_{\mathrm{OP}}(N) - \tfrac{1}{2}\log_2(\tfrac{\pi N}{2}) - o(1) \ge \tfrac{2}{3}N - \tfrac{2}{3}\log_2 N - O(1)$ (and $F(\{1^N\})/\binom{N}{N/2} = E_{\mathrm{OP}}(N)$ exactly!). We verify Conjecture EPO computationally across all power-of-2 multisets up to size $14$, all $\{1^N\}$ up to $N = 18$, and over $4{,}000$ general/adversarial multisets with zero violations, and we prove it unconditionally in the cyclic groups $\mathbb{Z}/5\mathbb{Z}$ and $\mathbb{Z}/7\mathbb{Z}$:

**Proposition 7 (Unconditional Equal-Pair Optimality in $\mathbb{Z}/5\mathbb{Z}$ and $\mathbb{Z}/7\mathbb{Z}$).**
*Consider the exact same weight-merging game $C_G(W)$ where weights are unsigned nonzero elements of $G / \{\pm 1\}$ for $G = \mathbb{Z}/5\mathbb{Z}$ (weights $\{1, 2\}$) or $G = \mathbb{Z}/7\mathbb{Z}$ (weights $\{1, 2, 3\}$), and $B_G(W) = |\{\sigma \in \{\pm 1\}^{|W|} : \sum \sigma_i w_i \equiv 0 \pmod{|G|}\}|$. Then for every multiset $W$ in $G$ containing an equal pair $(a, a)$, querying $(a, a)$ achieves the exact maximum $C_G(W)$.*

*Proof.* Represent a multiset $W$ by its multiplicity vector $\mathbf{n} = (n_r)_{r \in I}$ (with $I = \{1, 2\}$ for $\mathbb{Z}/5\mathbb{Z}$ and $I = \{1, 2, 3\}$ for $\mathbb{Z}/7\mathbb{Z}$) of size $|\mathbf{n}| := \sum_{r \in I} n_r$. For any $x \in G \setminus \{0\}$, write $\overline{x} \in I$ for its canonical unsigned class. For each $u \in I$ with $n_u \ge 2$, define the equal-pair move value
$$E_u(\mathbf{n}) \;:=\; 2 B_G(\mathbf{n} - 2\mathbf{e}_u) + C_G(\mathbf{n}_{uu}^+) + 2 C_G(\mathbf{n} - 2\mathbf{e}_u), \qquad \mathbf{n}_{uu}^+ := \mathbf{n} - 2\mathbf{e}_u + \mathbf{e}_{\overline{2u}},$$
and for each unequal pair $r \ne s$ with $n_r, n_s \ge 1$, write $\mathbf{n}_{rs}^\pm := \mathbf{n} - \mathbf{e}_r - \mathbf{e}_s + \mathbf{e}_{\overline{r \pm s}}$ and define the unequal-pair move value $U_{rs}(\mathbf{n}) := C_G(\mathbf{n}_{rs}^+) + C_G(\mathbf{n}_{rs}^-)$. Note that whenever $B_G(\mathbf{n}) = 0$, the identities $B_G(\mathbf{n}) = B_G(\mathbf{n}_{uu}^+) + 2 B_G(\mathbf{n} - 2\mathbf{e}_u) = B_G(\mathbf{n}_{rs}^+) + B_G(\mathbf{n}_{rs}^-)$ force $E_u(\mathbf{n}) = U_{rs}(\mathbf{n}) = C_G(\mathbf{n}) = 0$; hence for all $|\mathbf{n}| \ge 2$,
$$C_G(\mathbf{n}) \;=\; \max\!\Bigl(\{E_u(\mathbf{n}) : n_u \ge 2\} \cup \{U_{rs}(\mathbf{n}) : r < s,\; n_r, n_s \ge 1\}\Bigr).$$
In particular, directly from the definition of $C_G$ as a maximum over all legal moves, the deficit $D_{rs}(\mathbf{m}) := C_G(\mathbf{m}) - C_G(\mathbf{m}_{rs}^+) - C_G(\mathbf{m}_{rs}^-) \ge 0$ holds unconditionally for every state $\mathbf{m}$ with $m_r, m_s \ge 1$.

We prove by induction on $|\mathbf{n}|$ the single claim **(a)**: *for every state $\mathbf{n}$ and every $u \in I$ with $n_u \ge 2$, $C_G(\mathbf{n}) = E_u(\mathbf{n})$.* The base cases $|\mathbf{n}| \le 2$ are immediate (vacuous for $|\mathbf{n}| \le 1$, and for $\mathbf{n} = 2\mathbf{e}_u$ the equal pair $(u, u)$ is the unique legal move). Now fix $|\mathbf{n}| \ge 3$ with at least one coordinate $\ge 2$, and assume (a) holds for all states of strictly smaller size $< |\mathbf{n}|$.

1. *Equal-pair invariance:* Suppose $n_u \ge 2$ and $n_v \ge 2$ with $u \ne v$, and set $\mathbf{m} := \mathbf{n} - 2\mathbf{e}_u - 2\mathbf{e}_v \ge \mathbf{0}$. Both $\mathbf{n}_{uu}^+$ (size $|\mathbf{n}| - 1$) and $\mathbf{n} - 2\mathbf{e}_u$ (size $|\mathbf{n}| - 2$) still have $v$-coordinate $\ge 2$. Expanding $C_G(\mathbf{n}_{uu}^+) = E_v(\mathbf{n}_{uu}^+)$ and $C_G(\mathbf{n} - 2\mathbf{e}_u) = E_v(\mathbf{n} - 2\mathbf{e}_u)$ by IH (a) and substituting $B_G(\mathbf{n} - 2\mathbf{e}_u) = B_G(\mathbf{m} + \mathbf{e}_{\overline{2v}}) + 2 B_G(\mathbf{m})$ gives
   $$E_u(\mathbf{n}) = 2 B_G(\mathbf{m} + \mathbf{e}_{\overline{2u}}) + 2 B_G(\mathbf{m} + \mathbf{e}_{\overline{2v}}) + 8 B_G(\mathbf{m}) + C_G(\mathbf{m} + \mathbf{e}_{\overline{2u}} + \mathbf{e}_{\overline{2v}}) + 2 C_G(\mathbf{m} + \mathbf{e}_{\overline{2u}}) + 2 C_G(\mathbf{m} + \mathbf{e}_{\overline{2v}}) + 4 C_G(\mathbf{m}),$$
   which is symmetric in $u$ and $v$. Hence $E_u(\mathbf{n}) = E_v(\mathbf{n}) =: E(\mathbf{n})$ for all $u, v$ with $n_u, n_v \ge 2$.

2. *Dominance over unequal pairs:* Fix any $r \ne s$ with $n_r, n_s \ge 1$. We prove $E(\mathbf{n}) - C_G(\mathbf{n}_{rs}^+) - C_G(\mathbf{n}_{rs}^-) \ge 0$:
   - If some $t \notin \{r, s\}$ has $n_t \ge 2$: expand $E(\mathbf{n}) = E_t(\mathbf{n})$ by definition, and expand $C_G(\mathbf{n}_{rs}^\pm) = E_t(\mathbf{n}_{rs}^\pm)$ by IH (a) at strictly smaller size $|\mathbf{n}| - 1$ (valid since both $\mathbf{n}_{rs}^\pm$ have $t$-coordinate $\ge n_t \ge 2$). Commutativity of vector updates ($(\mathbf{n}_{rs}^\pm)_{tt}^+ = (\mathbf{n}_{tt}^+)_{rs}^\pm$ and $\mathbf{n}_{rs}^\pm - 2\mathbf{e}_t = (\mathbf{n} - 2\mathbf{e}_t)_{rs}^\pm$) together with $B_G(\mathbf{n} - 2\mathbf{e}_t) = B_G((\mathbf{n} - 2\mathbf{e}_t)_{rs}^+) + B_G((\mathbf{n} - 2\mathbf{e}_t)_{rs}^-)$ cancels the $2 B_G$ terms identically, leaving
     $$E(\mathbf{n}) - C_G(\mathbf{n}_{rs}^+) - C_G(\mathbf{n}_{rs}^-) \;=\; D_{rs}(\mathbf{n}_{tt}^+) + 2 D_{rs}(\mathbf{n} - 2\mathbf{e}_t) \;\ge\; 0.$$
   - If $n_r \ge 3$ (symmetrically $n_s \ge 3$): expand $E(\mathbf{n}) = E_r(\mathbf{n})$ by definition, and expand $C_G(\mathbf{n}_{rs}^\pm) = E_r(\mathbf{n}_{rs}^\pm)$ by IH (a) at strictly smaller size $|\mathbf{n}| - 1$ (valid since $\mathbf{n}_{rs}^\pm$ has $r$-coordinate $\ge n_r - 1 \ge 2$, while $\mathbf{n}_{rr}^+$ and $\mathbf{n} - 2\mathbf{e}_r$ still have $r$-coordinate $\ge 1$ and $s$-coordinate $\ge 1$). Cancelling the $2 B_G$ terms identically again leaves
     $$E(\mathbf{n}) - C_G(\mathbf{n}_{rs}^+) - C_G(\mathbf{n}_{rs}^-) \;=\; D_{rs}(\mathbf{n}_{rr}^+) + 2 D_{rs}(\mathbf{n} - 2\mathbf{e}_r) \;\ge\; 0.$$
   - Otherwise, $n_r, n_s \in \{1, 2\}$ with $\max(n_r, n_s) = 2$ (as $\mathbf{n}$ contains an equal pair) and $n_t \le 1$ for all $t \notin \{r, s\}$:
     - In $\mathbb{Z}/5\mathbb{Z}$: the $3$ base cases $(n_1, n_2) \in \{(1, 2), (2, 1), (2, 2)\}$, where direct computation (mechanically verified in `verify.py`) yields $E_u(\mathbf{n}) - C_G(\mathbf{n}_{12}^+) - C_G(\mathbf{n}_{12}^-) = 0, 0, 4 \ge 0$ respectively.
     - In $\mathbb{Z}/7\mathbb{Z}$: by automorphism symmetry ($\times 2, \times 3$ act transitively on unordered pairs of $\{1, 2, 3\}$), it suffices to check $(r, s) = (1, 2)$ on the $6$ base cases with $\max(n_1, n_2) = 2$ and $n_3 \in \{0, 1\}$, namely $(1, 2, 0), (2, 1, 0), (1, 2, 1), (2, 1, 1), (2, 2, 0), (2, 2, 1)$, where direct computation (mechanically verified in `verify.py`) yields $E_u(\mathbf{n}) - C_G(\mathbf{n}_{12}^+) - C_G(\mathbf{n}_{12}^-) = 0, 0, 0, 0, 4, 4 \ge 0$ respectively.

Combining (1) and (2) gives $C_G(\mathbf{n}) = E(\mathbf{n}) = E_u(\mathbf{n})$ for every $u$ with $n_u \ge 2$, completing the induction. $\square$
