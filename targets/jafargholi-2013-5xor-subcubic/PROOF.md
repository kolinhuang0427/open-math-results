# Truly Subcubic $5$-XOR (and All $5$-SUM over $\mathbb{F}_p^D$) in $O(n^{2.9917})$ Time and $3$-SUM over $\mathbb{F}_p^D$ in $O(n^{1.9210})$ Time

## Primary Sources & Exact Scope

- **Classic Problem & Hypothesis (`5-XOR` / `$k$-XOR` Hypothesis):**
  - Zahra Jafargholi and Emanuele Viola, *"3SUM, 3XOR, Triangles"*, *CCC 2013* (`arXiv:1305.3827v1`, *Algorithmica* 2016), formulating $3$-XOR and its quadratic barrier.
  - Amir Abboud and Kevin Lewi, *"Exact Weight Subgraphs and the $k$-SUM Conjecture"*, *ICALP 2013* (`arXiv:1304.7558v1`), introducing fine-grained reductions from $k$-SUM / $k$-XOR.
  - Itai Dinur, Nathan Keller, and Ohad Klein, *"Fine-Grained Cryptanalysis: Tight Conditional Bounds for Dense $k$-SUM and $k$-XOR"*, *FOCS 2021* / *J. ACM* (2024, `arXiv:2111.00486v2`), stating the average-case $k$-XOR conjecture (focusing specifically on $k = 3, 4, 5$: *"finding $k$ numbers [vectors] that sum [XOR] to $0$ in a list of $r$ random elements of order $r^k$ cannot be done in much less than $r^{\lceil k/2\rceil}$ time"*).
  - Mina Dalirrooyfard, Andrea Lincoln, Barna Saha, and Virginia Vassilevska Williams, *"Average-Case Hardness of Parity Problems: Orthogonal Vectors, $k$-SUM and More"*, *SODA 2025* (`arXiv:2503.21951v1`), basing conditional lower bounds on the $k$-XOR Hypothesis (no $O(n^{\lceil k/2\rceil - \varepsilon})$ algorithm).
  - At $k = 5$, the meet-in-the-middle barrier is $\widetilde{O}(n^{\lceil 5/2\rceil}) = \widetilde{O}(n^3)$ (subcubic barrier).
- **2026 Algorithmic Foundation (Exact Citations):**
  - Timothy M. Chan, Reina Itakura, Zhiyuan Ma, and Yuancheng Yu, *"3SUM Made Simpler (Without Matrix Multiplication), $k$-SUM Hypothesis Refuted for Odd $k$, and Real 3SUM/APSP Derandomized"* (`arXiv:2610.42012`, Oct 2026): solved integer $3$-SUM and integer odd $k$-SUM only (did not treat $\mathbb{F}_p^D$ or $k$-XOR).
  - Ruhollah Majdoddin (`arXiv:2610.17420v1`, Oct 2026): solved $3$-SUM ($k = 1$) over $\mathbb{F}_p^d$ and exponent-$p^2$ finite abelian groups only (did not treat $5$-XOR or $5$-SUM over $\mathbb{F}_p^D$).
  - Amir Carmel, *"3SUM in $O(n^{1.921})$ Time via Selected-Entries Subset Convolution"* (`arXiv:2612.10907v1`, Dec 7, 2026): replaced the injective binary representation of `2610.42012` with **2-copy random-weight many-to-one set representations** over $\mathbb{Z}_p$ for integer $3$-SUM.
- **Why Direct `2610.42012` Transfer Failed on `5-XOR` — and How Our Transfer Closes It:**
  Directly transferring `2610.42012`'s injective binary representation to $(2k+1)$-SUM over $\mathbb{F}_p^D$ runs into the threshold $p^{p(k-1)} < (p!)^k$, which hits an **exact tie** $2^2 = 4 = (2!)^2$ at `5-XOR` ($p = 2, k = 2$). By lifting `2612.10907v1`'s 2-copy random-weight set representation from $\mathbb{Z}_p$ to **$\mathbb{F}_p$-vector weights $\boldsymbol{\lambda}_j \in \mathbb{F}_p^{d \times L}$ combined with $\mathbb{F}_p$-linear projections $H_j \in \mathbb{F}_p^{d \times D_0}$** (proving both the covering lemma in characteristic $p = 2$ — where $+1 \equiv -1 \pmod 2$ — and the 4-case linear-dependence spoiler lemma over $\mathbb{F}_p^d$), we **completely eliminate the tie** and solve **$5$-SUM over $\mathbb{F}_p^D$ for every fixed prime $p \ge 2$ (including `5-XOR`!)** in truly subcubic time $\widetilde{O}(n D) + O(n^{2.9917})$ — and sharpen **$3$-SUM over $\mathbb{F}_p^D$** for every fixed prime $p \ge 2$ to $\widetilde{O}(n D) + O(n^{1.9210})$!

---

## Main Results & Scope Honesty

Throughout, we work in the standard **Word RAM** model with word size $w = \Theta(\log n)$ bits ($w \ge \lceil \log_2 n \rceil$). For any fixed prime $p \ge 2$ and fixed confidence constant $c \ge 1$, all vectors in $\mathbb{F}_p^{D_0}$ and $\mathbb{F}_p^d$ and all subset-convolution intermediates have $O_{p,c}(\log n)$ bits, hence fit in $O_{p,c}(1) = O(1)$ machine words (so each word operation takes $O(1)$ deterministic time).

**Theorem 1 (Truly Subcubic $5$-XOR and $5$-SUM over $\mathbb{F}_p^D$ for Every Fixed Prime $p \ge 2$).**
*For every fixed prime $p \ge 2$ (in particular $p = 2$, i.e. `5-XOR`) and every fixed confidence constant $c \ge 1$, there exists a randomized Word-RAM algorithm (using neither fast matrix multiplication nor FFT) that, given five lists $L_1, \dots, L_5 \subseteq \mathbb{F}_p^D$ of size at most $n$ over any dimension $D \ge 1$, decides whether there exist $x_i \in L_i$ with $\sum_{i=1}^5 x_i = 0$ in $\mathbb{F}_p^D$, in **deterministic worst-case time***
$$\widetilde{O}(n D) + O\!\left(n^{2.9917}\right)$$
*(in particular, $O(n^{2.9917})$ for all $D \le n^{1.99}$), with:*
1. *(Unconditional zero false positives & explicit witness)* *Whenever the algorithm outputs `YES`, it outputs a verified tuple $(x_1, \dots, x_5) \in L_1 \times \dots \times L_5$ with $\sum_{i=1}^5 x_i = 0$ in $\mathbb{F}_p^D$ (false-positive probability is identically $0$).*
2. *(One-sided Monte Carlo completeness)* *On every `YES` instance, the algorithm outputs `YES` (with a verified witness) with probability at least $1 - n^{-c}$ (for all $n \ge n_0(p, c)$).*

