# Tight $\Theta(N^{2/3})$ Quantum Query Complexity for Modified Element Distinctness

## 1. Problem Statement and Main Results

### 1.1 Primary-Source Open Problem

In Andris Ambainis, *"Polynomial Degree and Lower Bounds in Quantum Complexity: Collision and Element Distinctness with Small Range"*, *Theory of Computing* **1**(3):37–46 (2005) (`DOI:10.4086/toc.2005.v001a003`; `arXiv:quant-ph/0305179v3`, `main.tex` §4, Open Problem 1, L632–655), Ambainis poses the following open problem:

> **1. Modified element distinctness problem.** Say we are given $f : [N] \to [N]$ and we are promised that either $f$ is one-to-one or there are $i, j, k$ such that $f(i) = f(j) = f(k)$. We would like to know which of these two is the case. What is the quantum query complexity of this problem?
>
> The problem is quite similar to element distinctness in which we have to distinguish one-to-one function from one having $f(i) = f(j)$ for some $i, j$ with $i \neq j$. The known $O(N^{2/3})$ quantum algorithm still applies, but the $\Omega(N^{2/3})$ quantum lower bound of [AS] (by a reduction from the collision problem) breaks down. The best lower bound that we can prove is $\Omega(N^{1/2})$ by a reduction from Grover's search. Improving this bound to $\Omega(N^{2/3})$ is an open problem.

*(Explicit scope note on the polynomial-degree remark in L646–655.)* In the third paragraph of Open Problem 1, Ambainis also asks about the minimum approximate polynomial degree $\widetilde{\deg}$ in his symmetric $(z_1, \dots, z_N)$ representation ($Q(1, \dots, 1) \in [1-\varepsilon, 1]$, $Q(z) \in [0, \varepsilon]$ whenever $\sum_i z_i = N$ and $\max_i z_i \ge 3$, and $Q(z) \in [0, 1]$ whenever $\sum_i z_i = N$). In this document we **completely and unconditionally resolve the quantum query complexity** of Ambainis's Open Problem 1 — proving $Q_2 = \Theta(N^{2/3})$ for the exact minimal range $f : [N] \to [N]$ and every range size $M \ge N$, and more generally $Q_2(\operatorname{ModED}_{N, M}^{(r)}) = \Theta_r(N^{2/3})$ for every fixed $r \ge 2$ (with an explicit non-asymptotic adversary bound $\mathrm{Adv}^\pm \ge \lfloor N^{2/3} \rfloor / (5r)$ valid even for growing $r = O(N^{2/3})$) — via an explicit real $(\mathbb{S}_N \times \mathbb{S}_\Sigma)$-invariant negative-weight adversary matrix. Because the negative-weight adversary method does not imply an approximate polynomial degree lower bound, whether $\widetilde{\deg}(\operatorname{ModED}_N) = \Omega(N^{2/3})$ remains a separate open question in polynomial approximation theory.

### 1.2 Formal Definitions

For integers $N \ge 1$, $M \ge N$, and $2 \le r \le N$, write $[N] := \{1, \dots, N\}$ and $\Sigma := [M]$.

**Definition 1 ($r$-Modified Element Distinctness $\operatorname{ModED}_{N, M}^{(r)}$).**
Let $\mathcal{D}^{(r)}_{N, M} := \mathcal{D}_0^{\mathrm{all}} \cup \mathcal{D}_1^{\mathrm{all}} \subseteq \Sigma^N$, where:
- $\mathcal{D}_0^{\mathrm{all}} := \{y \in \Sigma^N : y_i \neq y_j \text{ for all } i \neq j\}$ is the set of one-to-one functions $f : [N] \to [M]$;
- $\mathcal{D}_1^{\mathrm{all}} := \{x \in \Sigma^N : \exists\, S \subseteq [N],\, |S| = r,\, x_i = x_j \text{ for all } i, j \in S\}$ is the set of functions containing at least one $r$-collision.

The promise decision problem $\operatorname{ModED}_{N, M}^{(r)} : \mathcal{D}^{(r)}_{N, M} \to \{0, 1\}$ evaluates to $0$ on $\mathcal{D}_0^{\mathrm{all}}$ and $1$ on $\mathcal{D}_1^{\mathrm{all}}$. Ambainis's Modified Element Distinctness problem is the case $r = 3, M = N$, denoted $\operatorname{ModED}_{N, N} := \operatorname{ModED}_{N, N}^{(3)}$.

We denote by $Q_2(p)$ the bounded-error (error probability at most $1/3$) quantum query complexity of a partial Boolean function $p : \mathcal{D} \to \{0, 1\}$ ($\mathcal{D} \subseteq \Sigma^N$) with standard oracle access $O_z |i, b, w\rangle = |i, (b + z_i) \bmod M, w\rangle$.

**Definition 2 (Negative-Weight Adversary Bound, Høyer–Lee–Špalek 2007).**
Let $p : \mathcal{D} \to \{0, 1\}$ ($\mathcal{D} \subseteq \Sigma^N$) with $\mathcal{D}_b := p^{-1}(b)$ for $b \in \{0, 1\}$. An *adversary matrix* for $p$ is a nonzero real $|\mathcal{D}_1| \times |\mathcal{D}_0|$ matrix $\Gamma$ with rows indexed by $\mathcal{D}_1$ and columns indexed by $\mathcal{D}_0$. For each $i \in [N]$, let $\Delta_i \in \{0, 1\}^{\mathcal{D}_1 \times \mathcal{D}_0}$ be the difference matrix with entries $\Delta_i[\![x, y]\!] = 1$ if $x_i \neq y_i$ and $0$ if $x_i = y_i$. The *negative-weight adversary bound* is
$$\mathrm{Adv}^\pm(p) := \max_{\Gamma \neq 0} \frac{\|\Gamma\|}{\max_{i \in [N]} \|\Delta_i \circ \Gamma\|},$$
where $\|\cdot\|$ is the spectral (operator $2$-to-$2$) norm and $\circ$ denotes the entrywise (Hadamard) product. By Høyer–Lee–Špalek (*STOC 2007*, Theorem 2; Lee–Mittal–Reichardt–Špalek–Szegedy, *FOCS 2011*),
$$Q_2(p) = \Omega\!\big(\mathrm{Adv}^\pm(p)\big)$$
with a universal constant independent of $N$, $M$, and $r$. Moreover, restricting $p$ to any sub-promise $\mathcal{D}_0 \subseteq \mathcal{D}_0^{\mathrm{all}}$, $\mathcal{D}_1 \subseteq \mathcal{D}_1^{\mathrm{all}}$ can only decrease $\mathrm{Adv}^\pm$ and $Q_2$; in particular, viewing $[N]^N \subseteq [M]^N$ shows $\mathrm{Adv}^\pm(\operatorname{ModED}_{N, M}^{(r)}) \ge \mathrm{Adv}^\pm(\operatorname{ModED}_{N, N}^{(r)})$ for every $M \ge N$.

### 1.3 Main Theorem and Corollary

**Theorem 1 (Small-Range Adversary Lower Bound for $1$-to-$1$ vs. $r$-Collision).**
*For every integer $r \ge 2$, every integer $N \ge \max\!\big(216,\; \lceil 8 r^{3/2} \rceil\big)$, and every range size $M \ge N$,*
$$\mathrm{Adv}^\pm\!\big(\operatorname{ModED}_{N, M}^{(r)}\big) \;\ge\; \mathrm{Adv}^\pm\!\big(\operatorname{ModED}_{N, N}^{(r)}\big) \;\ge\; \frac{\lfloor N^{2/3} \rfloor}{5 r}.$$
*Consequently, for every fixed integer $r \ge 2$ and every $M \ge N$,*
$$Q_2\!\big(\operatorname{ModED}_{N, M}^{(r)}\big) = \Theta_r\!\big(N^{2/3}\big).$$