*In particular, Theorem 1 unconditionally refutes both the worst-case and average-case **$5$-XOR Hypothesis** (for every dimension $D = \mathrm{poly}(n)$, including $D = \lceil 5 \log_2 n \rceil$ corresponding to universe size $M = \Theta(n^5)$).*

**Corollary 2 (Single-List Distinct $5$-XOR and $3$-SUM over $\mathbb{F}_p^D$ in $O(n^{1.9210})$).**
1. *(Single-list distinct $5$-XOR / $5$-SUM over $\mathbb{F}_p^D$)* *Given a single list $L \subseteq \mathbb{F}_p^D$ of size $n$, deciding whether there exist $5$ distinct elements $x_1, \dots, x_5 \in L$ with $\sum_{i=1}^5 x_i = 0$ runs in deterministic worst-case time $\widetilde{O}(n D) + O(n^{2.9917})$ with zero false positives and completeness $\ge 1 - n^{-c}$ (by Alon–Yuster–Zwick color-coding: repeat $\lceil \frac{625}{24}(c + 2) \ln n \rceil$ random partitions $L = L_1 \sqcup \dots \sqcup L_5$ and invoke Theorem 1 with confidence $c + 1$; any distinct 5-tuple lands one element per part with probability $\frac{5!}{5^5} = \frac{24}{625}$).*
2. *($3$-SUM / $3$-XOR over $\mathbb{F}_p^D$ for every fixed prime $p \ge 2$)* *Applying the exact same 2-copy algorithm with $A = L_1'$, $B = L_2'$, $C = -L_3'$ ($|A|, |B|, |C| \le n$), $\binom{L}{2t} \ge 16 p^4 n$, $\rho = \frac{157}{1000}$, and $\theta = \frac{147}{1000}$ solves $3$-SUM over $\mathbb{F}_p^D$ in deterministic worst-case time $\widetilde{O}(n D) + O(n^{1.9210})$ (zero false positives, completeness $\ge 1 - n^{-c}$), sharpening `arXiv:2610.17420v1` ($O(n^{1.99451})$) on $\mathbb{F}_p^D$ by $> 0.073$ in the exponent!*

**Scope Honesty (What Remains Open):**
- **Even $k$-XOR ($4$-XOR, $6$-XOR, $\dots$):** Still open; the meet-in-the-middle split $(k/2, k/2)$ has no spare singleton list $B$.
- **Higher odd $k$-XOR ($7$-XOR, $9$-XOR, $\dots$):** Remains open for $p = 2$ (this exact 2-copy symmetric subset-convolution parameter region gives `4.000` at $k = 3$ and $> 5.11$ at $k = 4$; asymmetric splits give `4.0011` at $k = 3$).
- **Deterministic algorithms:** Removing randomization remains open.
- **Note on `5-XOR` vs `5-SUM` over $\mathbb{Z}$:** `arXiv:2610.42012` refuted the integer odd $k$-SUM Hypothesis; Theorem 1 resolves the distinct finite-field **`5-XOR` / `5-SUM` over $\mathbb{F}_p^D$** problem (for all primes $p \ge 2$).

---

## 1. Preliminaries, Dimension Reduction & Trimmed Subset Convolution

### Lemma 1 (Entropy Bounds & Binomial Step)

Let $H(x) := -x \log_2 x - (1 - x) \log_2(1 - x)$ for $x \in (0, 1)$, with the standard convention $H(0) = H(1) = 0$. For all integers $0 \le k \le m$:
1. $\frac{2^{m H(k/m)}}{m + 1} \le \binom{m}{k} \le 2^{m H(k/m)}$, and if $k \le m / 2$, then $\binom{m}{\le k} \le 2^{m H(k/m)}$. Also $\binom{2t}{t} \ge \frac{4^t}{2\sqrt{t}}$ for $t \ge 1$.
2. Fix any rational $\rho \in (0, \frac{1}{2})$, and set $t(L) := \lfloor \rho L / 2 \rfloor$. For all integers $L$ with $L + 1 \ge \frac{6}{\rho}$ (so in particular $2 t(L) \ge 1$), writing $t' := t(L + 1) \in \{t(L), t(L) + 1\}$, we have $\binom{L + 1}{2 t'} \le \frac{4}{\rho^2} \binom{L}{2 t(L)}$.

*Proof.* (1) Standard: for $p = k/m \in (0,1)$, $1 = (p + (1-p))^m \ge \binom{m}{k} p^k (1-p)^{m-k} = \binom{m}{k} 2^{-m H(p)}$, and the largest of the $m + 1$ terms in the binomial expansion is $\binom{m}{k}$, giving $\binom{m}{k} \ge 2^{m H(p)}/(m+1)$ (and $k \in \{0, m\}$ hold trivially since $H(0) = H(1) = 0$); for $0 < k \le m/2$, $1 \ge \sum_{j \le k} \binom{m}{j} p^j (1-p)^{m-j} \ge \sum_{j \le k} \binom{m}{j} p^k (1-p)^{m-k}$ (since $p \le 1 - p$), giving $\binom{m}{\le k} \le 2^{m H(p)}$ (and $k = 0$ gives $1 \le 1$). For $\binom{2t}{t}$, induction: $t=1$ gives $2 \ge 2$, and $\frac{\binom{2t+2}{t+1}}{\binom{2t}{t}} = 4 \cdot \frac{2t+1}{2t+2} \ge 4 \sqrt{\frac{t}{t+1}}$ since $(2t+1)^2(t+1) = 4t^3 + 8t^2 + 5t + 1 > 4t^3 + 8t^2 + 4t = 4t(t+1)^2$. (2) If $t' = t(L)$, then $\frac{\binom{L+1}{2t}}{\binom{L}{2t}} = \frac{L+1}{L+1-2t} \le 2 < \frac{4}{\rho^2}$ (since $2t \le \rho L < L/2$). If $t' = t(L) + 1$, then $\frac{\binom{L+1}{2t+2}}{\binom{L}{2t}} = \frac{(L+1)(L-2t)}{(2t+2)(2t+1)} \le \frac{(L+1)^2}{(2t+1)^2} \le \frac{4}{\rho^2}$, because $t' = \lfloor \rho(L+1)/2 \rfloor > \frac{\rho(L+1)}{2} - 1$ implies $2t + 2 = 2t' > \rho(L+1) - 2$, hence $2t + 1 > \rho(L+1) - 3 \ge \frac{\rho}{2}(L+1)$ for all $L + 1 \ge \frac{6}{\rho}$. $\square$

### Lemma 2 (Linear Dimension Reduction $D \to D_0$)

*Let $p \ge 2$ be prime, $c \ge 1$, $n \ge 2$, and $L_1, \dots, L_5 \subseteq \mathbb{F}_p^D$ of size $\le n$ (for $3$-SUM: $L_1, L_2, L_3$, with $D_0 := \lceil (c + 5) \log_p n \rceil$). For $5$-SUM set $D_0 := \lceil (c + 7) \log_p n \rceil$, sample uniform $H_0 \in \mathbb{F}_p^{D_0 \times D}$, and compute $L_i' := \{H_0 x : x \in L_i\} \subseteq \mathbb{F}_p^{D_0}$ (keeping one representative index per vector) in $O(n D D_0) = \widetilde{O}(n D)$ deterministic time. Then every true $5$-tuple maps to a zero-sum $5$-tuple in $\mathbb{F}_p^{D_0}$, and the zero-collision event $\mathcal{E}_0 := \{\forall (x_1, \dots, x_5) \in \prod_{i=1}^5 L_i : \sum_{i=1}^5 H_0 x_i = 0 \implies \sum_{i=1}^5 x_i = 0\}$ holds with probability at least $1 - \frac{1}{4} n^{-c}$.*

*Proof.* Every nonzero $v = \sum x_i \in \mathbb{F}_p^D$ has some $v_r \in \mathbb{F}_p^\times$, so each independent uniform row of $H_0$ annihilates $v$ w.p. $p^{-1}$, giving $\Pr[H_0 v = 0] = p^{-D_0}$. Union bound over $\le n^5$ tuples gives $\le n^5 p^{-D_0} \le n^{-(c+2)} \le \frac{1}{4} n^{-c}$ (for $n \ge 2$). (For $3$-SUM: $n^3 p^{-D_0} \le n^{-(c+2)} \le \frac{1}{4} n^{-c}$.) $\square$

### Lemma 3 (Direct Trimmed Ranked Subset Convolution on $2^{[m]}$)

*Let $m, r, s$ be integers with $0 \le r \le s \le 2r \le m$, and let $f, g : 2^{[m]} \to \mathbb{Z}_{\ge 0}$ be supported on $\binom{[m]}{r}$ with at most $N$ nonzero entries in total, values in $[0, M_{\mathrm{val}}]$. Then one can preprocess $(f, g)$ deterministically in $O\!\big((N + m \binom{m}{\le s}) \cdot (m + \log N)\big)$ word operations (on integers of bit-length $O(\log M_{\mathrm{val}} + m + \log N)$) so that for any query $Z \in \binom{[m]}{2r}$, the exact disjoint-union convolution*
$$(f \star g)(Z) \;:=\; \sum_{\substack{X, Y \in \binom{[m]}{r} \\ X \sqcup Y = Z}} f(X)\, g(Y)$$
*is returned deterministically in $O\!\big(m \binom{2r}{> s} \cdot (m + \log N)\big)$ word operations (where $\binom{2r}{> s} := \sum_{j = s + 1}^{2r} \binom{2r}{j}$).*

*Proof.* Standard trimmed Yates zeta/Möbius DP on the Boolean lattice $2^{[m]}$:
- For every $Z \in \binom{[m]}{2r}$, $\sum_{S \subseteq Z} (-1)^{|Z \setminus S|} \hat{f}(S) \hat{g}(S) = \sum_{X, Y \subseteq Z} f(X) g(Y) \sum_{X \cup Y \subseteq S \subseteq Z} (-1)^{|Z \setminus S|} = \sum_{X \cup Y = Z} f(X) g(Y)$. Since $f(X) g(Y) \neq 0$ implies $|X| + |Y| = 2r = |Z|$, $X \cup Y = Z \iff X \sqcup Y = Z$.
- Define $\hat{\varphi}^{(m)} = \check{\varphi}^{(m)} = \varphi$, and for $i = m - 1, \dots, 0$:
  $$\hat{\varphi}^{(i)}(S) = \hat{\varphi}^{(i+1)}(S) + \mathbf{1}[i \in S]\, \hat{\varphi}^{(i+1)}(S \setminus \{i\}), \qquad \check{\varphi}^{(i)}(S) = \check{\varphi}^{(i+1)}(S) - \mathbf{1}[i \in S]\, \check{\varphi}^{(i+1)}(S \setminus \{i\}).$$
- **Prefix-ordered table:** Store $\mathcal{L}_{\le s} := \{S \subseteq [m] : |S| \le s\}$ sorted by integer bitmask $\mathrm{mask}(S) = \sum_{i \in S} 2^i$ (binary-search lookup in $O(m)$ time). Compute $\hat{f}^{(i)}, \hat{g}^{(i)}$ ($i = m, \dots, 0$), initialize $\check{h}^{(m)} = \hat{f}^{(0)} \hat{g}^{(0)}$, and compute $\check{h}^{(i)}$ ($i = m - 1, \dots, 0$) on $\mathcal{L}_{\le s}$ (since $|S \setminus \{i\}| = |S| - 1 < s$).
- **Query ($Z \in \binom{[m]}{2r}$):** If $s = 2r$, return $\check{h}^{(0)}(Z)$ from $\mathcal{L}_{\le s}$. Otherwise enumerate $\mathcal{U}_{> s}(Z) := \{S \subseteq Z : |S| > s\}$ of size $\binom{2r}{> s}$ sorted by bitmask, initialize $\hat{f}^{(m)}(S) = f(S), \hat{g}^{(m)}(S) = g(S)$ via binary search in the sorted sparse tables of $f, g$ ($O(\log N)$ time — uniformly handles $s < r$ as well as $s \ge r$!), run the recurrences for $i = m - 1, \dots, 0$ reading $S \setminus \{i\}$ from $\mathcal{L}_{\le s}$ if $|S \setminus \{i\}| \le s$ and from $\mathcal{U}_{> s}(Z)$ otherwise ($O(m)$ binary search), set $\check{h}^{(m)} = \hat{f}^{(0)} \hat{g}^{(0)}$ on $\mathcal{U}_{> s}(Z)$, run $\check{h}^{(i)}$ down to $i = 0$, and return $\check{h}^{(0)}(Z)$.
- **Bit-length:** $|\hat{f}^{(i)}(S)|, |\hat{g}^{(i)}(S)| \le N M_{\mathrm{val}}$, so $|\check{h}^{(i)}(S)| \le 2^m N^2 M_{\mathrm{val}}^2$, giving bit-length $O(\log M_{\mathrm{val}} + m + \log N)$. $\square$

*(Remark: For our $\mathbb{Z}/p\mathbb{Z}$ linear-character check with $K_1$ functionals and $p$ residues each, $\mathcal{L}_{\le s}$ and $\mathcal{U}_{> s}(Z)$ are enumerated once per trial and shared across all $K_1 p$ zeta transforms and $K_1 p^2$ pointwise products + Möbius inversions.)*

---

## 2. Covering and Spoiler Lemmas over $\mathbb{F}_p^d$ (All Primes $p \ge 2$, Including $p = 2$)