**Corollary 1 (Resolution of Ambainis's Open Problem 1 — Quantum Query Complexity).**
*For $r = 3$ and every range size $M \ge N$ — in particular for $f : [N] \to [N]$ — Ambainis's Modified Element Distinctness problem has bounded-error quantum query complexity*
$$Q_2\!\big(\operatorname{ModED}_{N, M}\big) = \Theta\!\big(N^{2/3}\big).$$

**Proof of Corollary 1 from Theorem 1.**
*Upper bound:* Every $x \in \mathcal{D}_1^{\mathrm{all}}$ contains a $3$-collision and therefore a $2$-collision, whereas every $y \in \mathcal{D}_0^{\mathrm{all}}$ is one-to-one. Hence Ambainis's Element Distinctness quantum walk algorithm (*SIAM J. Comput.* **37**(1):210–239, 2007) decides $\operatorname{ModED}_{N, M}$ in $O(N^{2/3})$ quantum queries.
*Lower bound:* For $r = 3$, $\max(216, \lceil 8 \cdot 3^{3/2} \rceil) = 216$ (since $8 \cdot 3^{3/2} < 42 < 216$). Theorem 1 gives $\mathrm{Adv}^\pm(\operatorname{ModED}_{N, M}) \ge \lfloor N^{2/3} \rfloor / 15$ for all $N \ge 216$, and trivially $Q_2 \ge 1$ for $3 \le N < 216$. The negative-weight adversary theorem therefore yields $Q_2(\operatorname{ModED}_{N, M}) = \Omega(N^{2/3})$. $\square$

### 1.4 Relation to Prior Work

1. **Large-range adversary embeddings (Belovs 2012, Špalek 2013).** Belovs (`arXiv:1204.5074`) constructed an $\Omega(N^{2/3})$ negative-weight adversary matrix for Element Distinctness ($r = 2$) using a Hamming-scheme embedding requiring alphabet size $M = \Omega(N^2)$. Špalek (`arXiv:1304.0845`) extended this embedding to orthogonal arrays, obtaining $\Omega(N^{2/3})$ for $k$-distinctness at $M \ge N^{k/(k-1)}$ (where typical negative inputs contain $\Theta(N^{(k-2)/(k-1)})$ collisions of size $2$, not one-to-one inputs; restricting columns to one-to-one inputs in his embedding would still require $M = \Omega(N^2)$). As highlighted by Belovs (2012) and Rosmanis (2014), Ambainis's polynomial range-reduction theorem (2005, Theorem 3.1) does not apply to adversary lower bounds, and Hamming-scheme embeddings fail at minimal range $M = N$ where the fraction of bijections in $[N]^N$ is $N!/N^N = e^{-\Theta(N)}$.
2. **Small-range Element Distinctness adversary (Rosmanis 2014).** Rosmanis (*CJTCS* 2014, `DOI:10.4086/cjtcs.2014.004`, `arXiv:1401.3826`) overcame the small-range barrier for $r = 2$, $M = N$ by working directly in the regular representation $\mathbb{R}[\mathbb{S}_N]$ of $\mathbb{S}_{[N]} \times \mathbb{S}_\Sigma$. Our proof generalizes this $\mathbb{S}_N \times \mathbb{S}_\Sigma$ framework from $r = 2$ to arbitrary $r$-collisions directly on $f : [N] \to [N]$ via the $(r-1)!$-to-$1$ isometry $J$ ($JJ^* = \Pi_{id_{\{2,\dots,r\}}}$), the $r$-collision operator $M_\eta = r \Pi_{\bar\eta_{[r]}, \bar\eta_1} \Pi_{id_{[r]}} - (r - 1)\Pi^{\bar\eta}_{\bar\eta_{[r]}}$, a two-line group-algebra identity for $T = \sum_{j=2}^r V_{(1j)}$, and a unified telescoping Young-orthogonal-form overlap lemma (Lemma 3).
3. **Recent collision/distinctness state-comparison and compressed-oracle bounds (2026).** Ambainis, Kokainis, and Vihrovs (`arXiv:2610.32693v3`, Nov 2026) give elementary state-difference proofs for $k$-distinctness using negative inputs with $\Theta(N)$ equality classes of every smaller size $2, \dots, k - 1$, and explicitly note in §5 that it is open how such arguments behave when smaller classes are absent. Peng, Hou, and Dong (`arXiv:2611.17804v1`, Nov 2026, *"Tight Quantum Query Bounds for Collision Finding over Arbitrary Bounded Types"*) establish $\Theta_{K, r}(\mathcal{Q}_r(\lambda))$ for the *search* problem of finding an $r$-collision in a single prescribed bounded type $\lambda$ via filtered compressed permutation oracles, which yields $\Omega(N^{2/3})$ for *finding* the unique triple in type $(1^{N-3}, 3)$ over any alphabet $q \ge N - 2$. However, `arXiv:2611.17804v1` does *not* resolve Ambainis's Open Problem 1 ($\operatorname{ModED}_{N, N}$): (i) it treats single-type *search*, not the *decision* problem of distinguishing $(1^N)$ from $(1^{N-3}, 3)$; (ii) the standard geometric $4$-way subset binary search reducing single-type search on $(1^{N-3}, 3)$ over $[N]$ to decision calls invokes the decision oracle on sub-domains $[N_t] \to [N]$ with *strictly larger* range $M = N > N_t$, so it does not imply $Q_2(\operatorname{ModED}_{N, N}) = \Omega(N^{2/3})$ at minimal range $M = N$; and (iii) it provides an asymptotic $\Theta_{K, r}$ search bound for fixed $r$ rather than an explicit real negative-weight adversary matrix $\mathrm{Adv}^\pm(\operatorname{ModED}_{N, N}^{(r)}) \ge \lfloor N^{2/3} \rfloor / (5r)$ valid for all $r \ge 2$.

---

## 2. Preliminaries

### 2.1 Elementary Hadamard Norm Bound

**Lemma 1.** *Let $\mathcal{U}, \mathcal{V}$ be finite-dimensional real inner product spaces with orthonormal bases indexed by finite sets $X \subseteq \Sigma^N$ and $Y \subseteq \Sigma^N$, respectively. For $i \in [N]$, define $\Delta_i[\![x, y]\!] := \mathbf{1}[x_i \neq y_i]$ and $\overline{\Delta}_i[\![x, y]\!] := \mathbf{1}[x_i = y_i]$. Then for every matrix $A \in \mathbb{R}^{X \times Y}$,*
$$\|\Delta_i \circ A\| \le 2 \|A\|.$$
*In particular, if $A, B \in \mathbb{R}^{X \times Y}$ satisfy $\Delta_i \circ A = \Delta_i \circ B$, then $\|\Delta_i \circ A\| \le 2 \|B\|$.*

**Proof.**
For each $s \in \Sigma$, let $\hat{P}_i^s$ be the orthogonal projector on $\mathcal{U}$ onto $\operatorname{span}\{|x\rangle : x_i = s\}$ and $\hat{Q}_i^s$ be the orthogonal projector on $\mathcal{V}$ onto $\operatorname{span}\{|y\rangle : y_i = s\}$. Then $\{\hat{P}_i^s\}_{s \in \Sigma}$ are pairwise orthogonal projectors summing to $I_{\mathcal{U}}$, $\{\hat{Q}_i^s\}_{s \in \Sigma}$ are pairwise orthogonal projectors summing to $I_{\mathcal{V}}$, and $\overline{\Delta}_i \circ A = \sum_{s \in \Sigma} \hat{P}_i^s A \hat{Q}_i^s$. For any unit vector $v \in \mathcal{V}$,
$$\|(\overline{\Delta}_i \circ A) v\|^2 = \sum_{s \in \Sigma} \|\hat{P}_i^s A \hat{Q}_i^s v\|^2 \le \sum_{s \in \Sigma} \|A\|^2 \|\hat{Q}_i^s v\|^2 = \|A\|^2.$$
Hence $\|\overline{\Delta}_i \circ A\| \le \|A\|$. Since $\Delta_i \circ A = A - \overline{\Delta}_i \circ A$, the triangle inequality gives $\|\Delta_i \circ A\| \le \|A\| + \|\overline{\Delta}_i \circ A\| \le 2\|A\|$. $\square$

### 2.2 Symmetric Group Representations on $\mathcal{Y} = \mathbb{R}[\mathbb{S}_N]$

Set $M = N$ and $\Sigma = [N]$. Let $\mathcal{D}_0 \subseteq [N]^N$ be the set of all $N!$ bijections $y = (y_1, \dots, y_N) : [N] \to [N]$, and let $\mathcal{Y} := \mathbb{R}^{\mathcal{D}_0}$ with orthonormal basis $\{|y\rangle : y \in \mathcal{D}_0\}$.

The symmetric groups $\mathbb{S}_{[N]}$ and $\mathbb{S}_\Sigma$ act on $[N]^N$ by
$$(z_\pi)_i := z_{\pi^{-1}(i)} \quad (\pi \in \mathbb{S}_{[N]}), \qquad (z^\tau)_i := \tau(z_i) \quad (\tau \in \mathbb{S}_\Sigma).$$
These actions commute: $(z_\pi)^\tau = (z^\tau)_\pi =: z_\pi^\tau$. Let $V_\pi$ and $V^\tau$ be the orthogonal permutation matrices on $\mathcal{Y}$ defined by $V_\pi |y\rangle = |y_\pi\rangle$ and $V^\tau |y\rangle = |y^\tau\rangle$, and write $V_\pi^\tau := V_\pi V^\tau = V^\tau V_\pi$. Note that $V_{\pi_1} V_{\pi_2} = V_{\pi_1 \pi_2}$, since $((y_{\pi_2})_{\pi_1})_i = (y_{\pi_2})_{\pi_1^{-1}(i)} = y_{\pi_2^{-1}(\pi_1^{-1}(i))} = y_{(\pi_1 \pi_2)^{-1}(i)}$, and $V_\pi^* = V_{\pi^{-1}}$.

Irreducible representations (irreps) of $\mathbb{S}_m$ over $\mathbb{R}$ are indexed by partitions (Young diagrams) $\rho \vdash m$. For any subset $A \subseteq [N]$ of size $m$ and any $\rho \vdash m$, let $\Pi_{\rho; A} \in \mathbb{R}[\mathbb{S}_A] \subseteq \mathrm{End}(\mathcal{Y})$ be the orthogonal projector onto the $\rho$-isotypical subspace of $\mathcal{Y}$ as an $\mathbb{S}_A$-module:
$$\Pi_{\rho; A} := \frac{\dim \rho}{m!} \sum_{\pi \in \mathbb{S}_A} \chi_\rho(\pi) V_\pi,$$
where $\chi_\rho$ is the integer-valued character of $\rho$ (so $\Pi_{\rho; A}$ is real symmetric). Identifying $y \in \mathcal{D}_0$ with a bijection in $\mathbb{S}_N$, we have $y_\pi = y \circ \pi^{-1}$ and $y^\tau = \tau \circ y$ (the commuting right and left regular actions of $\mathbb{S}_N$). By Wedderburn's decomposition of $\mathbb{R}[\mathbb{S}_N]$,
$$\mathcal{Y} \;\cong\; \bigoplus_{\lambda \vdash N} W_\lambda \otimes W_\lambda^*$$
as an $(\mathbb{S}_{[N]} \times \mathbb{S}_\Sigma)$-module, where $\mathbb{S}_{[N]}$ acts on $W_\lambda$ and $\mathbb{S}_\Sigma$ acts on $W_\lambda^*$. Consequently:
1. Every operator $B \in \mathbb{R}[\mathbb{S}_{[N]}]$ commutes with $V^\tau$ for all $\tau \in \mathbb{S}_\Sigma$ and acts on $W_\lambda \otimes W_\lambda^*$ as $\rho_\lambda(B) \otimes I_{\dim \lambda}$.
2. The $\mathbb{S}_\Sigma$-isotypical projector $\Pi^\lambda$ equals $\Pi_{\lambda; [N]}$ identically (as $\chi_\lambda(\pi^{-1}) = \chi_\lambda(\pi)$ is a class function), with $\operatorname{Tr}(\Pi_{\lambda; [N]}) = (\dim \lambda)^2$.
3. As an $(\mathbb{S}_{[2, N]} \times \mathbb{S}_\Sigma)$-module, $\mathcal{Y}$ is *multiplicity-free*: by the branching rule $\operatorname{Res}_{\mathbb{S}_{[2, N]}}^{\mathbb{S}_{[N]}} \lambda \cong \bigoplus_{\mu < \lambda} \mu$, every irrep $\mu \times \lambda$ ($\mu < \lambda$) appears in $\mathcal{Y}$ with multiplicity $1$, on a subspace of dimension $(\dim \mu)(\dim \lambda)$.

**Notation for Young diagrams and projectors.**
For $0 \le k \le N - r - 1$ and $\eta \vdash k$ (with first part $\eta_1 \le N - r - 1 - k$), define the Young diagrams obtained by prepending a first row:
- $\bar\eta := (N - k, \eta) \vdash N$ (irrep of $\mathbb{S}_{[N]}$);
- $\bar\eta_1 := (N - 1 - k, \eta) \vdash N - 1$ (irrep of $\mathbb{S}_{[2, N]}$);
- $\bar\eta_{[r]} := (N - r - k, \eta) \vdash N - r$ (irrep of $\mathbb{S}_{[r+1, N]}$);
- $\bar\eta_{[r+1]} := (N - r - 1 - k, \eta) \vdash N - r - 1$ (irrep of $\mathbb{S}_{[r+2, N]}$);
- $\bar\eta_{r+1} := (N - 1 - k, \eta) \vdash N - 1$ (irrep of $\mathbb{S}_{[N] \setminus \{r+1\}}$);
- $\bar\eta_{1, r+1} := (N - 2 - k, \eta) \vdash N - 2$ (irrep of $\mathbb{S}_{[2, N] \setminus \{r+1\}}$).

Here the subscript lists the coordinates omitted from $[N]$ to form the subgroup. For any $C \subseteq [N]$, let $\Pi_{id_C} := \frac{1}{|C|!} \sum_{\sigma \in \mathbb{S}_C} V_\sigma$ denote the projector onto the trivial irrep $(|C|)$ of $\mathbb{S}_C$. When projectors mutually commute (such as central idempotents of nested or disjoint subgroups of $\mathbb{S}_{[N]}$), we write their product by concatenating subscripts (and superscripts for $\mathbb{S}_{[N]}$-irreps), e.g., $\Pi_{\bar\eta_{[r]}, \bar\eta_1} := \Pi_{\bar\eta_{[r]}; [r+1, N]} \Pi_{\bar\eta_1; [2, N]}$ and $\Pi^{\bar\eta}_{\bar\eta_{[r]}} := \Pi_{\bar\eta; [N]} \Pi_{\bar\eta_{[r]}; [r+1, N]}$. We write $\theta < \eta$ (equivalently $\eta > \theta$) when $\theta$ is obtained from $\eta$ by removing one box.

### 2.3 Dimension Ratio Bound (Hook-Length Formula)

**Lemma 2 (Hook-Length Dimension Ratio).**
*1. Let $m \ge 1$, $\zeta \vdash m$, and let $n \ge 2m + 1$ be an integer. Set $\tilde\zeta := (n - m, \zeta) \vdash n$ and $\tilde\zeta' := (n - 1 - m, \zeta) \vdash n - 1$. Then*
$$1 - \frac{\dim \tilde\zeta'}{\dim \tilde\zeta} < \frac{2 m}{n}.$$
*2. Let $r \ge 2$, $m \ge 1$, and suppose $N - r - 2m \ge 0$. Then for every $\zeta \vdash m$,*
$$\sum_{\eta < \zeta} \frac{\dim \bar\eta_{[r]}}{\dim \bar\zeta_1} \;\le\; \frac{2 m}{N - r + 1}.$$

**Proof.**
*Part 1.* Denote the column heights of $\zeta$ by $\zeta^\top(j)$ for $1 \le j \le m$ (with $\zeta^\top(j) = 0$ if $j > \zeta_1$). Every box below Row $1$ has the exact same hook-length in $\tilde\zeta$ and $\tilde\zeta'$, contributing the common factor $h(\zeta) := \prod_{b \in \zeta} h_\zeta(b)$. In Row $1$ of $\tilde\zeta = (n - m, \zeta)$:
- For $m + 1 \le j \le n - m$, $\zeta^\top(j) = 0$, so the hook-length of $(1, j)$ is $n - m - j + 1$; these multiply to $(n - 2m)!$.
- For $1 \le j \le m$, the hook-length of $(1, j)$ is $n - m - j + 1 + \zeta^\top(j)$.

Similarly, in $\tilde\zeta' = (n - 1 - m, \zeta)$ (valid since $n - 1 - m \ge m \ge \zeta_1$), the Row-$1$ hook-lengths multiply to $(n - 1 - 2m)! \prod_{j=1}^m (n - m - j + \zeta^\top(j))$ (every factor is $\ge n - 2m \ge 1$). By the hook-length formula $\dim \rho = |\rho|! / \prod_{b \in \rho} h_\rho(b)$,
$$\frac{\dim \tilde\zeta'}{\dim \tilde\zeta} = \frac{(n - 1)!}{n!} \cdot \frac{(n - 2m)!}{(n - 1 - 2m)!} \prod_{j=1}^m \frac{n - m - j + 1 + \zeta^\top(j)}{n - m - j + \zeta^\top(j)} > \frac{n - 2m}{n} = 1 - \frac{2m}{n},$$
since every factor in the product strictly exceeds $1$.

*Part 2.* Applying Part 1 for $n = N - 1, N - 2, \dots, N - r + 1$ (each satisfying $n \ge N - r + 1 \ge 2m + 1$) and using $1 - \prod_{t=1}^{r-1} a_t \le \sum_{t=1}^{r-1} (1 - a_t)$ for $a_t \in [0, 1]$,
$$1 - \frac{\dim \bar\zeta_{[r]}}{\dim \bar\zeta_1} \le \sum_{t=1}^{r-1} \frac{2m}{N - t} \le \frac{2(r - 1) m}{N - r + 1}.$$
Now restrict $\bar\zeta_1 = (N - 1 - m, \zeta)$ from $\mathbb{S}_{[2, N]}$ to $\mathbb{S}_{[r+1, N]}$ (removing $r - 1$ boxes):
- Removing all $r - 1$ boxes from Row $1$ gives $\bar\zeta_{[r]} = (N - r - m, \zeta)$ (valid since $N - r - m \ge m \ge \zeta_1$) with multiplicity $1$.
- For each $\eta < \zeta$ ($b^* = \zeta \setminus \eta$), the skew diagram $\bar\zeta_1 / \bar\eta_{[r]}$ consists of $r - 2$ adjacent boxes in Row $1$ plus the single box $b^*$ below Row $1$, which admits exactly $r - 1$ standard Young tableaux (choosing which of the $r - 1$ steps places $b^*$). Hence $\bar\eta_{[r]}$ occurs in $\operatorname{Res}_{\mathbb{S}_{[r+1, N]}}^{\mathbb{S}_{[2, N]}} \bar\zeta_1$ with multiplicity $r - 1$.

Therefore $\dim \bar\zeta_1 \ge \dim \bar\zeta_{[r]} + (r - 1) \sum_{\eta < \zeta} \dim \bar\eta_{[r]}$, and dividing by $(r - 1) \dim \bar\zeta_1$ yields
$$\sum_{\eta < \zeta} \frac{\dim \bar\eta_{[r]}}{\dim \bar\zeta_1} \le \frac{1}{r - 1}\!\left(1 - \frac{\dim \bar\zeta_{[r]}}{\dim \bar\zeta_1}\right) \le \frac{2m}{N - r + 1}. \qquad \square$$

### 2.4 Telescoping Overlap Lemma in Young's Orthogonal Form

Let $G = \mathbb{S}_A$ act on a finite coordinate set $A = \{a_1, a_2, \dots, a_{\ell+1}\} \sqcup B$ ($\ell \ge 1$). Suppose $\mu \vdash |B|$ and $\lambda \vdash |A|$ are Young diagrams such that $\lambda / \mu$ consists of:
- $\ell$ adjacent boxes in Row $1$ at $(1, c_0 + 1), \dots, (1, c_0 + \ell)$, and
- a single box $b^* = (r^*, c^*)$ below Row $1$ ($r^* \ge 2$).

Let $d := (c_0 + \ell - 1) - (c^* - r^*)$ be the axial distance from $b^*$ to the rightmost box $(1, c_0 + \ell)$ of Row $1$. The $\ell$ boxes in Row $1$ have axial distances $d - \ell + 1, \dots, d$ from $b^*$.

In the irreducible Specht module $W_\lambda$ of $\mathbb{S}_A$ (equipped with the orthonormal Young basis for an ordering of $B$ followed by $a_1, \dots, a_{\ell+1}$), fixing an SYT $S_0$ of shape $\mu$ on $B$ defines an $(\ell + 1)$-dimensional $\mathbb{S}_{\{a_1, \dots, a_{\ell+1}\}}$-module $M(\lambda/\mu)$ with orthonormal basis $\{|T_1\rangle, \dots, |T_{\ell+1}\rangle\}$, where $T_m$ places $a_m$ in $b^*$ and places the remaining $\ell$ elements of $\{a_1, \dots, a_{\ell+1}\}$ in Row $1$ in increasing index order. Set $H_{\mathrm{sym}} := \mathbb{S}_{\{a_2, \dots, a_{\ell+1}\}}$.

**Lemma 3 (Telescoping Overlap Lemma).**
*Assume $d \ge \ell + 1$. Inside the $(\ell + 1)$-dimensional space $M(\lambda / \mu)$:*
*1. The $H_{\mathrm{sym}}$-invariant subspace $M(\lambda / \mu)^{H_{\mathrm{sym}}}$ has dimension $2$.*
*2. Let $|w_1\rangle := |T_1\rangle$ (the unit vector in which $a_1$ occupies $b^*$ at the first step after $B$, and $\{a_2, \dots, a_{\ell+1}\}$ lie in Row $1$), and let $|u_1\rangle := V_{(a_1, a_{\ell+1})} |T_{\ell+1}\rangle$ (the unit vector in which $a_1$ is removed first from $\lambda$ to land on the $\mathbb{S}_{A \setminus \{a_1\}}$-irrep $\lambda \setminus \{b^*\}$). Both $|w_1\rangle$ and $|u_1\rangle$ lie in $M(\lambda / \mu)^{H_{\mathrm{sym}}}$, and*
$$\langle u_1 | w_1 \rangle^2 \;=\; \prod_{m=0}^{\ell - 1} \left(1 - \frac{1}{(d - m)^2}\right) \;=\; 1 - \frac{\ell}{d(d - \ell + 1)}.$$
*3. Let $|u_2\rangle$ be the unit vector orthogonal to $|u_1\rangle$ in $M(\lambda / \mu)^{H_{\mathrm{sym}}}$ oriented so $\langle u_2 | w_1 \rangle \ge 0$, and put $\sin^2\phi := \frac{\ell}{d(d - \ell + 1)}$. Then*
$$|w_1\rangle\langle w_1| \;=\; |u_1\rangle\langle u_1| + \sin^2\phi \big(|u_2\rangle\langle u_2| - |u_1\rangle\langle u_1|\big) + \sin\phi\cos\phi \big(|u_1\rangle\langle u_2| + |u_2\rangle\langle u_1|\big).$$

**Proof.**
*Part 1.* As an $\mathbb{S}_{\{a_1, \dots, a_{\ell+1}\}}$-module, $M(\lambda / \mu)$ is induced from $id_{\ell} \times id_1$ (a horizontal strip of length $\ell$ and one separate box), so $M(\lambda / \mu) \cong (\ell + 1) \oplus (\ell, 1)$. Restricting to $H_{\mathrm{sym}} = \mathbb{S}_{\{a_2, \dots, a_{\ell+1}\}}$ by the branching rule yields $(\ell) \oplus (\ell) \oplus (\ell - 1, 1)$ (without the third summand when $\ell = 1$), in which $(\ell)$ has multiplicity $2$.

*Part 2.* In $T_1$, all of $a_2, \dots, a_{\ell+1}$ lie in Row $1$, so every adjacent transposition $s_j := V_{(a_j, a_{j+1})}$ ($2 \le j \le \ell$) fixes $|T_1\rangle$; hence $|w_1\rangle = |T_1\rangle \in M(\lambda / \mu)^{H_{\mathrm{sym}}}$. In $T_{\ell+1}$, all of $a_1, \dots, a_\ell$ lie in Row $1$, so $|T_{\ell+1}\rangle$ is fixed by $\mathbb{S}_{\{a_1, \dots, a_\ell\}}$ and lies in the $\mathbb{S}_{A \setminus \{a_{\ell+1}\}}$-irrep $\lambda \setminus \{b^*\}$. Conjugating by $(a_1, a_{\ell+1})$ sends $\mathbb{S}_{\{a_1, \dots, a_\ell\}}$ to $H_{\mathrm{sym}}$ and $\mathbb{S}_{A \setminus \{a_{\ell+1}\}}$ to $\mathbb{S}_{A \setminus \{a_1\}}$, so $|u_1\rangle = V_{(a_1, a_{\ell+1})}|T_{\ell+1}\rangle \in M(\lambda / \mu)^{H_{\mathrm{sym}}}$ lies in the $\mathbb{S}_{A \setminus \{a_1\}}$-irrep $\lambda \setminus \{b^*\}$.

Factor $(a_1, a_{\ell+1})$ into adjacent transpositions $s_j := V_{(a_j, a_{j+1})}$ ($1 \le j \le \ell$):
$$V_{(a_1, a_{\ell+1})} = s_\ell s_{\ell - 1} \cdots s_2 \, s_1 \, s_2 \cdots s_{\ell - 1} s_\ell.$$
Since $s_2, \dots, s_\ell \in H_{\mathrm{sym}}$ are self-adjoint and fix $|T_1\rangle$, we have $\langle T_1 | s_\ell \cdots s_2 = \langle T_1 |$, so
$$\langle w_1 | u_1 \rangle = \langle T_1 | s_1 s_2 \cdots s_\ell | T_{\ell+1} \rangle.$$
By Young's orthogonal form (James–Kerber 1981, §3.3; Sagan 2001, §3.10), for each $j \in \{1, \dots, \ell\}$, setting $d_j := (c_0 + j - 1) - (c^* - r^*) = d - (\ell - j) \ge d - \ell + 1 \ge 2$:
- For every $m \notin \{j, j + 1\}$, both $a_j$ and $a_{j+1}$ occupy Row $1$ of $T_m$, so $s_j |T_m\rangle = |T_m\rangle$.
- On $\operatorname{span}\{|T_j\rangle, |T_{j+1}\rangle\}$, $T_j$ puts $a_j$ in $b^*$ and $a_{j+1}$ in $(1, c_0 + j)$, whereas $T_{j+1}$ puts $a_j$ in $(1, c_0 + j)$ and $a_{j+1}$ in $b^*$, so
$$s_j |T_{j+1}\rangle = -\frac{1}{d_j} |T_{j+1}\rangle + \frac{\sqrt{d_j^2 - 1}}{d_j} |T_j\rangle.$$
By induction on $t = 1, \dots, \ell$, $s_{\ell - t + 1} \cdots s_\ell |T_{\ell + 1}\rangle \in \operatorname{span}\{|T_{\ell - t + 1}\rangle, \dots, |T_{\ell + 1}\rangle\}$ with coefficient $\prod_{j = \ell - t + 1}^{\ell} \frac{\sqrt{d_j^2 - 1}}{d_j}$ on $|T_{\ell - t + 1}\rangle$ (at step $j = \ell - t + 1$, $s_j$ fixes $|T_{j+2}\rangle, \dots, |T_{\ell+1}\rangle$ and maps $|T_{j+1}\rangle \mapsto \frac{\sqrt{d_j^2 - 1}}{d_j}|T_j\rangle$). Taking $t = \ell$ gives
$$\langle u_1 | w_1 \rangle = \prod_{j=1}^{\ell} \frac{\sqrt{d_j^2 - 1}}{d_j} = \prod_{m=0}^{\ell - 1} \frac{\sqrt{(d - m)^2 - 1}}{d - m}.$$
Squaring and telescoping the two products yields
$$\langle u_1 | w_1 \rangle^2 = \left(\prod_{m=0}^{\ell - 1} \frac{d - m - 1}{d - m}\right)\!\left(\prod_{m=0}^{\ell - 1} \frac{d - m + 1}{d - m}\right) = \frac{d - \ell}{d} \cdot \frac{d + 1}{d - \ell + 1} = 1 - \frac{\ell}{d(d - \ell + 1)}.$$

*Part 3.* Since $|w_1\rangle = \cos\phi |u_1\rangle + \sin\phi |u_2\rangle$ with $\cos\phi > 0$ and $\sin\phi \ge 0$, expanding $|w_1\rangle\langle w_1|$ and replacing $\cos^2\phi = 1 - \sin^2\phi$ yields the identity. $\square$

---

## 3. Construction of the Small-Range Adversary Matrix $\Gamma$

Fix $r \ge 2$ and $N \ge \max(216, \lceil 8 r^{3/2} \rceil)$, and define $K := \lfloor N^{2/3} \rfloor$. Observe three immediate inequalities:
1. $N^{1/3} \ge 6 \implies K \ge 36$ and $K + 1 \le \frac{37}{36} N^{2/3}$.
2. $N \ge 8 r^{3/2} \implies N^{2/3} \ge 4 r \implies 4 r \le N^{2/3}$ and $r \le \frac{1}{4} N^{2/3} \le \frac{N}{24}$.
3. $2K + r \le \frac{9}{4} N^{2/3} \le \frac{9}{24} N = \frac{3}{8} N$, whence
$$N - 2K - r \;\ge\; \frac{5}{8} N \;>\; \frac{N}{2}. \tag{1}$$

### 3.1 Hard Promise Inputs and the $(r - 1)!$-to-$1$ Isometry $J$

Restrict $\operatorname{ModED}_{N, N}^{(r)}$ to $(\mathcal{D}_0, \mathcal{D}_1)$ where:
- $\mathcal{D}_0 \subseteq [N]^N$ is the set of all $N!$ bijections $y : [N] \to [N]$;
- $\mathcal{D}_1 \subseteq [N]^N$ is the set of all strings $x \in [N]^N$ having a *unique* $r$-collision and no other collisions: there exists a unique $r$-subset $S \subseteq [N]$ with $x_i = x_j$ for all $i, j \in S$, and the $N - r + 1$ values $\{x_i : i \notin S\} \cup \{x_{s_0}\}$ ($s_0 \in S$) are pairwise distinct.

Partition $\mathcal{D}_1 = \bigsqcup_{|S| = r} \mathcal{D}_S$, where $\mathcal{D}_S$ consists of inputs whose $r$-collision occurs at $S$. Note $|\mathcal{D}_S| = N! / (r - 1)!$ and $|\mathcal{D}_1| = \binom{N}{r} \frac{N!}{(r - 1)!}$. Set $\mathcal{X} := \mathbb{R}^{\mathcal{D}_1} = \bigoplus_{|S| = r} \mathcal{X}_S$, with permutation action $U_\pi^\tau |x\rangle = |x_\pi^\tau\rangle$ of $\mathbb{S}_{[N]} \times \mathbb{S}_\Sigma$. Notice that for any $\pi \in \mathbb{S}_{[N]}$ and $x' \in \mathcal{D}_{[r]}$, $(x'_\pi)_i = x'_{\pi^{-1}(i)}$ has its $r$-collision at $\{i : \pi^{-1}(i) \in [r]\} = \pi([r])$, so $U_\pi(\mathcal{X}_{[r]}) = \mathcal{X}_{\pi([r])}$.

On the canonical block $[r] = \{1, \dots, r\}$, define the $(r - 1)!$-to-$1$ surjection
$$f : \mathcal{D}_0 \to \mathcal{D}_{[r]}, \qquad f(y_1, y_2, \dots, y_r, y_{r+1}, \dots, y_N) := (\underbrace{y_1, \dots, y_1}_{r},\, y_{r+1}, \dots, y_N).$$
For every $x \in \mathcal{D}_{[r]}$, its fiber $f^{-1}(x) = \{y_\sigma : \sigma \in \mathbb{S}_{\{2, \dots, r\}}\}$ (for any $y \in f^{-1}(x)$) has size $(r - 1)!$, corresponding to all permutations of the $r - 1$ missing symbols $[N] \setminus \operatorname{Im}(x)$ in positions $\{2, \dots, r\}$. Define $J : \mathcal{X}_{[r]} \to \mathcal{Y}$ by
$$J |x\rangle := \frac{1}{\sqrt{(r - 1)!}} \sum_{y \in f^{-1}(x)} |y\rangle \qquad (x \in \mathcal{D}_{[r]}).$$
Then:
- $J$ is an **isometry**: $J^* J = I_{\mathcal{X}_{[r]}}$, and $J J^* = \Pi_{id_{\{2, \dots, r\}}}$ on $\mathcal{Y}$ (since $(J J^* |y\rangle) = \frac{1}{(r-1)!}\sum_{\sigma \in \mathbb{S}_{\{2,\dots,r\}}} |y_\sigma\rangle = \Pi_{id_{\{2,\dots,r\}}} |y\rangle$).
- For every $(\pi, \tau) \in \mathbb{S}_{[r+1, N]} \times \mathbb{S}_\Sigma$, we have $f(y_\pi^\tau) = (f(y))_\pi^\tau$, so $V_\pi^\tau J = J U_\pi^\tau$ on $\mathcal{X}_{[r]}$ and $U_\pi^\tau J^* = J^* V_\pi^\tau$.
- For every $\sigma \in \mathbb{S}_{[r]}$, $U_\sigma = I_{\mathcal{X}_{[r]}}$ on $\mathcal{X}_{[r]}$.

**Lemma 4 (Specifying a Symmetric Adversary Matrix $\Gamma$ via $M$).**
*Let $M \in \mathbb{R}^{\mathcal{D}_0 \times \mathcal{D}_0}$ satisfy:*
1. *$V_\pi^\tau M = M V_\pi^\tau$ for all $(\pi, \tau) \in \mathbb{S}_{[r+1, N]} \times \mathbb{S}_\Sigma$;*
2. *$\Pi_{id_{\{2, \dots, r\}}} M = M$;*
3. *$M \Pi_{id_{[r]}} = M$.*

*Define $\Gamma_{[r]} := J^* M : \mathcal{Y} \to \mathcal{X}_{[r]}$, and let $R$ be any transversal of the left cosets of $\mathbb{S}_{[r]} \times \mathbb{S}_{[r+1, N]}$ in $\mathbb{S}_{[N]}$ ($|R| = \binom{N}{r}$). Then the real $|\mathcal{D}_1| \times |\mathcal{D}_0|$ matrix*
$$\Gamma := \sum_{\pi \in R} U_\pi \Gamma_{[r]} V_{\pi^{-1}}$$
*(viewing $\Gamma_{[r]} : \mathcal{Y} \to \mathcal{X}_{[r]} \subseteq \mathcal{X}$) is independent of the choice of transversal $R$, satisfies $U_\pi^\tau \Gamma = \Gamma V_\pi^\tau$ for all $(\pi, \tau) \in \mathbb{S}_{[N]} \times \mathbb{S}_\Sigma$, and satisfies $J \Gamma_{[r]} = M$.*

**Proof.**
Condition (2) gives $J \Gamma_{[r]} = J J^* M = \Pi_{id_{\{2, \dots, r\}}} M = M$. For any $\sigma \in \mathbb{S}_{[r]}$ and $\pi_0 \in \mathbb{S}_{[r+1, N]}$,
$$U_{\sigma \pi_0} \Gamma_{[r]} V_{(\sigma \pi_0)^{-1}} = U_{\pi_0} J^* M V_{\pi_0^{-1}} V_{\sigma^{-1}} = J^* V_{\pi_0} M V_{\pi_0^{-1}} V_{\sigma^{-1}} = J^* M V_{\sigma^{-1}} = J^* M = \Gamma_{[r]},$$
using $U_\sigma = I_{\mathcal{X}_{[r]}}$, condition (1), and condition (3) ($M V_{\sigma^{-1}} = M \Pi_{id_{[r]}} V_{\sigma^{-1}} = M \Pi_{id_{[r]}} = M$). Thus $U_\pi \Gamma_{[r]} V_{\pi^{-1}}$ depends only on the left coset $\pi(\mathbb{S}_{[r]} \times \mathbb{S}_{[r+1, N]})$, so $\Gamma$ is independent of $R$ and satisfies $U_\pi \Gamma = \Gamma V_\pi$ for all $\pi \in \mathbb{S}_{[N]}$. Commutation with $\mathbb{S}_\Sigma$ follows from condition (1) and $U^\tau J^* = J^* V^\tau$. $\square$

### 3.2 Definition of $M$ and Lower Bound on $\|\Gamma\|$

For each $0 \le k \le K - 1$ and each partition $\eta \vdash k$, define $M_\eta \in \mathbb{R}[\mathbb{S}_{[N]}] \subseteq \mathrm{End}(\mathcal{Y})$ by
$$M_\eta := r \, \Pi_{\bar\eta_{[r]},\, \bar\eta_1} \Pi_{id_{[r]}} - (r - 1) \, \Pi^{\bar\eta}_{\bar\eta_{[r]}}, \tag{2}$$
and set
$$M := \sum_{k=0}^{K-1} c_k \sum_{\eta \vdash k} M_\eta, \qquad c_k := \frac{K - k}{\sqrt{\binom{N}{r}}}. \tag{3}$$
*(Validity of all Young diagrams.)* Throughout our proof, every partition $\eta \vdash k$ ($0 \le k \le K - 1$), $\theta \vdash k - 1$, or $\zeta \vdash k + 1$ has first part at most $K$, while every diagram $\bar\eta_{[r+1]}$, $\bar\theta_{[r+1]}$, $\bar\zeta_{[r]}$, etc. has Row-$1$ length at least $N - r - K > N - 2K - r > N/2 \ge K$ by (1). Hence every Young diagram appearing in Sections 3–6 is valid.

**Verification of Lemma 4 for $M$.**
1. Every projector in (2) is a real central idempotent of a subgroup of $\mathbb{S}_{[N]}$ containing or commuting with $\mathbb{S}_{[r+1, N]}$, so $M_\eta$ is real and commutes with $V_\pi^\tau$ for all $(\pi, \tau) \in \mathbb{S}_{[r+1, N]} \times \mathbb{S}_\Sigma$.
2. Because $\bar\eta_1 / \bar\eta_{[r]}$ consists of $r - 1$ boxes all in Row $1$, the Littlewood–Richardson rule implies that $\operatorname{Res}_{\mathbb{S}_{\{2, \dots, r\}} \times \mathbb{S}_{[r+1, N]}}^{\mathbb{S}_{[2, N]}} \bar\eta_1$ contains $\bar\eta_{[r]}$ solely paired with $id_{\{2, \dots, r\}}$, so
$$\Pi_{id_{\{2, \dots, r\}}} \Pi_{\bar\eta_{[r]},\, \bar\eta_1} = \Pi_{\bar\eta_{[r]},\, \bar\eta_1}. \tag{4}$$
Similarly, $\bar\eta / \bar\eta_{[r]}$ consists of $r$ boxes all in Row $1$, so $\Pi^{\bar\eta}_{\bar\eta_{[r]}}$ is fixed by all of $\mathbb{S}_{[r]}$ on both sides:
$$\Pi_{id_{[r]}} \Pi^{\bar\eta}_{\bar\eta_{[r]}} = \Pi^{\bar\eta}_{\bar\eta_{[r]}} \Pi_{id_{[r]}} = \Pi^{\bar\eta}_{\bar\eta_{[r]}}. \tag{5}$$
Since $\Pi_{id_{\{2, \dots, r\}}} \Pi_{id_{[r]}} = \Pi_{id_{[r]}}$, both terms of $M_\eta$ satisfy $\Pi_{id_{\{2, \dots, r\}}} M_\eta = M_\eta$ and $M_\eta \Pi_{id_{[r]}} = M_\eta$. Thus Lemma 4 produces a real $(\mathbb{S}_{[N]} \times \mathbb{S}_\Sigma)$-invariant adversary matrix $\Gamma \in \mathbb{R}^{\mathcal{D}_1 \times \mathcal{D}_0}$.

**Lemma 5 (Lower Bound on $\|\Gamma\|$).** *The adversary matrix $\Gamma$ constructed from (2)–(3) satisfies $\|\Gamma\| \ge K = \lfloor N^{2/3} \rfloor$.*

**Proof.**
Let $|u\rangle := \frac{1}{\sqrt{N!}} \sum_{y \in \mathcal{D}_0} |y\rangle \in \mathcal{Y}$ be the normalized all-ones vector, which is fixed by every $V_\pi$ ($\pi \in \mathbb{S}_{[N]}$) and spans the trivial irrep $(N)$. For $k = 0$ ($\eta = \emptyset$), every projector in $M_\emptyset$ acts as $+1$ on $|u\rangle$, so $M_\emptyset |u\rangle = (r - (r - 1)) |u\rangle = |u\rangle$. For $k \ge 1$ and $\eta \vdash k$, $\bar\eta_1 \neq (N - 1)$ and $\bar\eta \neq (N)$, so $\Pi_{\bar\eta_1} |u\rangle = 0$ and $\Pi^{\bar\eta} |u\rangle = 0$; since $\Pi_{id_{[r]}} |u\rangle = |u\rangle$, we have $M_\eta |u\rangle = 0$. Therefore $M |u\rangle = c_0 |u\rangle = \frac{K}{\sqrt{\binom{N}{r}}} |u\rangle$. Because the blocks $\{U_\pi \Gamma_{[r]} V_{\pi^{-1}}\}_{\pi \in R}$ map into pairwise orthogonal subspaces $\mathcal{X}_{\pi([r])}$ and $J$ is an isometry with $J \Gamma_{[r]} = M$,
$$\|\Gamma |u\rangle\|^2 = \sum_{\pi \in R} \|U_\pi \Gamma_{[r]} V_{\pi^{-1}} |u\rangle\|^2 = \sum_{\pi \in R} \|\Gamma_{[r]} |u\rangle\|^2 = \binom{N}{r} \|M |u\rangle\|^2 = \binom{N}{r} \frac{K^2}{\binom{N}{r}} = K^2.$$
Thus $\|\Gamma\| \ge \|\Gamma |u\rangle\| = K$. $\square$

---

## 4. Symmetry of $\Delta_i \circ \Gamma$ Across All $i \in [N]$ and Reduction to $\mathcal{Y}$-Space

First, we verify explicitly that $\|\Delta_i \circ \Gamma\| = \|\Delta_1 \circ \Gamma\|$ for **every** $i \in [N]$ (whether $i = 1$, $i \in \{2, \dots, r\}$, or $i > r$). For any $\sigma \in \mathbb{S}_{[N]}$, any matrix $A \in \mathbb{R}^{\mathcal{D}_1 \times \mathcal{D}_0}$, and any $x \in \mathcal{D}_1, y \in \mathcal{D}_0$, we have $(U_\sigma A V_{\sigma^{-1}})[\![x, y]\!] = \langle x_{\sigma^{-1}} | A | y_{\sigma^{-1}} \rangle = A[\![x_{\sigma^{-1}}, y_{\sigma^{-1}}]\!]$, where $(x_{\sigma^{-1}})_j = x_{\sigma(j)}$ and $(y_{\sigma^{-1}})_j = y_{\sigma(j)}$. Hence for every $j \in [N]$,
$$\big(U_\sigma (\Delta_j \circ A) V_{\sigma^{-1}}\big)[\![x, y]\!] = \mathbf{1}[x_{\sigma(j)} \neq y_{\sigma(j)}]\, A[\![x_{\sigma^{-1}}, y_{\sigma^{-1}}]\!] = \big(\Delta_{\sigma(j)} \circ (U_\sigma A V_{\sigma^{-1}})\big)[\![x, y]\!].$$
Taking $j = 1$, $A = \Gamma$, and $\sigma = \sigma_i := (1, i)$ (with $\sigma_1 := \mathrm{id}$, so $\sigma_i = \sigma_i^{-1}$ and $\sigma_i(1) = i$), Lemma 4 gives $U_{\sigma_i} \Gamma V_{\sigma_i} = \Gamma$ and therefore
$$U_{\sigma_i} (\Delta_1 \circ \Gamma) V_{\sigma_i} = \Delta_i \circ \Gamma \qquad \text{for all } i \in [N].$$
Because $U_{\sigma_i}$ and $V_{\sigma_i}$ are orthogonal permutation matrices, $\|\Delta_i \circ \Gamma\| = \|\Delta_1 \circ \Gamma\|$ identically for all $i \in [N]$.

Split the row space $\mathcal{X} = \mathcal{X}' \oplus \mathcal{X}''$, where $\mathcal{X}' := \bigoplus_{S \ni 1} \mathcal{X}_S$ ($\binom{N-1}{r-1}$ blocks) and $\mathcal{X}'' := \bigoplus_{S \not\ni 1} \mathcal{X}_S$ ($\binom{N-1}{r}$ blocks), and let $\Gamma'$, $\Gamma''$ be the corresponding row-submatrices of $\Gamma$. Since their rows are disjoint, $(\Delta_1 \circ \Gamma)^* (\Delta_1 \circ \Gamma) = (\Delta_1 \circ \Gamma')^* (\Delta_1 \circ \Gamma') + (\Delta_1 \circ \Gamma'')^* (\Delta_1 \circ \Gamma'')$, so
$$\|\Delta_1 \circ \Gamma\|^2 \le \|\Delta_1 \circ \Gamma'\|^2 + \|\Delta_1 \circ \Gamma''\|^2. \tag{6}$$

Let $\Delta_i^{\mathcal{Y}} \in \{0, 1\}^{\mathcal{D}_0 \times \mathcal{D}_0}$ be the difference matrix on $\mathcal{Y}$ given by $\Delta_i^{\mathcal{Y}}[\![y, z]\!] = \mathbf{1}[y_i \neq z_i]$.

### 4.1 Action of $\Delta_i^{\mathcal{Y}}$ on $\mathbb{R}[\mathbb{S}_{[N]}]$

For $i \in [N]$ and $s \in \Sigma$, let $\hat\Pi_i^s$ project onto $\{y \in \mathcal{D}_0 : y_i = s\}$, so $\overline{\Delta}_i^{\mathcal{Y}} \circ A = \sum_{s \in \Sigma} \hat\Pi_i^s A \hat\Pi_i^s$ and $\Delta_i^{\mathcal{Y}} \circ A = A - \overline{\Delta}_i^{\mathcal{Y}} \circ A$.
- If $\pi \in \mathbb{S}_{[N]}$ fixes $i$ ($\pi(i) = i$), then $(y_\pi)_i = y_i$ for all $y \in \mathcal{D}_0$, so $V_\pi \hat\Pi_i^s = \hat\Pi_i^s V_\pi$. Therefore, for every $P \in \mathbb{R}[\mathbb{S}_{[N] \setminus \{i\}}]$ and every $A \in \mathrm{End}(\mathcal{Y})$,
$$\Delta_i^{\mathcal{Y}} \circ (P A) = P (\Delta_i^{\mathcal{Y}} \circ A), \qquad \Delta_i^{\mathcal{Y}} \circ (A P) = (\Delta_i^{\mathcal{Y}} \circ A) P, \qquad \Delta_i^{\mathcal{Y}} \circ P = (\Delta_i^{\mathcal{Y}} \circ I) P = 0. \tag{7}$$
- If $\pi \in \mathbb{S}_{[N]}$ moves $i$ ($\pi(i) \neq i$), then for every bijection $y \in \mathcal{D}_0$ we have $(y_\pi)_i = y_{\pi^{-1}(i)} \neq y_i$, so $\overline{\Delta}_i^{\mathcal{Y}} \circ V_\pi = 0$ and hence $\Delta_i^{\mathcal{Y}} \circ V_\pi = V_\pi$.

In particular, partitioning $\mathbb{S}_{[r]}$ into the $r$ right cosets $\mathbb{S}_{\{2, \dots, r\}}, \mathbb{S}_{\{2, \dots, r\}}(12), \dots, \mathbb{S}_{\{2, \dots, r\}}(1r)$ gives $\Pi_{id_{[r]}} = \frac{1}{r} \Pi_{id_{\{2, \dots, r\}}} \big(I + \sum_{j=2}^r V_{(1j)}\big)$. Every element of $\mathbb{S}_{\{2, \dots, r\}}$ fixes $1$, whereas every $\sigma (1j)$ ($\sigma \in \mathbb{S}_{\{2, \dots, r\}}$, $2 \le j \le r$) maps $j \mapsto \sigma(1) = 1 \neq j$ and hence moves $1$. Applying $\Delta_1^{\mathcal{Y}}$ termwise yields the exact identity:
$$\Delta_1^{\mathcal{Y}} \circ \Pi_{id_{[r]}} = \frac{1}{r}\, \Pi_{id_{\{2, \dots, r\}}} \sum_{j=2}^r V_{(1j)}. \tag{8}$$

### 4.2 Isometry Reduction for $\Gamma'$ and $\Gamma''$

Let $R' := \operatorname{Rep}\!\big(\mathbb{S}_{[2, N]} / (\mathbb{S}_{\{2, \dots, r\}} \times \mathbb{S}_{[r+1, N]})\big)$ ($|R'| = \binom{N-1}{r-1}$) and $R'' := \operatorname{Rep}\!\big(\mathbb{S}_{[N] \setminus \{r+1\}} / (\mathbb{S}_{[r]} \times \mathbb{S}_{[r+2, N]})\big)$ ($|R''| = \binom{N-1}{r}$).

**Lemma 6 (Reduction to $\mathcal{Y}$-Space Approximations).**
*1. If $B' \in \mathrm{End}(\mathcal{Y})$ satisfies $\Delta_1^{\mathcal{Y}} \circ B' = \Delta_1^{\mathcal{Y}} \circ M$, then*
$$\|\Delta_1 \circ \Gamma'\| \;\le\; 2 \left\| \sum_{\pi \in R'} V_\pi (B')^* B' V_{\pi^{-1}} \right\|^{1/2}.$$
*2. If $B'' \in \mathrm{End}(\mathcal{Y})$ satisfies $\Delta_{r+1}^{\mathcal{Y}} \circ B'' = \Delta_{r+1}^{\mathcal{Y}} \circ M$, then*
$$\|\Delta_1 \circ \Gamma''\| \;\le\; 2 \left\| \sum_{\pi \in R''} V_\pi (B'')^* B'' V_{\pi^{-1}} \right\|^{1/2}.$$

**Proof.**
*Part 1.* Every $\pi \in R'$ fixes coordinate $1$, and $\{\pi([r]) : \pi \in R'\}$ are precisely the $\binom{N-1}{r-1}$ $r$-subsets of $[N]$ containing $1$. For each $\pi \in R'$, define the isometry $J_\pi := V_\pi J U_{\pi^{-1}} : \mathcal{X}_{\pi([r])} \to \mathcal{Y}$. For any $x \in \mathcal{D}_{\pi([r])}$, every $y$ in the support of $J_\pi |x\rangle$ has the form $y = y'_\pi$ with $y' \in f^{-1}(x_{\pi^{-1}})$, so $y_1 = y'_{\pi^{-1}(1)} = y'_1 = (f(y'))_1 = (x_{\pi^{-1}})_1 = x_{\pi(1)} = x_1$. Therefore, for every $z \in \mathcal{D}_0$,
$$J_\pi \big(\Delta_1 \circ (U_\pi \Gamma_{[r]} V_{\pi^{-1}})\big) = \Delta_1^{\mathcal{Y}} \circ \big(J_\pi U_\pi \Gamma_{[r]} V_{\pi^{-1}}\big) = \Delta_1^{\mathcal{Y}} \circ \big(V_\pi M V_{\pi^{-1}}\big) = V_\pi (\Delta_1^{\mathcal{Y}} \circ M) V_{\pi^{-1}},$$
using $J \Gamma_{[r]} = M$ and (7) (since $\pi(1) = 1$). Let $\mathbf{J}' := \bigoplus_{\pi \in R'} J_\pi : \mathcal{X}' \to \bigoplus_{\pi \in R'} \mathcal{Y}$ be the block-diagonal isometry, let $\widetilde{B}' : \mathcal{Y} \to \bigoplus_{\pi \in R'} \mathcal{Y}$ stack the blocks $\{V_\pi B' V_{\pi^{-1}}\}_{\pi \in R'}$, and let $\widetilde{\Delta}_1$ denote the entrywise difference indicator at coordinate $1$ on every block. Then
$$\mathbf{J}' (\Delta_1 \circ \Gamma') = \bigoplus_{\pi \in R'} V_\pi (\Delta_1^{\mathcal{Y}} \circ M) V_{\pi^{-1}} = \bigoplus_{\pi \in R'} V_\pi (\Delta_1^{\mathcal{Y}} \circ B') V_{\pi^{-1}} = \widetilde{\Delta}_1 \circ \widetilde{B}'.$$
Since $\mathbf{J}'$ is an isometry, Lemma 1 gives
$$\|\Delta_1 \circ \Gamma'\| = \|\mathbf{J}'(\Delta_1 \circ \Gamma')\| = \|\widetilde{\Delta}_1 \circ \widetilde{B}'\| \le 2 \|\widetilde{B}'\| = 2 \left\|\sum_{\pi \in R'} V_\pi (B')^* B' V_{\pi^{-1}}\right\|^{1/2}.$$

*Part 2.* Conjugate $\Delta_1 \circ \Gamma''$ by the transposition $\tau_0 := (1, r + 1) \in \mathbb{S}_{[N]}$. Since $\{\tau_0(S) : S \subseteq [2, N], |S| = r\} = \{\pi([r]) : \pi \in R''\}$ are precisely the $\binom{N-1}{r}$ $r$-subsets of $[N] \setminus \{r + 1\}$,
$$\|\Delta_1 \circ \Gamma''\| = \|U_{\tau_0} (\Delta_1 \circ \Gamma'') V_{\tau_0}\| = \left\| \Delta_{r+1} \circ \sum_{\pi \in R''} U_\pi \Gamma_{[r]} V_{\pi^{-1}} \right\|.$$
Every $\pi \in R''$ fixes coordinate $r + 1$, and for every $x \in \mathcal{D}_{\pi([r])}$ and every $y = y'_\pi$ in the support of $J_\pi |x\rangle$ ($y' \in f^{-1}(x_{\pi^{-1}})$), we have $y_{r+1} = y'_{\pi^{-1}(r+1)} = y'_{r+1} = (f(y'))_{r+1} = (x_{\pi^{-1}})_{r+1} = x_{\pi(r+1)} = x_{r+1}$ (since $r + 1 \notin [r]$). Repeating the exact isometry argument of Part 1 with $\mathbf{J}'' := \bigoplus_{\pi \in R''} J_\pi$ and $\Delta_{r+1}^{\mathcal{Y}}$ establishes Part 2. $\square$

---

## 5. Upper Bound on $\|\Delta_1 \circ \Gamma'\|$

**Proposition 1.** *For all $r \ge 2$ and $N \ge \max(216, \lceil 8 r^{3/2} \rceil)$, we have $\|\Delta_1 \circ \Gamma'\| \le 2 r$.*

**Proof.**
Set $T := \sum_{j=2}^r V_{(1j)} \in \mathbb{R}[\mathbb{S}_{[r]}]$. For each $0 \le k \le K - 1$ and $\eta \vdash k$, define
$$B'_\eta := \Pi_{\bar\eta_{[r]},\, \bar\eta_1} T - (r - 1) \Pi^{\bar\eta}_{\bar\eta_{[r]}}, \qquad B' := \sum_{k=0}^{K-1} c_k \sum_{\eta \vdash k} B'_\eta.$$

**Step 1 ($\Delta_1^{\mathcal{Y}}$-equivalence and exact $\bar\eta$ cancellation).**
Because $\Pi_{\bar\eta_{[r]}, \bar\eta_1} \in \mathbb{R}[\mathbb{S}_{[2, N]}]$ fixes coordinate $1$, relations (7), (8), and (4) give
$$\Delta_1^{\mathcal{Y}} \circ \big(r \, \Pi_{\bar\eta_{[r]}, \bar\eta_1} \Pi_{id_{[r]}}\big) = r \, \Pi_{\bar\eta_{[r]}, \bar\eta_1} (\Delta_1^{\mathcal{Y}} \circ \Pi_{id_{[r]}}) = \Pi_{\bar\eta_{[r]}, \bar\eta_1} \Pi_{id_{\{2, \dots, r\}}} T = \Pi_{\bar\eta_{[r]}, \bar\eta_1} T.$$
Since $\Delta_1^{\mathcal{Y}} \circ (\Pi_{\bar\eta_{[r]}, \bar\eta_1} T) = \Pi_{\bar\eta_{[r]}, \bar\eta_1} (\Delta_1^{\mathcal{Y}} \circ T) = \Pi_{\bar\eta_{[r]}, \bar\eta_1} T$ (as every transposition $(1j)$ moves $1$), we obtain $\Delta_1^{\mathcal{Y}} \circ B'_\eta = \Delta_1^{\mathcal{Y}} \circ M_\eta$ and thus $\Delta_1^{\mathcal{Y}} \circ B' = \Delta_1^{\mathcal{Y}} \circ M$.

Decompose $\Pi_{\bar\eta_{[r]}, \bar\eta_1}$ into $\mathbb{S}_{[N]}$-irreps via the branching rule $\operatorname{Ind}_{\mathbb{S}_{[2, N]}}^{\mathbb{S}_{[N]}} \bar\eta_1 \cong \bar\eta \oplus \bigoplus_{\zeta > \eta} \bar\zeta$:
$$\Pi_{\bar\eta_{[r]}, \bar\eta_1} = \Pi^{\bar\eta}_{\bar\eta_{[r]}, \bar\eta_1} + \sum_{\zeta > \eta} \Pi^{\bar\zeta}_{\bar\eta_{[r]}, \bar\eta_1}.$$
Because $\bar\eta / \bar\eta_{[r]}$ consists of $r$ boxes all in Row $1$, there is a unique intermediate $\mathbb{S}_{[2, N]}$-irrep $\bar\eta_1$ ($\Pi^{\bar\eta}_{\bar\eta_{[r]}, \bar\eta_1} = \Pi^{\bar\eta}_{\bar\eta_{[r]}}$), and by (5) every $V_{(1j)}$ acts as the identity on $\Pi^{\bar\eta}_{\bar\eta_{[r]}}$, giving $\Pi^{\bar\eta}_{\bar\eta_{[r]}} T = (r - 1)\Pi^{\bar\eta}_{\bar\eta_{[r]}}$. Hence the $\bar\eta$ component cancels identically:
$$B'_\eta = \sum_{\zeta > \eta} \Pi^{\bar\zeta}_{\bar\eta_{[r]}, \bar\eta_1} T. \tag{9}$$

**Step 2 (Exact evaluation of $(B')^* B'$).**
For any $\eta' \neq \eta$ (possibly of different sizes), $\bar\eta'_{[r]} \neq \bar\eta_{[r]}$, so $\Pi_{\bar\eta'_{[r]}} \Pi_{\bar\eta_{[r]}} = 0$ and $(B'_{\eta'})^* B'_\eta = 0$. For fixed $\eta$, distinct $\zeta' \neq \zeta$ satisfy $\Pi^{\bar\zeta'} \Pi^{\bar\zeta} = 0$, and $T$ is self-adjoint and commutes with $\Pi^{\bar\zeta}$. Therefore
$$(B')^* B' = \sum_{k=0}^{K-1} c_k^2 \sum_{\eta \vdash k} \sum_{\zeta > \eta} T \, \Pi^{\bar\zeta}_{\bar\eta_{[r]}, \bar\eta_1} \, T. \tag{10}$$

Fix $0 \le k \le K - 1$, $\eta \vdash k$, and $\zeta > \eta$ ($\zeta \vdash k + 1$, differing from $\eta$ at a box $b^* = (r^*, c^*)$ with $r^* \ge 2$, $c^* \le k + 1$). In the irreducible $\mathbb{S}_{[N]}$-module $W_{\bar\zeta}$, the multiplicity space $M(\bar\zeta / \bar\eta_{[r]})$ of $\bar\eta_{[r]}$ under $\mathbb{S}_{[r+1, N]}$ has skew shape consisting of $r - 1$ boxes in Row $1$ (rightmost box $(1, N - k - 1)$) plus $b^*$ below Row $1$, with axial distance
$$d_1 := (N - k - 2) - (c^* - r^*) \ge (N - k - 2) - (k - 1) = N - 2k - 1 \ge N - 2K + 1 > \frac{N}{2}. \tag{11}$$
By Lemma 3 (Part 1, with $\ell = r - 1$ and $H_{\mathrm{sym}} = \mathbb{S}_{\{2, \dots, r\}}$), the $\mathbb{S}_{\{2, \dots, r\}}$-invariant subspace of $M(\bar\zeta / \bar\eta_{[r]})$ is $2$-dimensional, with orthonormal basis $\{|v_1\rangle, |w^*\rangle\}$:
- $|v_1\rangle$ spans $\Pi^{\bar\zeta}_{\bar\eta_{[r]}, \bar\eta_1}$ (coordinate $1$ occupies $b^*$ and $\{2, \dots, r\}$ occupy Row $1$);
- $|w^*\rangle$ spans $\Pi^{\bar\zeta}_{\bar\eta_{[r]}, id_{\{2, \dots, r\}}, \bar\zeta_1}$ (the unique $\mathbb{S}_{\{2, \dots, r\}}$-invariant ray in the $\mathbb{S}_{[2, N]}$-irrep $\bar\zeta_1$).

Because $T = \sum_{j=2}^r V_{(1j)}$ commutes with $\mathbb{S}_{\{2, \dots, r\}}$ and $|v_1\rangle$ is $\mathbb{S}_{\{2, \dots, r\}}$-invariant, $T |v_1\rangle = \alpha |v_1\rangle + \beta |w^*\rangle$ for real scalars $\alpha, \beta$:
1. For each $j \in \{2, \dots, r\}$, conjugating by $(2j) \in \mathbb{S}_{\{2, \dots, r\}}$ gives $\langle v_1 | V_{(1j)} | v_1 \rangle = \langle v_1 | V_{(12)} | v_1 \rangle = -1/d_1$ by Young's orthogonal form (swapping $1$ in $b^*$ with $2$ in $(1, N - k - 1)$). Summing over $j = 2, \dots, r$ gives $\alpha = -(r - 1)/d_1$.
2. In $\mathbb{S}_{[r]}$, for any $2 \le i \neq j \le r$, we have the permutation identity $(1i)(1j) = (1j)(ij)$ (verified on $1 \mapsto j$, $j \mapsto i$, $i \mapsto 1$). Since $V_{(ij)} \Pi_{id_{\{2, \dots, r\}}} = \Pi_{id_{\{2, \dots, r\}}}$,
$$T^2 \Pi_{id_{\{2, \dots, r\}}} = \left(\sum_{j=2}^r I + \sum_{\substack{2 \le i, j \le r \\ i \neq j}} V_{(1j)} V_{(ij)}\right) \Pi_{id_{\{2, \dots, r\}}} = \big((r - 1) I + (r - 2) T\big) \Pi_{id_{\{2, \dots, r\}}}. \tag{12}$$
Applying (12) to $|v_1\rangle$ and taking the inner product with $\langle v_1|$ gives
$$\alpha^2 + \beta^2 = \langle v_1 | T^2 | v_1 \rangle = (r - 1) + (r - 2)\alpha = (r - 1) - \frac{(r - 1)(r - 2)}{d_1} \le r - 1.$$
Hence $\alpha^2 = \frac{(r - 1)^2}{d_1^2}$ and $\beta^2 \le r - 1$. Lifting back to $\mathcal{Y}$,
$$T \, \Pi^{\bar\zeta}_{\bar\eta_{[r]}, \bar\eta_1} \, T = \frac{(r - 1)^2}{d_1^2}\, \Pi^{\bar\zeta}_{\bar\eta_{[r]}, \bar\eta_1} + \beta^2\, \Pi^{\bar\zeta}_{\bar\eta_{[r]}, id_{\{2, \dots, r\}}, \bar\zeta_1} + X_{\eta, \zeta}, \tag{13}$$
where $X_{\eta, \zeta} = \Pi^{\bar\zeta}_{\bar\eta_1} X_{\eta, \zeta} \Pi^{\bar\zeta}_{\bar\zeta_1} + \Pi^{\bar\zeta}_{\bar\zeta_1} X_{\eta, \zeta} \Pi^{\bar\zeta}_{\bar\eta_1}$ connects distinct $\mathbb{S}_{[2, N]}$-irreps $\bar\eta_1$ and $\bar\zeta_1$.

**Step 3 (Averaging over $R'$ via Schur's Lemma).**
Every term in (13) commutes with $\mathbb{S}_{\{2, \dots, r\}} \times \mathbb{S}_{[r+1, N]} \times \mathbb{S}_\Sigma$, so for each summand $Z$ in (13), summing $V_\pi Z V_{\pi^{-1}}$ over $R'$ equals $|R'| = \binom{N - 1}{r - 1}$ times the $\mathbb{S}_{[2, N]}$-group average $\overline{Z} := \frac{1}{(N-1)!} \sum_{\pi \in \mathbb{S}_{[2, N]}} V_\pi Z V_{\pi^{-1}}$. Because $\mathcal{Y}$ is multiplicity-free as an $(\mathbb{S}_{[2, N]} \times \mathbb{S}_\Sigma)$-module, Schur's Lemma gives:
- $\overline{X_{\eta, \zeta}} = 0$;
- $\overline{\Pi^{\bar\zeta}_{\bar\eta_{[r]}, \bar\eta_1}} = \frac{\dim \bar\eta_{[r]}}{\dim \bar\eta_1} \Pi^{\bar\zeta}_{\bar\eta_1}$;
- $\overline{\Pi^{\bar\zeta}_{\bar\eta_{[r]}, id_{\{2, \dots, r\}}, \bar\zeta_1}} = \frac{\dim \bar\eta_{[r]}}{\dim \bar\zeta_1} \Pi^{\bar\zeta}_{\bar\zeta_1}$ (since $\operatorname{Tr}(\Pi^{\bar\zeta}_{\bar\eta_{[r]}, id_{\{2, \dots, r\}}, \bar\zeta_1}) = \dim \bar\eta_{[r]} \cdot \dim \bar\zeta$ and $\operatorname{Tr}(\Pi^{\bar\zeta}_{\bar\zeta_1}) = \dim \bar\zeta_1 \cdot \dim \bar\zeta$).

Substituting into (10), using $\binom{N - 1}{r - 1} c_k^2 = \frac{r}{N} (K - k)^2$, and re-indexing the second sum over $\zeta \vdash k + 1$ and $\eta < \zeta$:
$$\sum_{\pi \in R'} V_\pi (B')^* B' V_{\pi^{-1}} \;\preceq\; \sum_{k=0}^{K-1} \frac{r (K - k)^2}{N} \left[ \sum_{\eta \vdash k} \sum_{\zeta > \eta} \frac{(r - 1)^2}{d_1^2} \frac{\dim \bar\eta_{[r]}}{\dim \bar\eta_1} \Pi^{\bar\zeta}_{\bar\eta_1} + (r - 1) \sum_{\zeta \vdash k + 1} \left(\sum_{\eta < \zeta} \frac{\dim \bar\eta_{[r]}}{\dim \bar\zeta_1}\right) \Pi^{\bar\zeta}_{\bar\zeta_1} \right]. \tag{14}$$

All projectors $\Pi^{\bar\zeta}_{\bar\eta_1}$ (having $k + 1$ boxes below Row $1$ in $\bar\zeta$ and $k$ in $\bar\eta_1$) and $\Pi^{\bar\zeta}_{\bar\zeta_1}$ (having $k + 1$ boxes below Row $1$ in both $\bar\zeta$ and $\bar\zeta_1$) across all $0 \le k \le K - 1$ are **pairwise orthogonal**. Bounding each coefficient:
1. For each $\Pi^{\bar\zeta}_{\bar\eta_1}$: using $d_1 > N/2$, $\dim \bar\eta_{[r]} \le \dim \bar\eta_1$, $K \le N^{2/3}$, and $4r \le N^{2/3}$:
$$\frac{r (K - k)^2}{N} \cdot \frac{(r - 1)^2}{d_1^2} \frac{\dim \bar\eta_{[r]}}{\dim \bar\eta_1} \le \frac{4 r (r - 1)^2 K^2}{N^3} \le (r - 1)^2 \cdot \frac{4 r}{N^{5/3}} \le \frac{(r - 1)^2}{N} < r^2.$$
2. For each $\Pi^{\bar\zeta}_{\bar\zeta_1}$ ($\zeta \vdash k + 1$): by Lemma 2 (Part 2, valid since $N - r - 2(k + 1) \ge N - r - 2K > 0$), $\sum_{\eta < \zeta} \frac{\dim \bar\eta_{[r]}}{\dim \bar\zeta_1} \le \frac{2(k + 1)}{N - r + 1}$. By AM–GM on $(K - k, K - k, 2(k + 1))$, we have $(K - k)^2 (k + 1) \le \frac{4}{27}(K + 1)^3$. Using $K + 1 \le \frac{37}{36} N^{2/3}$ and $N - r + 1 > \frac{23}{24} N$:
$$\frac{r (r - 1) (K - k)^2}{N} \cdot \frac{2(k + 1)}{N - r + 1} \le \frac{8}{27}\, r(r - 1) \frac{(37/36)^3}{23/24} < 0.34\, r^2 < r^2.$$

Hence $\sum_{\pi \in R'} V_\pi (B')^* B' V_{\pi^{-1}} \preceq r^2 I$. By Lemma 6 (Part 1), $\|\Delta_1 \circ \Gamma'\| \le 2 r$. $\square$

---

## 6. Upper Bound on $\|\Delta_1 \circ \Gamma''\|$

Write $M = r M_{\mathcal{A}} - (r - 1) M_{\mathcal{B}}$, where
$$M_{\mathcal{A}} := \sum_{k=0}^{K-1} c_k \sum_{\eta \vdash k} \Pi_{\bar\eta_{[r]},\, \bar\eta_1} \Pi_{id_{[r]}}, \qquad M_{\mathcal{B}} := \sum_{k=0}^{K-1} c_k \sum_{\eta \vdash k} \Pi^{\bar\eta}_{\bar\eta_{[r]}}.$$

**Proposition 2.** *For all $r \ge 2$ and $N \ge \max(216, \lceil 8 r^{3/2} \rceil)$, there exist $B''_{\mathcal{A}}, B''_{\mathcal{B}} \in \mathrm{End}(\mathcal{Y})$ satisfying $\Delta_{r+1}^{\mathcal{Y}} \circ B''_{\mathcal{A}} = \Delta_{r+1}^{\mathcal{Y}} \circ M_{\mathcal{A}}$, $\Delta_{r+1}^{\mathcal{Y}} \circ B''_{\mathcal{B}} = \Delta_{r+1}^{\mathcal{Y}} \circ M_{\mathcal{B}}$, and*
$$(B''_{\mathcal{A}})^* B''_{\mathcal{A}} \;\preceq\; \frac{1}{\binom{N}{r}} I, \qquad (B''_{\mathcal{B}})^* B''_{\mathcal{B}} \;\preceq\; \frac{1}{\binom{N}{r}} I.$$
*Consequently, $\|\Delta_1 \circ \Gamma''\| \le 2(2r - 1) < 4 r$.*

**Proof.**

### 6.1 Construction and Bound for $B''_{\mathcal{A}}$

Write $M_{\mathcal{A}} = A \, \Pi_{id_{[r]}}$, where $A := \sum_{k=0}^{K-1} c_k \sum_{\eta \vdash k} \Pi_{\bar\eta_{[r]}, \bar\eta_1}$. Because $\Pi_{id_{[r]}} \in \mathbb{R}[\mathbb{S}_{[r]}]$ fixes coordinate $r + 1$, by (7) any $A'$ with $\Delta_{r+1}^{\mathcal{Y}} \circ A' = \Delta_{r+1}^{\mathcal{Y}} \circ A$ yields $B''_{\mathcal{A}} := A' \Pi_{id_{[r]}}$ with $\Delta_{r+1}^{\mathcal{Y}} \circ B''_{\mathcal{A}} = \Delta_{r+1}^{\mathcal{Y}} \circ M_{\mathcal{A}}$.

For each $0 \le k \le K - 1$ and $\eta \vdash k$, decompose $\Pi_{\bar\eta_{[r]}, \bar\eta_1}$ along the branching rule $\mathbb{S}_{[r+1, N]} \to \mathbb{S}_{[r+2, N]}$:
$$\Pi_{\bar\eta_{[r]}, \bar\eta_1} = \Pi_{\bar\eta_{[r+1]}, \bar\eta_1} + \sum_{\theta < \eta} \Pi_{\bar\theta_{[r+1]}, \bar\eta_{[r]}, \bar\eta_1},$$
noting $\Pi_{\bar\eta_{[r+1]}, \bar\eta_{[r]}, \bar\eta_1} = \Pi_{\bar\eta_{[r+1]}, \bar\eta_1}$ since $\bar\eta_1 / \bar\eta_{[r+1]}$ consists of $r$ boxes all in Row $1$.

For each $1 \le k \le K - 1$, $\eta \vdash k$, and $\theta < \eta$ ($b^* = \eta \setminus \theta = (r^*, c^*)$, $r^* \ge 2$, $c^* \le k$), apply Lemma 3 inside the $\mathbb{S}_{[2, N]}$-irrep $W_{\bar\eta_1}$ with $A_{\mathrm{sub}} = [2, N]$, $B = [r+2, N]$, ordered coordinates $(a_1, \dots, a_r) := (r + 1, r, \dots, 2)$ ($\ell = r - 1$, $H_{\mathrm{sym}} = \mathbb{S}_{\{2, \dots, r\}}$), $\mu = \bar\theta_{[r+1]}$, and $\lambda = \bar\eta_1$:
- The axial distance from $b^*$ to $(1, N - 1 - k)$ in $\bar\eta_1$ is
$$d_A := (N - k - 2) - (c^* - r^*) \ge (N - k - 2) - (k - 2) = N - 2k \ge N - 2K + 2,$$
so by (1), $d_A - (r - 2) \ge N - 2K - r + 4 > N / 2 > 2$ (ensuring $d_A \ge \ell + 1 = r$ and positive denominators).
- Restricting $W_{\bar\eta_1}$ to $\mathbb{S}_{[2, N] \setminus \{r+1\}}$, the only irreps between $\bar\theta_{[r+1]}$ and $\bar\eta_1$ are $\bar\theta_{1, r+1}$ and $\bar\eta_{1, r+1}$. Thus inside the $2$-dimensional $\mathbb{S}_{\{2, \dots, r\}}$-invariant multiplicity space, $|u_1\rangle\langle u_1|$ and $|u_2\rangle\langle u_2|$ lift to
$$\Pi^{(1)}_{\theta, \eta} := \Pi_{\bar\theta_{[r+1]},\, \bar\theta_{1, r+1},\, \bar\eta_1}, \qquad \Pi^{(2)}_{\theta, \eta} := \Pi_{\bar\theta_{[r+1]},\, id_{\{2, \dots, r\}},\, \bar\eta_{1, r+1},\, \bar\eta_1},$$
while $|w_1\rangle\langle w_1|$ lifts to $\Pi_{\bar\theta_{[r+1]}, \bar\eta_{[r]}, \bar\eta_1}$.
- By Lemma 3 (Part 3), setting $\sin^2\phi_{\theta, \eta} := \frac{r - 1}{d_A (d_A - r + 2)}$,
$$\Pi_{\bar\theta_{[r+1]}, \bar\eta_{[r]}, \bar\eta_1} = \Pi^{(1)}_{\theta, \eta} + E_{\theta, \eta}, \qquad E_{\theta, \eta} := \sin^2\phi_{\theta, \eta}\, \big(\Pi^{(2)}_{\theta, \eta} - \Pi^{(1)}_{\theta, \eta}\big) + \sin\phi_{\theta, \eta}\cos\phi_{\theta, \eta}\, \Pi_{\theta, \eta}^{(1 \leftrightarrow 2)}, \tag{15}$$
where $\Pi_{\theta, \eta}^{(1 \leftrightarrow 2)}$ is the symmetric involution swapping $\Pi^{(1)}_{\theta, \eta}$ and $\Pi^{(2)}_{\theta, \eta}$. Directly from the $2 \times 2$ identity $\begin{pmatrix} -\sin^2\phi & \sin\phi\cos\phi \\ \sin\phi\cos\phi & \sin^2\phi \end{pmatrix}^2 = \sin^2\phi\, I_2$,
$$(E_{\theta, \eta})^* E_{\theta, \eta} = \sin^2\phi_{\theta, \eta}\, \big(\Pi^{(1)}_{\theta, \eta} + \Pi^{(2)}_{\theta, \eta}\big). \tag{16}$$

Telescoping the main sum using the branching rule $\mathbb{S}_{[2, N] \setminus \{r+1\}} \to \mathbb{S}_{[2, N]}$ ($\sum_{\eta > \theta} \Pi_{\bar\theta_{[r+1]}, \bar\theta_{1, r+1}, \bar\eta_1} = \Pi_{\bar\theta_{[r+1]}, \bar\theta_{1, r+1}} - \Pi_{\bar\theta_{[r+1]}, \bar\theta_1}$, setting $c_K := 0$ so $c_j - c_{j+1} = \frac{1}{\sqrt{\binom{N}{r}}}$ for all $0 \le j \le K - 1$):
$$A = \frac{1}{\sqrt{\binom{N}{r}}} \sum_{j=0}^{K-1} \sum_{\theta \vdash j} \Pi_{\bar\theta_{[r+1]}, \bar\theta_1} + \sum_{j=0}^{K-2} c_{j+1} \sum_{\theta \vdash j} \Pi_{\bar\theta_{[r+1]}, \bar\theta_{1, r+1}} + \sum_{k=1}^{K-1} c_k \sum_{\eta \vdash k} \sum_{\theta < \eta} E_{\theta, \eta}.$$
Because every $\Pi_{\bar\theta_{[r+1]}, \bar\theta_{1, r+1}} \in \mathbb{R}[\mathbb{S}_{[N] \setminus \{r+1\}}]$ satisfies $\Delta_{r+1}^{\mathcal{Y}} \circ \Pi_{\bar\theta_{[r+1]}, \bar\theta_{1, r+1}} = 0$ by (7), dropping the middle sum defines $A'$ with $\Delta_{r+1}^{\mathcal{Y}} \circ A' = \Delta_{r+1}^{\mathcal{Y}} \circ A$ and $B''_{\mathcal{A}} := A' \Pi_{id_{[r]}}$.

All summands of $A'$ occupy pairwise distinct $(\mathbb{S}_{[r+2, N]}, \mathbb{S}_{[2, N]})$-irrep pairs $(\bar\theta_{[r+1]}, \bar\theta_1)$ and $(\bar\theta_{[r+1]}, \bar\eta_1)$ ($\theta < \eta$), so they are pairwise orthogonal on both left and right. By (16),
$$(A')^* A' = \frac{1}{\binom{N}{r}} \sum_{j=0}^{K-1} \sum_{\theta \vdash j} \Pi_{\bar\theta_{[r+1]}, \bar\theta_1} + \sum_{k=1}^{K-1} \frac{(K - k)^2}{\binom{N}{r}} \sum_{\eta \vdash k} \sum_{\theta < \eta} \sin^2\phi_{\theta, \eta}\, \big(\Pi^{(1)}_{\theta, \eta} + \Pi^{(2)}_{\theta, \eta}\big).$$
Since $d_A > d_A - r + 2 > N/2$, $K \le N^{2/3}$, and $4r \le N^{2/3}$,
$$\frac{(K - k)^2}{\binom{N}{r}} \sin^2\phi_{\theta, \eta} \le \frac{K^2}{\binom{N}{r}} \cdot \frac{r - 1}{(N / 2)^2} = \frac{1}{\binom{N}{r}} \cdot \frac{4(r - 1) K^2}{N^2} \le \frac{1}{\binom{N}{r}} \cdot \frac{4(r - 1)}{N^{2/3}} < \frac{1}{\binom{N}{r}}.$$
Hence $(A')^* A' \preceq \frac{1}{\binom{N}{r}} I$, and therefore $(B''_{\mathcal{A}})^* B''_{\mathcal{A}} = \Pi_{id_{[r]}} (A')^* A' \Pi_{id_{[r]}} \preceq \frac{1}{\binom{N}{r}} I$.

### 6.2 Construction and Bound for $B''_{\mathcal{B}}$

Replacing $\mathbb{S}_{[2, N]}$ by $\mathbb{S}_{[N]}$, decompose each $\Pi^{\bar\eta}_{\bar\eta_{[r]}} = \Pi^{\bar\eta}_{\bar\eta_{[r+1]}} + \sum_{\theta < \eta} \Pi^{\bar\eta}_{\bar\theta_{[r+1]}, \bar\eta_{[r]}}$. For $1 \le k \le K - 1$, $\eta \vdash k$, and $\theta < \eta$, apply Lemma 3 inside $W_{\bar\eta}$ with $A_{\mathrm{sub}} = [N]$, $B = [r+2, N]$, ordered coordinates $(a_1, \dots, a_{r+1}) := (r + 1, r, \dots, 1)$ ($\ell = r$, $H_{\mathrm{sym}} = \mathbb{S}_{[r]}$), $\mu = \bar\theta_{[r+1]}$, and $\lambda = \bar\eta$:
- The axial distance from $b^*$ to $(1, N - k)$ in $\bar\eta$ is
$$D_B := (N - k - 1) - (c^* - r^*) \ge (N - k - 1) - (k - 2) = N - 2k + 1 \ge N - 2K + 3,$$
so by (1), $D_B - (r - 1) \ge N - 2K - r + 4 > N / 2 > 2$ (ensuring $D_B \ge \ell + 1 = r + 1$).
- Inside the $2$-dimensional $\mathbb{S}_{[r]}$-invariant multiplicity space, $|u_1\rangle\langle u_1|$ and $|u_2\rangle\langle u_2|$ lift to $\widetilde{\Pi}^{(1)}_{\theta, \eta} := \Pi^{\bar\eta}_{\bar\theta_{[r+1]}, \bar\theta_{r+1}}$ and $\widetilde{\Pi}^{(2)}_{\theta, \eta} := \Pi^{\bar\eta}_{\bar\theta_{[r+1]}, id_{[r]}, \bar\eta_{r+1}}$, while $|w_1\rangle\langle w_1|$ lifts to $\Pi^{\bar\eta}_{\bar\theta_{[r+1]}, \bar\eta_{[r]}}$.
- By Lemma 3 (Part 3), with $\sin^2\psi_{\theta, \eta} := \frac{r}{D_B (D_B - r + 1)}$, $\Pi^{\bar\eta}_{\bar\theta_{[r+1]}, \bar\eta_{[r]}} = \widetilde{\Pi}^{(1)}_{\theta, \eta} + \widetilde{E}_{\theta, \eta}$ with $(\widetilde{E}_{\theta, \eta})^* \widetilde{E}_{\theta, \eta} = \sin^2\psi_{\theta, \eta}\, (\widetilde{\Pi}^{(1)}_{\theta, \eta} + \widetilde{\Pi}^{(2)}_{\theta, \eta})$.

Telescoping via $\mathbb{S}_{[N] \setminus \{r+1\}} \to \mathbb{S}_{[N]}$ ($\sum_{\eta > \theta} \Pi^{\bar\eta}_{\bar\theta_{[r+1]}, \bar\theta_{r+1}} = \Pi_{\bar\theta_{[r+1]}, \bar\theta_{r+1}} - \Pi^{\bar\theta}_{\bar\theta_{[r+1]}}$) yields
$$M_{\mathcal{B}} = \frac{1}{\sqrt{\binom{N}{r}}} \sum_{j=0}^{K-1} \sum_{\theta \vdash j} \Pi^{\bar\theta}_{\bar\theta_{[r+1]}} + \sum_{j=0}^{K-2} c_{j+1} \sum_{\theta \vdash j} \Pi_{\bar\theta_{[r+1]}, \bar\theta_{r+1}} + \sum_{k=1}^{K-1} c_k \sum_{\eta \vdash k} \sum_{\theta < \eta} \widetilde{E}_{\theta, \eta}.$$
Dropping the middle sum (annihilated by $\Delta_{r+1}^{\mathcal{Y}}$ via (7)) yields $B''_{\mathcal{B}}$ with $\Delta_{r+1}^{\mathcal{Y}} \circ B''_{\mathcal{B}} = \Delta_{r+1}^{\mathcal{Y}} \circ M_{\mathcal{B}}$. All summands of $B''_{\mathcal{B}}$ occupy pairwise distinct $(\mathbb{S}_{[r+2, N]}, \mathbb{S}_{[N]})$-irrep pairs $(\bar\theta_{[r+1]}, \bar\theta)$ and $(\bar\theta_{[r+1]}, \bar\eta)$, so they are pairwise orthogonal, and
$$\frac{(K - k)^2}{\binom{N}{r}} \sin^2\psi_{\theta, \eta} \le \frac{K^2}{\binom{N}{r}} \cdot \frac{r}{(N / 2)^2} \le \frac{1}{\binom{N}{r}} \cdot \frac{4 r}{N^{2/3}} \le \frac{1}{\binom{N}{r}}.$$
Therefore $(B''_{\mathcal{B}})^* B''_{\mathcal{B}} \preceq \frac{1}{\binom{N}{r}} I$.

### 6.3 Concluding Proposition 2 and Theorem 1

Put $B'' := r B''_{\mathcal{A}} - (r - 1) B''_{\mathcal{B}}$, so $\Delta_{r+1}^{\mathcal{Y}} \circ B'' = \Delta_{r+1}^{\mathcal{Y}} \circ M$. Define the column-stacked matrices $\widetilde{B}''_{\mathcal{A}}, \widetilde{B}''_{\mathcal{B}}, \widetilde{B}'' : \mathcal{Y} \to \bigoplus_{\pi \in R''} \mathcal{Y}$ with blocks $V_\pi B''_{\mathcal{A}} V_{\pi^{-1}}$, $V_\pi B''_{\mathcal{B}} V_{\pi^{-1}}$, and $V_\pi B'' V_{\pi^{-1}}$. Then
$$\|\widetilde{B}''_{\mathcal{A}}\|^2 = \left\|\sum_{\pi \in R''} V_\pi (B''_{\mathcal{A}})^* B''_{\mathcal{A}} V_{\pi^{-1}}\right\| \le |R''| \cdot \frac{1}{\binom{N}{r}} = \frac{\binom{N - 1}{r}}{\binom{N}{r}} = \frac{N - r}{N} \le 1,$$
and identically $\|\widetilde{B}''_{\mathcal{B}}\|^2 \le 1$. By Lemma 6 (Part 2) and the triangle inequality,
$$\|\Delta_1 \circ \Gamma''\| \le 2 \|\widetilde{B}''\| \le 2 r \|\widetilde{B}''_{\mathcal{A}}\| + 2(r - 1) \|\widetilde{B}''_{\mathcal{B}}\| \le 2(2r - 1) < 4 r.$$
This proves Proposition 2. $\square$

**Proof of Theorem 1.**
Combining Section 4 (equality across all $i \in [N]$), (6), Proposition 1, and Proposition 2 yields, for every $i \in [N]$,
$$\|\Delta_i \circ \Gamma\| = \|\Delta_1 \circ \Gamma\| \le \sqrt{(2r)^2 + (4r)^2} = \sqrt{20}\, r < 5 r.$$
Together with Lemma 5 ($\|\Gamma\| \ge \lfloor N^{2/3} \rfloor$) and monotonicity in $M \ge N$, we conclude
$$\mathrm{Adv}^\pm\!\big(\operatorname{ModED}_{N, M}^{(r)}\big) \;\ge\; \mathrm{Adv}^\pm\!\big(\operatorname{ModED}_{N, N}^{(r)}\big) \;\ge\; \frac{\|\Gamma\|}{\max_{i \in [N]} \|\Delta_i \circ \Gamma\|} \;\ge\; \frac{\lfloor N^{2/3} \rfloor}{5 r}$$
for every $r \ge 2$, every $N \ge \max(216, \lceil 8 r^{3/2} \rceil)$, and every $M \ge N$. For fixed $r \ge 2$, the negative-weight adversary theorem gives $Q_2(\operatorname{ModED}_{N, M}^{(r)}) = \Omega_r(N^{2/3})$, matching Ambainis's $O(N^{2/3})$ quantum walk algorithm. $\square$

---

## 7. Exact Mechanical Verification

The companion pure-stdlib exact rational verification script `verify.py` (using only exact `int` and `fractions.Fraction` arithmetic — zero `float`, `complex`, `/`, negative exponents, or external libraries) verifies:
1. **Suite 1 (Exact Group-Algebra & Representation Identities in $\mathbb{Q}[\mathbb{S}_N]$):** For $(N, r) \in \{(4, 2), (4, 3), (5, 2), (5, 3), (5, 4), (6, 2), (6, 3), (6, 4)\}$, verifies with exact rational equality (`==`): (4), (5), (8), (12) ($T^2 \Pi_{id_{\{2,\dots,r\}}} = ((r-1)I + (r-2)T)\Pi_{id_{\{2,\dots,r\}}}$), exact $\bar\eta$-cancellation in (9), pairwise orthogonality $(B'_{\eta'})^* B'_\eta = 0$, $\Delta_{r+1}^{\mathcal{Y}}$-annihilation of $\Pi_{\bar\theta_{[r+1]}, \bar\theta_{1, r+1}}$ and $\Pi_{\bar\theta_{[r+1]}, \bar\theta_{r+1}}$, exact Young-orthogonal-form overlaps $1 - \frac{r-1}{d_A(d_A - r + 2)}$ and $1 - \frac{r}{D_B(D_B - r + 1)}$ of Lemma 3, and exact Schur-averaged Gram identities (13)–(14).
2. **Suite 2 (Exact Literal String-Indexed Adversary Matrix $\widehat{\Gamma} \in \mathbb{Q}^{\mathcal{D}_1 \times \mathcal{D}_0}$):** For $(N = 4, r = 3, K = 1)$ ($|\mathcal{D}_0| = 24$, $|\mathcal{D}_1| = 48$) and $(N = 5, r = 3, K = 2)$ ($|\mathcal{D}_0| = 120$, $|\mathcal{D}_1| = 600$), constructs the exact rational scaled adversary matrix $\widehat{\Gamma}$ directly on strings in $[N]^N$, verifies exact independence of fiber representatives, verifies $\|\widehat{\Gamma} |u\rangle\|^2 = (r - 1)! \binom{N}{r} K^2$ identically, verifies the exact conjugation identity $V_{(1,i)} (\Delta_1 \circ \widehat{\Gamma})^T (\Delta_1 \circ \widehat{\Gamma}) V_{(1,i)} = (\Delta_i \circ \widehat{\Gamma})^T (\Delta_i \circ \widehat{\Gamma})$ entry-for-entry across all $i \in [N]$, verifies the exact isometry identities for $\Gamma'$ and $\Gamma''$, and certifies the exact rational spectral norm squared $\|\Delta_1 \circ \Gamma\|^2$ via entry-for-entry verification of the orthogonal idempotent decomposition $G_0 = \sum_{\lambda \vdash N}\sum_{\mu < \lambda} e_{\lambda, \mu}\Pi^\lambda_{\mu_1}$ (yielding exact $\|\Delta_1 \circ \Gamma\|^2 = 1/3$, $\mathrm{Adv}^\pm(\Gamma)^2 \ge 3$ at $N=4$, and exact $\|\Delta_1 \circ \Gamma\|^2 = 91/75$, $\mathrm{Adv}^\pm(\Gamma)^2 \ge 300/91$ at $N=5$, cross-checked by fraction-free Bareiss Sylvester criterion at $N=4$).
3. **Suite 3 (Exact Lemma 2, Lemma 3 Telescoping, and Non-Asymptotic Constant Verification):** Exhaustively verifies Lemma 2 (Parts 1 and 2) via exact integer hook-lengths ($198 + 232$ cases across $m \le 8$, $n \in \{20, 40, 100\}$, $r \in \{2, 3, 4, 5\}$); verifies the telescoping product of Lemma 3 in exact `Fraction` ($2175$ cases across $1 \le \ell \le 25$, $\ell + 1 \le d \le 100$); verifies the $2 \times 2$ identity (16) and AM–GM bound; and verifies all non-asymptotic constant inequalities in (1), Proposition 1, Proposition 2, and Theorem 1 across $40$ regimes ($r \in \{2, 3, 4, 5, 10, 20, 50, 100\}$, $N \ge \max(216, \lceil 8 r^{3/2} \rceil)$).