Let $L, t, d \ge 1$ be integers with $2t \le L$, and let $p \ge 2$ be prime. Put $P := p^d$. A **valid pair** is an ordered pair $(x, y)$ of disjoint $t$-subsets of $[L] = \{0, \dots, L - 1\}$. There are exactly
$$K \;:=\; \binom{L}{2t} \binom{2t}{t} \;=\; \binom{L}{t} \binom{L - t}{t} \;\le\; \binom{L}{t}^2$$
valid pairs. For a matrix $\boldsymbol{\lambda} \in \mathbb{F}_p^{d \times L}$ (columns $\lambda_0, \dots, \lambda_{L-1} \in \mathbb{F}_p^d$) and a subset $x \subseteq [L]$, write $\boldsymbol{\lambda}(x) := \sum_{i \in x} \lambda_i = \boldsymbol{\lambda} \mathbf{1}_x \in \mathbb{F}_p^d$. Clearly $\boldsymbol{\lambda}(x \sqcup y) = \boldsymbol{\lambda}(x) + \boldsymbol{\lambda}(y)$ in $\mathbb{F}_p^d$.

### Lemma 4 (Characteristic-$p$ Covering Lemma, Including $p = 2$)

*Let $p \ge 2$ be any prime, and suppose $P^2 \le K$ and $P \le \frac{1}{4} \binom{L}{2t}$. Sample $\boldsymbol{\lambda} \in \mathbb{F}_p^{d \times L}$ and $(u, v) \in \mathbb{F}_p^d \times \mathbb{F}_p^d$ independently and uniformly at random, and let $W$ be the number of valid pairs $(x, y)$ with $\boldsymbol{\lambda}(x) = u$ and $\boldsymbol{\lambda}(y) = v$. Then $\Pr[W \ge 1] \ge \frac{4}{17}$.*

*Proof.*
By the second-moment method (Paley–Zygmund), $\Pr[W \ge 1] \ge \mathbb{E}[W]^2 / \mathbb{E}[W^2]$, so it suffices to prove $\mathbb{E}[W^2] \le \frac{17}{4} \mathbb{E}[W]^2$.

Each valid pair $(x, y)$ satisfies $\boldsymbol{\lambda}(x) = u \land \boldsymbol{\lambda}(y) = v$ with probability $P^{-2}$, so $\mathbb{E}[W] = K / P^2 \ge 1$. For any ordered pair of valid pairs $(x, y)$ and $(x', y')$, both are counted iff $(u, v) = (\boldsymbol{\lambda}(x), \boldsymbol{\lambda}(y))$, $\boldsymbol{\lambda} \mathbf{d} = 0$, and $\boldsymbol{\lambda} \mathbf{d}' = 0$ in $\mathbb{F}_p^d$, where $\mathbf{d} := \mathbf{1}_x - \mathbf{1}_{x'}$ and $\mathbf{d}' := \mathbf{1}_y - \mathbf{1}_{y'} \in \{-1, 0, 1\}^L$. Conditioned on any $\boldsymbol{\lambda}$, the first condition holds w.p. $P^{-2}$ over $(u, v)$. Let $r := \mathrm{rank}_{\mathbb{F}_p}(\{\mathbf{d}, \mathbf{d}'\}) \in \{0, 1, 2\}$. For each of the $d$ independent uniform rows $\ell_m \in \mathbb{F}_p^L$ of $\boldsymbol{\lambda}$, the linear map $\ell_m \mapsto (\ell_m \cdot \mathbf{d}, \ell_m \cdot \mathbf{d}') \in \mathbb{F}_p^2$ is uniform on its $r$-dimensional image (size $p^r$), hitting $(0, 0)$ w.p. $p^{-r}$. Hence $\Pr[\boldsymbol{\lambda} \mathbf{d} = 0 \land \boldsymbol{\lambda} \mathbf{d}' = 0] = p^{-rd} = P^{-r}$, and the pair contributes $P^{-2-r}$ to $\mathbb{E}[W^2]$.

Classify ordered pairs of valid pairs by $r \in \{0, 1, 2\}$:
- **$r = 0$:** $\mathbf{d} \equiv \mathbf{d}' \equiv \mathbf{0} \pmod p$. Since every entry lies in $\{-1, 0, 1\}$ and $\pm 1 \not\equiv 0 \pmod p$ for **all** primes $p \ge 2$, we have $\mathbf{d} = \mathbf{d}' = \mathbf{0}$ over $\mathbb{Z}$, i.e., $(x', y') = (x, y)$. Total contribution: $K P^{-2} = \mathbb{E}[W]$.
- **$r = 1$:** Fix $(x, y)$, and suppose $(x', y')$ has rank $1$ with $(x, y)$.
  - If $\mathbf{d} = \mathbf{0}$ or $\mathbf{d}' = \mathbf{0}$, then $x' = x$ or $y' = y$, giving at most $2 \binom{L - t}{t}$ valid pairs $(x', y')$.
  - Otherwise $\mathbf{d} \neq \mathbf{0}$ and $\mathbf{d}' \neq \mathbf{0}$ with $\mathbf{d}' \equiv \lambda \mathbf{d} \pmod p$ for some $\lambda \in \mathbb{F}_p^\times$. Pick any coordinate $i$ with $d_i \in \{+1, -1\}$; then $d'_i \in \{+1, -1\}$ and $d'_i \equiv \lambda d_i \pmod p$ forces $\lambda \in \{+1, -1\} \subseteq \mathbb{F}_p^\times$.
    - If $p \ge 3$ and $\lambda = +1$: rearranging gives $\mathbf{1}_x - \mathbf{1}_y \equiv \mathbf{1}_{x'} - \mathbf{1}_{y'} \pmod p$. Because $x \cap y = x' \cap y' = \emptyset$, both vectors have entries in $\{-1, 0, 1\}$, and since $p \ge 3$ the three residues $-1, 0, 1$ are distinct modulo $p$. Thus $\mathbf{1}_x - \mathbf{1}_y = \mathbf{1}_{x'} - \mathbf{1}_{y'}$ over $\mathbb{Z}$, forcing $x = x'$ and contradicting $\mathbf{d} \neq \mathbf{0}$.
    - If $p = 2$ (where $+1 \equiv -1 \pmod 2$) or ($p \ge 3$ and $\lambda = -1$): rearranging gives $\mathbf{1}_x + \mathbf{1}_y \equiv \mathbf{1}_{x'} + \mathbf{1}_{y'} \pmod p$. Because $x \cap y = x' \cap y' = \emptyset$, both vectors equal $\mathbf{1}_{x \cup y}, \mathbf{1}_{x' \cup y'} \in \{0, 1\}^L$, and since $0 \not\equiv 1 \pmod p$ for **all** primes $p \ge 2$, this forces $x' \cup y' = x \cup y$! Thus $(x', y')$ is one of the $\binom{2t}{t}$ valid pairs with union $x \cup y$.
  Hence every $(x, y)$ has rank $1$ with at most $\nu := 2 \binom{L - t}{t} + \binom{2t}{t}$ valid pairs $(x', y')$. Total contribution: at most $K \nu P^{-3} = \mathbb{E}[W]^2 \cdot \frac{\nu P}{K}$. Using $K = \binom{L}{t}\binom{L-t}{t} = \binom{L}{2t}\binom{2t}{t}$, $P \le \sqrt{K} \le \binom{L}{t}$, and $P \le \frac{1}{4}\binom{L}{2t}$, we obtain
  $$\frac{\nu P}{K} \;=\; \frac{2 P}{\binom{L}{t}} + \frac{P}{\binom{L}{2t}} \;\le\; 2 + \frac{1}{4} \;=\; \frac{9}{4}.$$
- **$r = 2$:** At most $K^2$ ordered pairs, contributing at most $K^2 P^{-4} = \mathbb{E}[W]^2$.

Summing all three terms (and using $\mathbb{E}[W] \le \mathbb{E}[W]^2$ since $\mathbb{E}[W] \ge 1$) yields $\mathbb{E}[W^2] \le (1 + \frac{9}{4} + 1) \mathbb{E}[W]^2 = \frac{17}{4} \mathbb{E}[W]^2$. $\square$

### Lemma 5 (2-Copy $\mathbb{F}_p^d$ Linear-Dependence Spoiler Lemma)

*Let $p \ge 2$ be prime, $D_0 \ge 2$, $4t \le L$, $P := p^d$, and suppose $P^2 \le K < p^2 P^2$ and $\binom{2t}{t} \le P \le \frac{1}{4}\binom{L}{2t}$. Let $A, B \subseteq \mathbb{F}_p^{D_0}$ be sets and fix $(a, b) \in A \times B$ with $c := a + b$. On the ground set $[2L]$ (two copies of $[L]$, identifying $X \subseteq [2L]$ with $(x_0, x_1)$ and writing $\binom{[L]}{t}^2$ for sets with $|x_0| = |x_1| = t$): for each copy $j \in \{0, 1\}$, sample independent uniform $H_j \in \mathbb{F}_p^{d \times D_0}$, $\boldsymbol{\lambda}_j \in \mathbb{F}_p^{d \times L}$, and $\alpha_j, \beta_j \in \mathbb{F}_p^d$, and define*
$$\mathcal{X}(a') := \Big\{X \in \binom{[L]}{t}^2 : \boldsymbol{\lambda}_j(x_j) = H_j a' + \alpha_j \;\forall j \in \{0,1\}\Big\},$$
$$\mathcal{Y}(b') := \Big\{Y \in \binom{[L]}{t}^2 : \boldsymbol{\lambda}_j(y_j) = H_j b' + \beta_j \;\forall j \in \{0,1\}\Big\},$$
$$\mathcal{Z}(c') := \Big\{Z \in \binom{[L]}{2t}^2 : \boldsymbol{\lambda}_j(z_j) = H_j c' + \alpha_j + \beta_j \;\forall j \in \{0,1\}\Big\}.$$
*Call $(a', X', b', Y')$ a **representation at $Z$** if $X' \in \mathcal{X}(a')$, $Y' \in \mathcal{Y}(b')$, and $X' \sqcup Y' = Z$ (which implies $Z \in \mathcal{Z}(a' + b')$). Let $\mathcal{C}$ be the event that $(a, b)$ is represented at some $Z \in \mathcal{Z}(c)$, and let $N$ be the number of pairs of representations $(a, X, b, Y)$ and $(a', X', b', Y')$ at the same set $Z$ with $a' + b' \neq c$. Then:*
1. *$\Pr[\mathcal{C}] \ge \left(\frac{4}{17}\right)^2 > \frac{1}{25}$.*
2. *$\mathbb{E}[N] \le \frac{p^8 |A|\, |B|}{\binom{L}{2t}^2} + \frac{4 p^4 (|A| + (p - 1)|B|)}{P^2}$.*

*Proof.*
(1) For each copy $j \in \{0, 1\}$, conditioned on any $H_j$, the pair $(H_j a + \alpha_j, H_j b + \beta_j)$ is uniform on $\mathbb{F}_p^d \times \mathbb{F}_p^d$ and independent of $\boldsymbol{\lambda}_j$. By Lemma 4, copy $j$ contains a valid pair $(x_j, y_j)$ representing $(a, b)$ w.p. $\ge \frac{4}{17}$. By independence of copies $0$ and $1$, $\Pr[\mathcal{C}] \ge (\frac{4}{17})^2 = \frac{16}{289} > \frac{1}{25}$.

(2) Fix any false pair $(a', b') \in A \times B$ with $a' + b' \neq c$, write $\Delta_a := a' - a$ and $\Delta_b := b' - b$ (so $(\Delta_a, \Delta_b) \neq (0, 0)$ and $\Delta_a + \Delta_b \neq 0$), and fix any $X, Y, X', Y'$ such that for both $j \in \{0, 1\}$, $(x_j, y_j)$ and $(x'_j, y'_j)$ are valid pairs with the same union $z_j = x_j \sqcup y_j = x'_j \sqcup y'_j$. Because $\boldsymbol{\lambda}_j(x'_j) + \boldsymbol{\lambda}_j(y'_j) = \boldsymbol{\lambda}_j(z_j) = \boldsymbol{\lambda}_j(x_j) + \boldsymbol{\lambda}_j(y_j)$, both $(a, X, b, Y)$ and $(a', X', b', Y')$ are representations at $Z$ **if and only if**, for both $j \in \{0, 1\}$:
$$\boldsymbol{\lambda}_j(x_j) = H_j a + \alpha_j, \qquad \boldsymbol{\lambda}_j(y_j) = H_j b + \beta_j, \qquad \boldsymbol{\lambda}_j(x'_j) - \boldsymbol{\lambda}_j(x_j) = H_j \Delta_a, \qquad H_j(\Delta_a + \Delta_b) = 0.$$
Conditioned on any $(H_j, \boldsymbol{\lambda}_j)$, the uniform shifts $\alpha_j, \beta_j$ satisfy the first two equations w.p. $P^{-2}$. For the remaining two equations in a single copy $j$:
- **If $x'_j = x_j$:** the remaining event is $\{H_j \Delta_a = 0 \land H_j \Delta_b = 0\}$.
  - If $\Delta_a, \Delta_b$ are linearly **dependent** over $\mathbb{F}_p$ (Cases **D1**: $\Delta_a = 0, \Delta_b \neq 0$; **D2**: $\Delta_b = 0, \Delta_a \neq 0$; **D3**: $\Delta_a = \lambda \Delta_b$ with $\lambda \in \mathbb{F}_p \setminus \{0, -1\}$, noting **D3 is empty for $p = 2$**), this equals $\{H_j v = 0\}$ for a nonzero vector $v$, which holds w.p. $P^{-1}$.
  - If $\Delta_a, \Delta_b$ are linearly **independent** over $\mathbb{F}_p$ (Case **I**), this holds w.p. $P^{-2}$.
- **If $x'_j \neq x_j$:** then $\mathbf{1}_{x'_j} - \mathbf{1}_{x_j} \in \{-1, 0, 1\}^L \setminus \{\mathbf{0}\}$, so $\boldsymbol{\lambda}_j(x'_j) - \boldsymbol{\lambda}_j(x_j)$ is uniform on $\mathbb{F}_p^d$ and independent of $H_j$. Thus, conditioned on any $H_j$ satisfying $H_j(\Delta_a + \Delta_b) = 0$ (which holds w.p. $P^{-1}$ since $\Delta_a + \Delta_b \neq 0$), the third equation holds w.p. $P^{-1}$. Total probability: $P^{-2}$ in **all** four cases!

For each copy $j$, there is $1$ choice of $(x'_j, y'_j)$ with $x'_j = x_j$ and $\binom{2t}{t} - 1$ choices with $x'_j \neq x_j$; there are $K^2$ choices of $(X, Y)$ overall. By independence of copies $0$ and $1$:
- For each **dependent** pair (`D1`: $\le |B|$ pairs; `D2`: $\le |A|$ pairs; `D3`: $\le (p - 2)|B|$ pairs — total at most $|A| + (p - 1)|B|$ pairs): contribution is at most
  $$\frac{K^2}{P^4} \left(\frac{1}{P} + \frac{\binom{2t}{t} - 1}{P^2}\right)^2 \;\le\; \left(\frac{K}{P^2}\right)^2 \cdot \frac{4}{P^2} \;<\; \frac{4 p^4}{P^2}$$
  (using $\binom{2t}{t} \le P$ and $K / P^2 < p^2$).
- For each **independent** pair (`I`: at most $|A|\, |B|$ pairs): contribution is at most
  $$\frac{K^2}{P^4} \left(\frac{\binom{2t}{t}}{P^2}\right)^2 \;=\; \left(\frac{K}{P^2}\right)^4 \cdot \frac{1}{\binom{L}{2t}^2} \;<\; \frac{p^8}{\binom{L}{2t}^2}$$
  (using $K = \binom{L}{2t}\binom{2t}{t}$, so $\binom{2t}{t}/P^2 = (K/P^2)/\binom{L}{2t}$, and $K/P^2 < p^2$).

Summing over all false pairs $(a', b')$ by linearity of expectation proves (2). $\square$

---

## 3. Full Algorithm & Proof of Theorem 1 and Corollary 2

### Algorithm (for $5$-SUM over $\mathbb{F}_p^D$; $3$-SUM changes noted in brackets)

Fix prime $p \ge 2$, confidence constant $c \ge 1$, and rationals
$$\rho := \frac{409}{1000}, \quad \theta := \frac{404}{1000}, \quad \gamma_L := \frac{3}{2} \qquad \Big[\text{for } 3\text{-SUM: }\rho := \frac{157}{1000},\; \theta := \frac{147}{1000},\; \gamma_L := 1\Big].$$
Given $L_1, \dots, L_5 \subseteq \mathbb{F}_p^D$ of size $\le n$:

1. **Base case:** If any list is empty, return `NO`. If $n < n_0(p, c)$ (chosen below), check all $\le n^5 = O_{p,c}(1)$ tuples directly in $O_{p,c}(D)$ time.
2. **Dimension reduction & deduplication:** Apply Lemma 2 to obtain $L_1', \dots, L_5' \subseteq \mathbb{F}_p^{D_0}$. Enumerate and deduplicate $A := L_1' + L_2'$, $B := L_3'$, $C := -(L_4' + L_5')$ ($|A|, |C| \le n^2$, $|B| \le n$) [for $3$-SUM: $A := L_1', B := L_2', C := -L_3'$ with $|A|, |B|, |C| \le n$], storing one representative index tuple per vector and keeping $A$ sorted for $O(\log n)$ binary search.
3. **Parameters:** Let $L$ be the least integer such that $t := \lfloor \rho L / 2 \rfloor$ satisfies $\binom{L}{2t} \ge 16 p^4 n^{\gamma_L}$. Set $K := \binom{L}{2t} \binom{2t}{t}$, let $d \ge 1$ be the largest integer such that $p^{2d} \le K$, and put $P := p^d$ and $s := \lfloor 2 \theta L \rfloor$. Set $T := \lceil 100(c + 2) \ln n \rceil$ and $K_1 := \lceil (c + 6) \log_p n \rceil$ [for $3$-SUM: $K_1 := \lceil (c + 5) \log_p n \rceil$].
4. **Trials:** Repeat up to $T$ independent trials:
   - For each copy $j \in \{0, 1\}$, sample uniform $H_j \in \mathbb{F}_p^{d \times D_0}$, $\boldsymbol{\lambda}_j \in \mathbb{F}_p^{d \times L}$, and $\alpha_j, \beta_j \in \mathbb{F}_p^d$. Compute $\boldsymbol{\lambda}_j(x)$ for all $x \in \binom{[L]}{t}$ and all $z \in \binom{[L]}{2t}$ and group them in tables indexed by $\mathbb{F}_p^d$ (size $P$).
   - **Deterministic size cap (before materializing products):** Put $E_X := |A| \binom{L}{t}^2 / P^2$, $E_Y := |B| \binom{L}{t}^2 / P^2$, and $E_Z := |C| \binom{L}{2t}^2 / P^2$. First compute the exact sizes $|\mathcal{X}(a)| = |\mathrm{grp}_t^{(0)}[H_0 a + \alpha_0]| \cdot |\mathrm{grp}_t^{(1)}[H_1 a + \alpha_1]|$ for all $a \in A$, and analogously $|\mathcal{Y}(b)|$ ($b \in B$) and $|\mathcal{Z}(c)|$ ($c \in C$), in deterministic $O(|A| + |B| + |C|)$ word operations (time $O((|A| + |B| + |C|) d D_0)$ to evaluate $H_j$). If $\sum_a |\mathcal{X}(a)| > 300 E_X$ or $\sum_b |\mathcal{Y}(b)| > 300 E_Y$ or $\sum_c |\mathcal{Z}(c)| > 300 E_Z$, abort this trial immediately and proceed to the next trial. **Only if all three caps pass**, materialize the Cartesian products $\mathcal{X}(a)$ ($a \in A$), $\mathcal{Y}(b)$ ($b \in B$), and $\mathcal{Z}(c)$ ($c \in C$) in deterministic time $O(E_X + E_Y + E_Z)$.
   - Define $f_0(X) := |\{a \in A : X \in \mathcal{X}(a)\}|$ and $g_0(Y) := |\{b \in B : Y \in \mathcal{Y}(b)\}|$ on $\binom{[2L]}{2t}$. Run Lemma 3 (with $m = 2L$, $r = 2t$, cutoff $s$, sharing $\mathcal{L}_{\le s}$ and $\mathcal{U}_{> s}(Z)$) to compute $\sigma(Z) := (f_0 \star g_0)(Z)$ for every $c \in C$ and every $Z \in \mathcal{Z}(c)$.
   - **Exact $\mathbb{Z}/p\mathbb{Z}$ linear-character check:** Sample $K_1$ independent uniform $\eta_1, \dots, \eta_{K_1} \in \mathbb{F}_p^{D_0}$. For each $q \in [K_1]$ and $u, v \in \mathbb{F}_p$, define $f_{q, u}(X) := |\{a \in A : X \in \mathcal{X}(a) \land \langle \eta_q, a \rangle \equiv u \pmod p\}|$ and $g_{q, v}(Y) := |\{b \in B : Y \in \mathcal{Y}(b) \land \langle \eta_q, b \rangle \equiv v \pmod p\}|$. Compute all $p^2$ trimmed convolutions $(f_{q, u} \star g_{q, v})(Z)$ via Lemma 3 (reusing the same $\mathcal{L}_{\le s}, \mathcal{U}_{> s}(Z)$) for every queried $(c, Z)$ with $\sigma(Z) > 0$.
   - If there exists any $(c, Z)$ with $\sigma(Z) > 0$ and
     $$\sum_{\substack{u, v \in \mathbb{F}_p \\ u + v \equiv \langle \eta_q, c \rangle \pmod p}} (f_{q, u} \star g_{q, v})(Z) \;=\; \sigma(Z) \qquad \text{for all } q \in \{1, \dots, K_1\},$$
     **immediately exit the trial loop**, scan every $b \in B$ looking up $c - b$ in sorted $A$ ($O(|B| \log n) = \widetilde{O}(n)$ time), retrieve the representative $5$-tuple $(x_1, \dots, x_5) \in \prod_{i=1}^5 L_i$ (if found), verify $\sum_{i=1}^5 x_i = 0$ in $\mathbb{F}_p^D$ in $O(D)$ time, and **return `YES` (with witness) if valid, or `NO` otherwise**.
5. If all $T$ trials finish with no passing $(c, Z)$, return `NO`.

### Proof of Correctness

1. **Unconditional zero false positives:** The algorithm returns `YES` only after explicitly verifying $\sum_{i=1}^5 x_i = 0$ in $\mathbb{F}_p^D$ (in Step 1 or Step 4). False-positive probability is identically $0$.

2. **Parameter validity for Lemma 4 & Lemma 5:** By Lemma 1(2) and the choice of $L$, for $n \ge n_0(p)$ we have $16 p^4 n^{\gamma_L} \le \binom{L}{2t} \le \frac{64}{\rho^2} p^4 n^{\gamma_L}$. By Lemma 1(1) and $2t/L \le \rho < 1/2$, we have $\frac{2^{L H(2t/L)}}{L + 1} \le \binom{L}{2t} \le 2^{L H(2t/L)} \le 2^{L H(\rho)}$; since $0 \le \rho - \frac{2t}{L} < \frac{2}{L}$ and $H'$ is bounded on $[\rho/2, \rho]$ (for $L \ge 4/\rho$), the Mean Value Theorem gives $L H(2t/L) = L H(\rho) - O_\rho(1)$, so $L = \frac{\gamma_L}{H(\rho)} \log_2 n + O_p(\log\log n)$. Also $4t \le 2 \rho L < L$ and $2t \le s < 4t$ (since $\rho / 2 < \theta < \rho < \frac{1}{2}$). Since $\binom{2t}{t} \le 2^{2t} \le 2^{\rho L} = n^{\gamma_L \rho / H(\rho) + o(1)}$ and $\rho / H(\rho) < 0.42 < 1$ (for `5-SUM`; $< 0.25 < 1$ for `3-SUM`), we have $\binom{2t}{t} \le \min(P, \frac{1}{16}\binom{L}{2t})$ for all $n \ge n_0(p)$. By choice of $d$, $P^2 \le K < p^2 P^2$, hence $P \le \sqrt{K} \le \frac{1}{4} \binom{L}{2t}$ and $P^2 > K / p^2 = \Omega_p(n^{\gamma_L (1 + \rho / H(\rho))} / \sqrt{L}) = \Omega_p(n^{2.12})$ (for `5-SUM`; $\Omega_p(n^{1.24})$ for `3-SUM`).

3. **One-sided completeness ($\ge 1 - n^{-c}$):** Assume the instance is a `YES` instance.
   - By Lemma 2, $\Pr[\neg \mathcal{E}_0] \le \frac{1}{4} n^{-c}$.
   - Fix any trial $r \in \{1, \dots, T\}$. Condition on any outcome of $(H_j, \boldsymbol{\lambda}_j, \alpha_j, \beta_j)$ passing the deterministic size cap; then $\sum_c |\mathcal{Z}(c)| \le 300 E_Z \le 300 n^2 \cdot \frac{(64/\rho^2)^2 p^8 n^3}{P^2} = O_p(n^{2.88}) \le n^3$ (for `3-SUM`: $O_p(n^{1.76}) \le n^2$). For any fixed queried $(c, Z)$ whose representations at $Z$ include at least one pair $(a', b')$ with $a' + b' \neq c$ in $\mathbb{F}_p^{D_0}$: for each independent uniform $\eta_q \in \mathbb{F}_p^{D_0}$, the check sum counts a subset of the representations at $Z$, so it equals $\sigma(Z)$ only if $\langle \eta_q, a' + b' - c \rangle \equiv 0 \pmod p$, which occurs w.p. $p^{-1}$. Hence $(c, Z)$ passes all $K_1$ checks w.p. at most $p^{-K_1} \le n^{-(c+6)}$ (for `3-SUM`: $n^{-(c+5)}$). Union bound over all $\le T n^3$ (for `3-SUM`: $T n^2$) queried pairs $(c, Z)$ across all $T = O_c(\log n)$ trials gives probability $\mathcal{B}_{\mathrm{fp}}$ that any bad $(c, Z)$ ever triggers early exit at most $T n^{-(c+3)} \le \frac{1}{4} n^{-c}$ (for large $n$).
   - Conditioned on $\mathcal{E}_0 \cap \neg \mathcal{B}_{\mathrm{fp}}$, if **any** trial produces a passing $(c, Z)$, then $c \in A + B$, so the deterministic `c - b in A` scan finds $(a, b) \in A \times B$ with $a + b = c$, $\mathcal{E}_0$ guarantees the original 5-tuple sums to $0$ in $\mathbb{F}_p^D$, and the algorithm returns `YES`!
   - Fix one true triple $(a, b, c) \in A \times B \times C$ with $a + b = c$ (exists under $\mathcal{E}_0$). In each single trial, Lemma 5 gives $\Pr[\mathcal{C}] > \frac{1}{25}$ and
     $$\mathbb{E}[N] \;\le\; \frac{p^8 n^3}{\binom{L}{2t}^2} + \frac{4 p^4 (n^2 + (p - 1) n)}{P^2} \;\le\; \frac{1}{256} + O_p(n^{-0.12}) \;\le\; \frac{1}{50}$$
     for all $n \ge n_0(p)$ (using $\binom{L}{2t} \ge 16 p^4 n^{3/2}$ and $P^2 = \Omega_p(n^{2.12})$; for `3-SUM`: $\binom{L}{2t} \ge 16 p^4 n$ and $P^2 = \Omega_p(n^{1.24})$ gives $\mathbb{E}[N] \le \frac{1}{256} + O_p(n^{-0.24}) \le \frac{1}{50}$).
     By Markov's inequality on $N$ and on the three size caps ($\sum_a |\mathcal{X}(a)|, \sum_b |\mathcal{Y}(b)|, \sum_c |\mathcal{Z}(c)|$, each exceeding $300\times$ its expectation w.p. $\le \frac{1}{300}$), a single trial both avoids aborting **and** satisfies $\mathcal{C} \cap \{N = 0\}$ with probability at least
     $$\frac{1}{25} - \frac{1}{50} - \frac{3}{300} \;=\; \frac{1}{100}.$$
     When $\mathcal{C} \cap \{N = 0\}$ holds, there is some $Z \in \mathcal{Z}(c)$ with $\sigma(Z) > 0$ whose every representation has $a' + b' = c$, so $(c, Z)$ passes all $K_1$ checks deterministically!
   - Across $T = \lceil 100(c + 2) \ln n \rceil$ independent trials, $\Pr[\text{all } T \text{ trials fail}] \le (99/100)^T \le e^{-T/100} \le n^{-(c+2)} \le \frac{1}{4} n^{-c}$.
   - Union bound: total failure probability on any `YES` instance is at most $\frac{1}{4} n^{-c} + \frac{1}{4} n^{-c} + \frac{1}{4} n^{-c} = \frac{3}{4} n^{-c} < n^{-c}$.

### Proof of Deterministic Worst-Case Running Time

All parameters $D_0, L, t, s, d, T, K_1$ are $O_{p,c}(\log n)$, and all convolution intermediates have bit-length $O_{p,c}(\log n)$ ($O_{p,c}(1)$ machine words). Step 2 takes $\widetilde{O}(n D) + \widetilde{O}(n^2)$ (for `3-SUM`: $\widetilde{O}(n D) + \widetilde{O}(n)$). The early-exit witness lookup + verification runs **at most once**, taking $\widetilde{O}(n) + O(D)$ time.

In each of the $T = O_c(\log n)$ trials, grouping $\binom{[L]}{t}$ and $\binom{[L]}{2t}$ takes $\widetilde{O}(\binom{L}{2t} + P) = \widetilde{O}(n^{1.5})$ (`3-SUM`: $\widetilde{O}(n)$). Because of the deterministic $300\times$ cap, Lemma 3 (run $O_{p,c}(\log n)$ times for $\sigma$ and $K_1 p^2$ character convolutions) takes total time per trial:
$$\widetilde{O}\!\left(E_X + E_Y + \binom{2L}{\le s} + E_Z \cdot \binom{4t}{> s}\right).$$
Using $L = \frac{\gamma_L}{H(\rho)} \log_2 n + O_p(\log\log n)$, $P^2 = \Omega_p(n^{\gamma_L(1 + \rho / H(\rho))} / \sqrt{L})$, and Lemma 1(1) (note $s \le 2 \theta L \le L$ and $4t - s \le 2t$, with $s / (4t) = \frac{\theta}{\rho} + O(1/L)$, and $H(1 - x) = H(x)$):
- $E_X + E_Y = \widetilde{O}\!\left(n^{\max(a, b) + \gamma_L (2 H(\rho/2) / H(\rho) - 1 - \rho / H(\rho))}\right)$,
- $\binom{2L}{\le s} \le 2^{2 L H(\theta)} = \widetilde{O}\!\left(n^{2 \gamma_L H(\theta) / H(\rho)}\right)$,
- $E_Z \cdot \binom{4t}{> s} \le \widetilde{O}\!\left(n^{c_{\mathrm{exp}} + \gamma_L (1 - \rho / H(\rho)) + 2 \gamma_L \rho H(\theta / \rho) / H(\rho)}\right)$,

where $(a, b, c_{\mathrm{exp}}, \gamma_L) = (2, 1, 2, \frac{3}{2})$ for $5$-SUM and $(1, 1, 1, 1)$ for $3$-SUM.

In `verify.py` (Suite 1), using exact `fractions.Fraction` arithmetic and certified rational `atanh` Taylor bounds for $\ln$, we rigorously certify:
- **For $5$-SUM ($\rho = \frac{409}{1000}, \theta = \frac{404}{1000}, \gamma_L = \frac{3}{2}$):**
  - $2\gamma_L H(\theta) / H(\rho) \le \frac{299165}{100000} = 2.99165$,
  - $2 + \gamma_L(1 - \rho/H(\rho)) + 2\gamma_L \rho H(\theta/\rho)/H(\rho) \le \frac{299165}{100000} = 2.99165$,
  - $E_X + E_Y \le \widetilde{O}(n^{2.12})$, $2 \cdot p_{\mathrm{exp}} = \gamma_L(1 + \rho/H(\rho)) \ge 2.12 > 2$, $\rho / H(\rho) \le 0.42 < 1$,
  yielding total deterministic worst-case time $\widetilde{O}(n D) + O(n^{2.9917})$ (absorbing all $\widetilde{O}$ factors into $n^{0.00005}$!).
- **For $3$-SUM ($\rho = \frac{157}{1000}, \theta = \frac{147}{1000}, \gamma_L = 1$):**
  - $2\gamma_L H(\theta) / H(\rho) \le \frac{192090}{100000} = 1.92090$,
  - $1 + \gamma_L(1 - \rho/H(\rho)) + 2\gamma_L \rho H(\theta/\rho)/H(\rho) \le \frac{192090}{100000} = 1.92090$,
  - $E_X + E_Y \le \widetilde{O}(n^{1.02})$, $2 \cdot p_{\mathrm{exp}} \ge 1.25 > 1$, $\rho / H(\rho) \le 0.26 < 1$,
  yielding total deterministic worst-case time $\widetilde{O}(n D) + O(n^{1.9210})$ (absorbing all $\widetilde{O}$ factors into $n^{0.0001}$!).

*(Note: For $s = \lfloor 2\theta L \rfloor$ and $t = \lfloor \rho L / 2 \rfloor$, since $2\theta - \rho > 0$ we have $s \ge 2t$ for all sufficiently large $L$, and $4t - s - 1 \le 2\rho L - (2\theta L - 1) - 1 = 2(\rho - \theta)L \le 2t$. Hence by symmetry and Lemma 1(1), $\binom{4t}{> s} \le \binom{4t}{\le 4t - s - 1} \le 2^{4t H((4t - s - 1)/(4t))}$. Because $4t \ge 2\rho L - 4$, we have $\frac{4t - s - 1}{4t} \le \frac{1 - \theta/\rho}{1 - 2/(\rho L)} = (1 - \frac{\theta}{\rho}) + O(1/L) < \frac{1}{2}$ for large $L$; since $H$ is continuously differentiable with bounded derivative on any compact subset of $(0, 1)$, and $1 - \frac{\theta}{\rho} \in (0, \frac{1}{2})$ (explicitly $\frac{5}{409}$ for $5$-SUM and $\frac{10}{157}$ for $3$-SUM), the Mean Value Theorem gives $4t\, H((4t - s - 1)/(4t)) \le 4t\, H(1 - \theta/\rho) + O(1) \le 2\rho L\, H(\theta/\rho) + O(1)$, so $\binom{4t}{> s} = O(2^{2\rho L H(\theta/\rho)})$!)* $\square$
