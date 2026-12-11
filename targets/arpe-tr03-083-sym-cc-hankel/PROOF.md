# Resolution of the Open Problems on Communication Complexity of Symmetric Boolean Functions (`ECCC TR03-083` §7)

**Target:** J. Arpe, A. Jakoby, and M. Liśkiewicz, *"One-Way Communication Complexity of Symmetric Boolean Functions"*, ECCC Technical Report `TR03-083` (2003), Section 7 (Conclusions and Open Problems, p. 21); journal version *RAIRO – Theoretical Informatics and Applications*, **39**(4):687–706 (2005), `DOI:10.1051/ita:2005037`.

---

## Executive Summary

A symmetric Boolean function $F : \{0,1\}^m \times \{0,1\}^n \to \{0,1\}$ has the form $F(X,Y) = f(|X| + |Y|)$ for a univariate predicate $f : \{0, 1, \dots, m+n\} \to \{0,1\}$, where $|X|$ and $|Y|$ denote Hamming weights. After removing duplicate rows and columns, its communication matrix is the $(m+1) \times (n+1)$ Boolean **Hankel matrix** $H_{i,j} = f(i+j)$ ($0 \le i \le m$, $0 \le j \le n$). Arpe, Jakoby, and Liśkiewicz (`TR03-083`) completely characterized deterministic one-way communication complexity for symmetric Boolean functions and left open in Section 7: (i) two-way deterministic communication complexity with unbounded rounds—in particular, the **Log-Rank Conjecture** for symmetric Boolean functions / Boolean Hankel matrices; (ii) two-way deterministic communication complexity with a **bounded number of rounds** $r$; and (iii) whether their one-way direction-symmetry theorems extend to **nondeterministic and randomized** (bounded-error and Las Vegas) one-way protocols.

We resolve all three problems:

1. **Theorem 1 (Log-Rank Conjecture for Symmetric Boolean Functions / Boolean Hankel Matrices):**
   - **(a) Upper Bound:** For every $m, n \ge 0$ and every symmetric Boolean function $F(X,Y) = f(|X|+|Y|)$ with real rank $r = \mathrm{rank}_{\mathbb{R}}(M_F) = \mathrm{rank}_{\mathbb{R}}(H) \ge 2$,
     $$D(F) = D(H) = O\!\left(\frac{(\log_2 r)^4}{(\log_2 \log_2 r)^3}\right),$$
     with explicit bound $D(F) \le 4 + 256\,\frac{(\log_2 r)^3(\lceil \log_2 r\rceil + 1)}{(\log_2\log_2 r)^3}$ for all $r \ge 4$ (and $D(F) \le 100$ for $r \in \{2,3\}$; $D(F) \le 2$ for $r=1$; $D(F)=0$ for $r=0$), achieved in $O\big((\log r / \log\log r)^2\big)$ rounds. Thus the **Log-Rank Conjecture holds for all symmetric Boolean functions (all Boolean Hankel matrices)**.
   - **(b) Superlinear Lower Bound:** Linear log-rank fails even for balanced ($m=n$) symmetric Boolean functions: there is an explicit family $F_t$ with $r_t = \mathrm{rank}_{\mathbb{R}}(M_{F_t}) \to \infty$ satisfying
     $$D(F_t) \ge R_{1/3}(F_t) = \Omega\!\left(\left(\frac{\log_2 r_t}{\log_2 \log_2 r_t}\right)^{\log_3 6}\right) \qquad (\log_3 6 \approx 1.6309).$$

2. **Theorem 2 (Infinite Exponential Bounded-Round Deterministic Hierarchy for Balanced Symmetric Boolean Functions):**
   Generalizing `TR03-083` Theorem 7 ($r=1$ vs. $r=2$) to every $r \ge 1$ and balanced inputs $m = n$, for every integer $r \ge 1$ and every $K \ge 12$, there exists an explicit symmetric Boolean function $F_{r,K} : \{0,1\}^m \times \{0,1\}^m \to \{0,1\}$ (with $\log_2 m = \Theta(r K^r \log K)$) such that
   $$D_{r+1}(F_{r,K}) = O(r^2 \log K) = O(r \log\log m), \qquad D_r(F_{r,K}) > \frac{K}{4} - 2 = \Omega\!\left(\left(\frac{\log m}{r \log\log m}\right)^{1/r}\right),$$
   regardless of which party speaks first in the $r$-round protocol.

3. **Theorem 3 (One-Way Direction Symmetry Across Nondeterministic, Unambiguous, Las Vegas, Bounded-Error Randomized, and Quantum Models):**
   For every symmetric Boolean function $F : \{0,1\}^m \times \{0,1\}^n \to \{0,1\}$ with $m \le n$ and reduced Hankel matrix $H \in \{0,1\}^{(m+1)\times(n+1)}$:
   - **(a) Nondeterministic, Unambiguous, and Las Vegas One-Way:** $N^{A\to B}(F) = N^{B\to A}(F) = \lceil \log_2 \mathrm{rank}_{\mathbb{B}}(H) \rceil$ and $U^{A\to B}(F) = U^{B\to A}(F) = \lceil \log_2 \mathrm{rank}_{\mathrm{bin}}(H) \rceil$ hold identically; for Las Vegas one-way protocols (public- or private-coin $R_{0,\varepsilon}$) and unentangled quantum Las Vegas one-way protocols ($Q_{0,\varepsilon}$, with or without public coins) with give-up probability $\varepsilon \in [0,1)$, both $R_{0,\varepsilon}^{A\to B}(F) \le D_1^{A\to B}(F) \le \left\lceil \frac{1}{1-\varepsilon} R_{0,\varepsilon}^{B\to A}(F) \right\rceil$ and $Q_{0,\varepsilon}^{A\to B}(F) \le D_1^{A\to B}(F) \le \left\lceil \frac{1}{1-\varepsilon} Q_{0,\varepsilon}^{B\to A}(F) \right\rceil$ hold unconditionally (tight with the ceiling, e.g. at $m=5, n=6, \varepsilon=1/5$).
   - **(b) Non-Maximal Universal Constant-Factor Symmetry ($\#\mathrm{row}(H) < m+1$):** Let $\lambda \ge 1$ be the minimal periodicity parameter of `TR03-083` Theorem 1. For every one-way model $\mathcal{C} \in \{R_\varepsilon^{\mathrm{pub}}, R_\varepsilon^{\mathrm{priv}}, R_{0,\varepsilon}, Q_\varepsilon, Q_\varepsilon^*\}$ (preserving the exact error $\varepsilon$ with zero error inflation):
     - if $\lambda \mid (n - m)$, then $\mathcal{C}^{A\to B}(F) = \mathcal{C}^{B\to A}(F)$ **exactly**;
     - for all $m \le n$ with $\#\mathrm{row}(H) < m+1$, $\frac{1}{2}(\mathcal{C}^{B\to A}(F) - 1) \le \mathcal{C}^{A\to B}(F) \le 2\,\mathcal{C}^{B\to A}(F) + 1$.
   - **(c) Strict Failure of Exact Non-Maximal Symmetry and Reversal of Shorter-Party Optimality ($\lambda \nmid (n-m)$):** Unlike deterministic one-way complexity (`TR03-083` Theorems 2 and 4), exact equality and shorter-party optimality both fail for bounded-error randomized one-way complexity even in the non-maximal regime with $m < n$:
     - For $m = 4 < n = 5$ and $f = (1,1,0,1,0,1,0,1,0,0)$ ($\#\mathrm{row} = \#\mathrm{col} = 4 < 5$, $\lambda = 2$), $\mathrm{VC}(H^T) = 2 > 1 = \mathrm{VC}(H)$ and for $3$-message public-coin one-way protocols $\varepsilon_{A\to B}(H,3) = \frac{2}{15} > \frac{1}{8} = \varepsilon_{B\to A}(H,3)$, giving $S_{1/8}^{\mathrm{pub},A\to B}(F) = 4 > 3 = S_{1/8}^{\mathrm{pub},B\to A}(F)$.
     - For $m = 5 < n = 6$ and $f = (1,1,0,0,1,0,0,1,0,0,1,1)$ ($\#\mathrm{row} = \#\mathrm{col} = 5 < 6$, $\lambda = 3$), for $1$-bit ($2$-message) public-coin one-way protocols $\varepsilon_{A\to B}(H,2) = \frac{5}{18} > \frac{27}{98} = \varepsilon_{B\to A}(H,2)$, giving a strict bit-level reversal $R_{27/98}^{\mathrm{pub},A\to B}(F) = 2 > 1 = R_{27/98}^{\mathrm{pub},B\to A}(F)$.
   - **(d) Maximal Regime ($m < n$, $\#\mathrm{row}(H) = m+1$):** Binary de Bruijn sequences ($n = 2^{m+1}-1$) exhibit an exponential separation $R_\varepsilon^{\mathrm{pub},A\to B}(F),\, Q_\varepsilon^{A\to B}(F) \le D_1^{A\to B}(F) = \lceil \log_2(m+1) \rceil$ vs. $R_\varepsilon^{\mathrm{pub},B\to A}(F), Q_\varepsilon^{B\to A}(F) \ge (1 - H_2(\varepsilon))(m+1) = \Omega(m)$. Conversely, an explicit Block-of-Index Hankel matrix ($m = 2^k - 1 < n = k(2m+2)+m$) achieves an exponential **reverse** VC-dimension gap $\mathrm{VC}(H^T) \ge k$ vs. $\mathrm{VC}(H) \le \log_2 k + O(\log\log k)$. We also note universal upper bounds $R_\varepsilon^{\mathrm{pub},A\to B}(F) \le \min\big(\lceil \frac{n+1}{m+1} \rceil R_\varepsilon^{\mathrm{pub},B\to A}(F),\, 2^{R_\varepsilon^{\mathrm{pub},B\to A}(F)},\, \lceil \log_2(m+1) \rceil\big)$ and leave cleanly open whether $R_\varepsilon^{\mathrm{pub},A\to B}(F) = \omega(R_\varepsilon^{\mathrm{pub},B\to A}(F))$ can occur in the maximal regime $m < n$.

---

## 1. Preliminaries and Notation

For a non-negative integer $s$, write $[s] := \{0, 1, \dots, s\}$ (following `TR03-083`) and for $K \ge 1$ write $\mathbb{Z}_K := \{0, 1, \dots, K-1\}$ equipped with addition modulo $K$.

- **Symmetric Boolean Functions and Hankel Matrices:** A Boolean function $F : \{0,1\}^m \times \{0,1\}^n \to \{0,1\}$ is *symmetric* if $F(X,Y)$ depends only on $|X| + |Y|$, i.e., $F(X,Y) = f(|X|+|Y|)$ for a function $f : [m+n] \to \{0,1\}$. Its communication matrix $M_F \in \{0,1\}^{2^m \times 2^n}$ is obtained by duplicating each row $i \in [m]$ exactly $\binom{m}{i}$ times and each column $j \in [n]$ exactly $\binom{n}{j}$ times from the $(m+1)\times(n+1)$ **Boolean Hankel matrix**
  $$H = (H_{i,j})_{0 \le i \le m,\, 0 \le j \le n}, \qquad H_{i,j} = f(i + j).$$
  Because duplicating rows or columns preserves real matrix rank and every communication complexity measure studied here (deterministic, bounded-round, one-way deterministic/nondeterministic/unambiguous/Las Vegas/randomized/quantum, and VC-dimension), we work directly with $H$ and inputs $(x,y) \in [m] \times [n]$.
- **Communication Models:**
  - $D(F) = D(H)$ denotes standard two-way deterministic communication complexity (Kushilevitz–Nisan [KN97]), where at each leaf of the protocol tree both players know the output $F(X,Y)$.
  - $D_r^{A\to B}(F)$ (resp. $D_r^{B\to A}(F)$) denotes the minimum total bits exchanged by a deterministic $r$-round protocol in which Alice (resp. Bob) sends the first message, players alternate messages for $r$ rounds, and the receiver of the $r$-th message outputs $F(X,Y)$. Set $D_r(F) := \min\big(D_r^{A\to B}(F),\, D_r^{B\to A}(F)\big)$. Note that $r=1$ recovers the one-way complexities $D_1^{A\to B}(F) = C^{A\to B}(F) = \lceil \log_2 \#\mathrm{row}(H) \rceil$ and $D_1^{B\to A}(F) = C^{B\to A}(F) = \lceil \log_2 \#\mathrm{col}(H) \rceil$ of `TR03-083`, and $r=2$ matches `TR03-083` Lemma 5.
  - $R_\varepsilon^{\mathrm{pub},A\to B}(F)$ and $R_\varepsilon^{\mathrm{priv},A\to B}(F)$ denote public-coin and private-coin bounded-error one-way randomized communication complexities with worst-case error $\le \varepsilon$; $S_\varepsilon^{\mathrm{pub},A\to B}(F)$ is the minimum message-alphabet size $K$ (so $R_\varepsilon^{\mathrm{pub},A\to B}(F) = \lceil \log_2 S_\varepsilon^{\mathrm{pub},A\to B}(F) \rceil$); $R_{0,\varepsilon}^{A\to B}(F)$ denotes one-way Las Vegas (zero-error, give-up probability $\le \varepsilon$); $Q_\varepsilon^{A\to B}(F)$, $Q_\varepsilon^{*,A\to B}(F)$, and $Q_{0,\varepsilon}^{A\to B}(F)$ denote one-way quantum bounded-error (unentangled / entangled) and quantum Las Vegas complexities; $N^{A\to B}(F)$ and $U^{A\to B}(F)$ denote nondeterministic and unambiguous one-way complexities.
  - For a Boolean matrix $M \in \{0,1\}^{R \times C}$, let $\mathrm{VC}(M)$ denote the maximum size of a subset of **rows** shattered by columns of $M$ (so $R_\varepsilon^{\mathrm{pub},B\to A}(M) = \Omega(\mathrm{VC}(M))$), and $\mathrm{VC}(M^T)$ denote the maximum size of a subset of **columns** shattered by rows of $M$ (so $R_\varepsilon^{\mathrm{pub},A\to B}(M) = \Omega(\mathrm{VC}(M^T))$).
- **Efron–Stein Decomposition on Product Alphabets:** For finite nonempty alphabets $\Sigma_1, \dots, \Sigma_s$, equip $\Sigma := \prod_{i=1}^s \Sigma_i$ with the uniform product distribution and inner product $\langle u, v \rangle = \mathbb{E}_{z \sim \Sigma}[u(z) v(z)]$. For each subset $A \subseteq \{1, \dots, s\}$, define
  $$V_A := \big\{ h : \Sigma \to \mathbb{R} \;\big|\; h(z) \text{ depends only on } z_A, \text{ and } \mathbb{E}_{z_i}[h(z)] = 0 \text{ for all } i \in A \big\}.$$
  The subspaces $\{V_A\}_{A \subseteq \{1,\dots,s\}}$ are pairwise orthogonal: if $A \neq B$, pick $i \in A \triangle B$ (say $i \in A \setminus B$); then for $h_A \in V_A$ and $h_B \in V_B$, $\langle h_A, h_B \rangle = \mathbb{E}_{z_{-i}}[h_B(z_B)\,\mathbb{E}_{z_i}[h_A(z_A)]] = 0$. Moreover, $\dim V_A = \prod_{i \in A}(|\Sigma_i| - 1)$, so $\sum_A \dim V_A = \prod_{i=1}^s |\Sigma_i| = \dim(\mathbb{R}^\Sigma)$. Hence every $g : \Sigma \to \mathbb{R}$ admits a **unique** orthogonal decomposition $g = \sum_{A \subseteq \{1,\dots,s\}} g_A$ with $g_A \in V_A$. Its **Efron–Stein degree** is $\deg_{\mathrm{ES}}(g) := \max\{|A| : g_A \not\equiv 0\}$ (with $\deg_{\mathrm{ES}}(0) = 0$).

---

## 2. Theorem 1: The Log-Rank Conjecture for Symmetric Boolean Functions

> **Theorem 1 (Log-Rank Conjecture for Symmetric Boolean Functions / Boolean Hankel Matrices).**
> Let $m, n \ge 0$, let $F : \{0,1\}^m \times \{0,1\}^n \to \{0,1\}$ be any symmetric Boolean function $F(X,Y) = f(|X|+|Y|)$, and let $r := \mathrm{rank}_{\mathbb{R}}(M_F) = \mathrm{rank}_{\mathbb{R}}(H)$.
> 1. *(Upper Bound)* If $r = 0$, $D(F) = 0$; if $r = 1$, $D(F) \le 2$; if $r \in \{2,3\}$, $D(F) \le 100$; and for all $r \ge 4$,
>    $$D(F) \le 4 + 256\,\frac{(\log_2 r)^3 (\lceil \log_2 r \rceil + 1)}{(\log_2 \log_2 r)^3} = O\!\left(\frac{(\log_2 r)^4}{(\log_2 \log_2 r)^3}\right),$$
>    realized by a deterministic protocol using at most $O\big((\log_2 r / \log_2\log_2 r)^2\big)$ rounds.
> 2. *(Superlinear Lower Bound)* There exists an explicit infinite family of balanced ($m = n$) symmetric Boolean functions $F_t : \{0,1\}^{m_t} \times \{0,1\}^{m_t} \to \{0,1\}$ with $r_t = \mathrm{rank}_{\mathbb{R}}(M_{F_t}) \to \infty$ such that
>    $$D(F_t) \ge R_{1/3}(F_t) = \Omega\!\left(\left(\frac{\log_2 r_t}{\log_2 \log_2 r_t}\right)^{\log_3 6}\right) \qquad (\log_3 6 \approx 1.6309).$$

### 2.1 Proof of Theorem 1(a) (Upper Bound)

Since $H$ has $\{0,1\}$-entries, $\mathrm{rank}_{\mathbb{R}}(H) = \mathrm{rank}_{\mathbb{Q}}(H) = r$. By transposing $H$ if necessary (which preserves Hankel structure, rank, and $D(H)$), assume without loss of generality that $m \le n$.

- If $r = 0$, then $H \equiv 0$ and $D(H) = 0$.
- If $r = 1$, then $H = u v^T$ for nonzero $u \in \{0,1\}^{m+1}, v \in \{0,1\}^{n+1}$: Alice sends $u_x$ ($1$ bit); if $u_x = 0$ both output $0$, else Bob sends $v_y$ ($1$ bit) and both output $v_y$. Thus $D(H) \le 2$.
- Assume $r \ge 2$. If $m < \left\lceil \frac{r^2 + 5r}{4} \right\rceil$, then $m + 1 \le \left\lceil \frac{r^2 + 5r}{4} \right\rceil \le \frac{r^2 + 5r + 3}{4} \le 4 r^2$ (since $15 r^2 - 5r - 3 \ge 0$ for all $r \ge 1$). Alice sends $x \in [m]$ in $\lceil \log_2(m+1) \rceil \le 2\lceil \log_2 r \rceil + 2$ bits and Bob replies $f(x+y)$ in $1$ bit, giving $D(H) \le 2\lceil \log_2 r \rceil + 3$, which is well below the claimed bound.

Henceforth assume **$r \ge 2$** and **$m \ge \left\lceil \frac{r^2 + 5r}{4} \right\rceil$**. Observe that for every $r \ge 2$,
$$m \ge \left\lceil \frac{r^2 + 5r}{4} \right\rceil \ge 2r$$
(for $r=2$: $\lceil 14/4 \rceil = 4 = 2r$; for $r=3$: $\lceil 24/4 \rceil = 6 = 2r$; for $r \ge 4$: $(r^2+5r)/4 \ge 9r/4 > 2r$).

---

#### Lemma 2.1 (Finite Hankel Recurrence with Short Tail)
*Assume $m \le n$, $r = \mathrm{rank}_{\mathbb{Q}}(H) \ge 2$, and $m \ge 2r$. Then there exist integers $d, L \in \{0, 1, \dots, r\}$ and rational coefficients $c_0, \dots, c_{d-1} \in \mathbb{Q}$ such that the infinite linear recurrence sequence $\tilde{f} : \mathbb{N} \to \mathbb{Q}$ defined by*
$$\tilde{f}(t) = f(t) \quad (0 \le t < d), \qquad \tilde{f}(t) = \sum_{s=0}^{d-1} c_s \tilde{f}(t - d + s) \quad (t \ge d)$$
*(with $\tilde{f} \equiv 0$ if $d = 0$) satisfies $\tilde{f}(t) = f(t)$ for all $t \in \{0, 1, \dots, m + n - L\}$.*

**Proof.** Let $R_i = (f(i), f(i+1), \dots, f(i+n)) \in \mathbb{Q}^{n+1}$ be row $i$ of $H$ ($0 \le i \le m$). Because $r < m + 1$, the $r+1$ rows $R_0, R_1, \dots, R_r$ are linearly dependent over $\mathbb{Q}$. Let $d \in \{0, 1, \dots, r\}$ be the smallest index such that $R_d \in \mathrm{span}_{\mathbb{Q}}(R_0, \dots, R_{d-1})$ (with $\mathrm{span}(\emptyset) = \{0\}$). Write $R_d = \sum_{s=0}^{d-1} c_s R_s$ with $c_0, \dots, c_{d-1} \in \mathbb{Q}$. Comparing coordinates $j \in [n]$ gives
$$f(d + j) = \sum_{s=0}^{d-1} c_s f(s + j) \qquad \forall j \in \{0, 1, \dots, n\}.$$
Let $t^* \in \{d + n + 1, \dots, m + n + 1\}$ be the smallest integer $\le m + n$ where $f(t^*) \neq \sum_{s=0}^{d-1} c_s f(t^* - d + s)$, or set $t^* := m + n + 1$ if no such index exists. Put $L := m + n + 1 - t^* \ge 0$. By immediate induction on $t \in [0, t^* - 1]$, we have $f(t) = \tilde{f}(t)$ for all $t \in \{0, 1, \dots, m + n - L\}$.

It remains to show $L \le r$. If $L = 0$ this is trivial. Otherwise $t^* \le m + n$; set $k_0 := t^* - n$. Since $t^* \ge d + n + 1$, we have $d + 1 \le k_0 \le m$, and $L = m - k_0 + 1$. For each $u \in \{0, 1, \dots, L - 1\}$, we have $d < k_0 + u \le m$, so the vector
$$w_u := R_{k_0 + u} - \sum_{s=0}^{d-1} c_s R_{k_0 + u - d + s} \in \mathrm{rowspace}_{\mathbb{Q}}(H)$$
is well-defined. Its $j$-th entry ($0 \le j \le n$) is $(w_u)_j = f(k_0 + u + j) - \sum_{s=0}^{d-1} c_s f(k_0 + u + j - d + s)$:
- For every $j < n - u$, we have $d < k_0 \le k_0 + u + j < k_0 + n = t^*$, so $(w_u)_j = 0$ by minimality of $t^*$.
- For $j = n - u$, notice $n - u \ge n - (L - 1) = n - (m - k_0) \ge k_0 \ge 1$ (since $n \ge m$), so $n - u \in [n]$ is a valid column index, and $k_0 + u + (n - u) = t^*$, whence $(w_u)_{n-u} = f(t^*) - \sum_{s=0}^{d-1} c_s f(t^* - d + s) \neq 0$.

Thus $w_0, w_1, \dots, w_{L-1} \in \mathrm{rowspace}_{\mathbb{Q}}(H)$ have strictly decreasing leftmost-nonzero column indices $n, n-1, \dots, n - L + 1$, so they are linearly independent. Therefore $L \le \dim \mathrm{rowspace}_{\mathbb{Q}}(H) = r$. $\square$

---

#### Lemma 2.2 (Hadamard-Product Closure)
*Let $\tilde{f} : \mathbb{N} \to \mathbb{Q}$ satisfy a linear recurrence of order $d \ge 0$ over $\mathbb{Q}$, and suppose $\tilde{f}(t) \in \{0, 1\}$ for all $t \in \{0, 1, \dots, N\}$ where $N + 1 \ge \frac{d(d+3)}{2}$. Then $\tilde{f}(t) \in \{0, 1\}$ for **all** $t \ge 0$.*

**Proof.** If $d = 0$, then $\tilde{f} \equiv 0$ and the claim is trivial. Suppose $d \ge 1$ and $\tilde{f}(t) = \sum_{s=0}^{d-1} c_s \tilde{f}(t - d + s)$ for all $t \ge d$. Set $v(t) := (\tilde{f}(t), \tilde{f}(t+1), \dots, \tilde{f}(t+d-1))^T \in \mathbb{Q}^d$, so $v(t+1) = C v(t)$ for all $t \ge 0$, where $C \in \mathbb{Q}^{d \times d}$ is the companion matrix with superdiagonal $1$s and last row $(c_0, \dots, c_{d-1})$.

Let $u(t) \in \mathbb{Q}^{\binom{d+1}{2}}$ be the vector with coordinates $\tilde{f}(t+a)\tilde{f}(t+b)$ indexed by pairs $0 \le a \le b \le d-1$. Because each coordinate of $v(t+1)$ is a fixed $\mathbb{Q}$-linear combination of the coordinates of $v(t)$, each product $\tilde{f}(t+1+a)\tilde{f}(t+1+b)$ is a fixed $\mathbb{Q}$-linear combination of $\{\tilde{f}(t+a')\tilde{f}(t+b') : 0 \le a' \le b' \le d-1\}$; hence there is a fixed matrix $B \in \mathbb{Q}^{\binom{d+1}{2} \times \binom{d+1}{2}}$ (the symmetric square $\mathrm{Sym}^2(C)$) with $u(t+1) = B u(t)$ for all $t \ge 0$.

Set $D_E := \binom{d+1}{2} + d = \frac{d(d+3)}{2}$, and define $w(t) := (u(t), v(t))^T \in \mathbb{Q}^{D_E}$ and $A := \mathrm{diag}(B, C) \in \mathbb{Q}^{D_E \times D_E}$, so $w(t+1) = A w(t)$ for all $t \ge 0$. By the Cayley–Hamilton theorem, the monic characteristic polynomial $\chi_A(X) = X^{D_E} - \sum_{j=0}^{D_E - 1} a_j X^j \in \mathbb{Q}[X]$ satisfies $A^{D_E} = \sum_{j=0}^{D_E - 1} a_j A^j$. Multiplying on the right by $w(t) = A^t w(0)$ gives
$$w(t + D_E) = \sum_{j=0}^{D_E - 1} a_j w(t + j) \qquad \forall t \ge 0.$$
Applying the linear functional $\ell(u, v) := u_{(0,0)} - v_0$ yields, for $E(t) := \ell(w(t)) = \tilde{f}(t)^2 - \tilde{f}(t)$,
$$E(t + D_E) = \sum_{j=0}^{D_E - 1} a_j E(t + j) \qquad \forall t \ge 0.$$
Since $N + 1 \ge D_E$ and $\tilde{f}(t) \in \{0,1\}$ for $0 \le t \le N$, we have $E(0) = E(1) = \dots = E(D_E - 1) = 0$. By induction on $t \ge D_E$, $E(t) = 0$ for all $t \ge 0$; hence $\tilde{f}(t) \in \{0,1\}$ for all $t \ge 0$. $\square$

In our setting ($n \ge m \ge \frac{r^2 + 5r}{4}$ and $d, L \le r$), $N = m + n - L$ satisfies
$$N + 1 \ge 2m - r + 1 \ge \frac{r^2 + 5r}{2} - r + 1 = \frac{r(r+3)}{2} + 1 > \frac{d(d+3)}{2},$$
so Lemma 2.2 yields $\tilde{f}(t) \in \{0, 1\}$ for **all** $t \ge 0$.

---

#### Lemma 2.3 (Pigeonhole Cyclotomic Structure)
*Let $\tilde{f} : \mathbb{N} \to \{0, 1\}$ satisfy a linear recurrence of order $d \le r$ over $\mathbb{Q}$. Then there exist a finite set $S \subseteq \mathbb{Z}_{>0}$ with $\sum_{k \in S} \varphi(k) \le d \le r$ and a purely periodic Boolean function $g : \mathbb{Z}_T \to \{0, 1\}$ of period $T := \mathrm{lcm}(S)$ (with $T := 1$ if $S = \emptyset$) such that:*
1. *$\tilde{f}(t) = g(t \bmod T)$ for all $t \ge d$;*
2. *the discrete Fourier coefficients $\hat{g}(b) := \frac{1}{T} \sum_{t=0}^{T-1} g(t) \zeta_T^{-bt}$ ($\zeta_T = e^{2\pi i/T}$) satisfy $\hat{g}(b) \neq 0 \iff \mathrm{ord}(\zeta_T^b) \in S$.*

**Proof.** If $d = 0$, then $\tilde{f} \equiv 0$, so $S = \emptyset$, $T = 1$, $g \equiv 0$ works. Assume $d \ge 1$. Each state vector $v(t) = (\tilde{f}(t), \dots, \tilde{f}(t+d-1))$ lies in the finite set $\{0,1\}^d$ of size $2^d$. By the Pigeonhole Principle, there exist $0 \le t_1 < t_2 \le 2^d$ with $v(t_1) = v(t_2)$. Since $v(t+1) = C v(t)$ is deterministic, $v(t_1 + k) = v(t_2 + k)$ for all $k \ge 0$, so $\tilde{f}$ is eventually periodic: there exist minimal $T_0 \ge 1$ and $t_0 \ge 0$ such that $\tilde{f}(t + T_0) = \tilde{f}(t)$ for all $t \ge t_0$.

Define $g : \mathbb{Z}_{T_0} \to \{0, 1\}$ by $g(t \bmod T_0) := \tilde{f}(t)$ for all $t \ge t_0$, and let $h(t) := \tilde{f}(t) - g(t \bmod T_0)$, which vanishes for all $t \ge t_0$. Consider the formal power series $F(z) = \sum_{t=0}^\infty \tilde{f}(t) z^t \in \mathbb{Q}[[z]]$:
- On the one hand, putting $Q_0(z) := 1 - \sum_{j=1}^d c_{d-j} z^j \in \mathbb{Q}[z]$ ($\deg Q_0 \le d$), the coefficient of $z^t$ in $Q_0(z) F(z)$ vanishes for all $t \ge d$, so $P_0(z) := Q_0(z) F(z) \in \mathbb{Q}[z]$ has $\deg(P_0) \le d - 1$.
- On the other hand, writing $H(z) := \sum_{t=0}^{t_0 - 1} h(t) z^t \in \mathbb{Z}[z]$ and $G(z) := \sum_{t=0}^{T_0 - 1} g(t) z^t \in \mathbb{Z}[z]$ ($\deg G < T_0$), we have
  $$F(z) = H(z) + \frac{G(z)}{1 - z^{T_0}}.$$
  Cancel $\gcd(G(z), 1 - z^{T_0})$ in $\mathbb{Q}[z]$ to obtain $\frac{G(z)}{1 - z^{T_0}} = \frac{B(z)}{R(z)}$ with $B, R \in \mathbb{Q}[z]$, $\gcd(B, R) = 1$, $R$ monic, $R(z) \mid (z^{T_0} - 1)$, and $\deg(B) < \deg(R)$.

Because $z^{T_0} - 1 = \prod_{k \mid T_0} \Phi_k(z)$ is the factorization into distinct monic irreducible cyclotomic polynomials over $\mathbb{Q}$, there is a unique set $S$ of divisors of $T_0$ such that $R(z) = \prod_{k \in S} \Phi_k(z)$, whence $\deg(R) = \sum_{k \in S} \varphi(k)$. Now
$$\frac{P_0(z)}{Q_0(z)} = F(z) = \frac{H(z) R(z) + B(z)}{R(z)}.$$
Since $\gcd(H R + B,\, R) = \gcd(B, R) = 1$, the denominator $R(z)$ divides $Q_0(z)$ in $\mathbb{Q}[z]$; write $Q_0(z) = U(z) R(z)$ with $U \in \mathbb{Q}[z] \setminus \{0\}$. Then:
- $\sum_{k \in S} \varphi(k) = \deg(R) \le \deg(Q_0) \le d \le r$.
- $P_0(z) = U(z)(H(z) R(z) + B(z))$. If $H \not\equiv 0$, then since $\deg(B) < \deg(R) \le \deg(H R)$, we have $\deg(H) + \deg(R) = \deg(H R + B) \le \deg(P_0) \le d - 1$, so $\deg(H) \le d - 1$. Hence $h(t) = 0$ for all $t \ge d$, proving (1).

For (2), note first that with $T := \mathrm{lcm}(S) \mid T_0$, we have $R(z) \mid (z^T - 1)$, so $B(z)/R(z) = G_1(z)/(1 - z^T)$ with $\deg(G_1) < T$, meaning $g$ is $T$-periodic (so $T = T_0$ by minimality of $T_0$). Expanding $g(t) = \sum_{b=0}^{T-1} \hat{g}(b) \zeta_T^{bt}$ gives
$$\frac{G(z)}{1 - z^T} = \sum_{t=0}^\infty g(t) z^t = \sum_{b=0}^{T-1} \frac{\hat{g}(b)}{1 - \zeta_T^b z} \implies G(z) = \sum_{b=0}^{T-1} \hat{g}(b)\,\frac{1 - z^T}{1 - \zeta_T^b z}.$$
Evaluating at $z = \zeta_T^{-a}$ (using $\lim_{z \to \zeta_T^{-a}} \frac{1 - z^T}{1 - \zeta_T^a z} = T$ and $0$ for $b \neq a$) gives $G(\zeta_T^{-a}) = T\,\hat{g}(a)$. Since $1 - z^T$ has simple roots $\{\zeta_T^{-a} : a \in \mathbb{Z}_T\}$ and $\frac{G(z)}{1 - z^T} = \frac{B(z)}{R(z)}$ in lowest terms,
$$\hat{g}(a) \neq 0 \iff G(\zeta_T^{-a}) \neq 0 \iff R(\zeta_T^{-a}) = 0 \iff \mathrm{ord}(\zeta_T^{-a}) \in S \iff \mathrm{ord}(\zeta_T^a) \in S. \qquad \square$$

---

#### Lemma 2.4 (CRT Prime-Power Alphabets and Efron–Stein Degree Bound)
*Suppose $T = \mathrm{lcm}(S) \ge 2$ in Lemma 2.3, and factor $T = \prod_{i=1}^s q_i$ into pairwise coprime prime powers $q_i = p_i^{e_i}$ ($e_i \ge 1$). Under the Chinese Remainder Theorem isomorphism $\phi : \mathbb{Z}_T \xrightarrow{\sim} \Sigma := \prod_{i=1}^s \mathbb{Z}_{q_i}$ given by $\phi(z) = (z \bmod q_1, \dots, z \bmod q_s)$, define $\bar{g} := g \circ \phi^{-1} : \Sigma \to \{0, 1\}$. Then:*
1. *Every alphabet size satisfies $q_i \le 2r$.*
2. *The Efron–Stein degree satisfies $\Delta := \deg_{\mathrm{ES}}(\bar{g}) \le \max_{k \in S} \omega(k)$, where $\omega(k)$ is the number of distinct prime divisors of $k$.*
3. *$\Delta! \le r$; moreover, $\Delta \le 2$ for $r \in \{2,3\}$, and for every $r \ge 4$,*
   $$\Delta \le \frac{4 \log_2 r}{\log_2 \log_2 r}.$$

**Proof.**
1. Since $T = \mathrm{lcm}(S)$ and $q_i = p_i^{e_i} \parallel T$, there exists $k \in S$ with $q_i \mid k$. By multiplicativity of $\varphi$, $\varphi(q_i) \mid \varphi(k) \le r$. Because $\varphi(p^e) = p^{e-1}(p-1) \ge \frac{1}{2} p^e$ for every prime power $p^e \ge 2$, we get $q_i \le 2 \varphi(q_i) \le 2r$.
2. Every additive character $\chi_b(z) = \zeta_T^{bz}$ of $\mathbb{Z}_T$ factors under CRT as $\chi_b(\phi^{-1}(z_1,\dots,z_s)) = \prod_{i=1}^s \chi_{b,i}(z_i)$, where $\chi_{b,i}$ is a character of $\mathbb{Z}_{q_i}$ that is nontrivial if and only if $p_i \mid \mathrm{ord}(\chi_b)$. Put $\mathrm{supp}(b) := \{i \in \{1,\dots,s\} : p_i \mid \mathrm{ord}(\chi_b)\}$, so $|\mathrm{supp}(b)| = \omega(\mathrm{ord}(\chi_b))$. For each $A \subseteq \{1,\dots,s\}$, define
   $$h_A(z_A) := \sum_{\substack{b \in \mathbb{Z}_T \\ \mathrm{supp}(b) = A}} \hat{g}(b) \prod_{i \in A} \chi_{b,i}(z_i).$$
   Since $g$ is real-valued, $\hat{g}(-b) = \overline{\hat{g}(b)}$ and $\mathrm{supp}(-b) = \mathrm{supp}(b)$, so $h_A$ is real-valued; clearly $h_A$ depends only on $z_A$, and for each $i \in A$ every term has nontrivial $\chi_{b,i}$, so $\mathbb{E}_{z_i}[h_A(z_A)] = 0$. Thus $h_A \in V_A$ and $\bar{g} = \sum_A h_A$ is the unique Efron–Stein decomposition of $\bar{g}$. By Lemma 2.3(2), $\hat{g}(b) \neq 0 \implies \mathrm{ord}(\chi_b) \in S$, so $h_A \equiv 0$ whenever $|A| > \max_{k \in S} \omega(k)$. Hence $\Delta \le \max_{k \in S} \omega(k)$.
3. Let $p_1' = 2 < p_2' = 3 < p_3' = 5 < \dots$ be the sequence of all primes. Pick $k \in S$ with $\omega(k) \ge \Delta$. Then
   $$r \ge \varphi(k) \ge \prod_{j=1}^{\Delta} (p_j' - 1).$$
   We claim $\prod_{j=1}^t (p_j' - 1) \ge t!$ for all $t \ge 1$. Indeed, for $t = 1, 2, 3, 4$, the left-hand side is $1, 2, 8, 48$ versus $t! = 1, 2, 6, 24$; and for every $j \ge 5$, we have $p_j' \ge 2j + 1$ (base $p_5' = 11 = 2(5) + 1$, and consecutive primes beyond $2$ differ by at least $2$), so $p_j' - 1 \ge 2j > j$. By induction, $\prod_{j=1}^t (p_j' - 1) \ge t!$ for all $t \ge 1$, giving $\Delta! \le r$.

   If $r \in \{2, 3\}$, then $\prod_{j=1}^3 (p_j' - 1) = 8 > r$, so $\Delta \le 2$. Now suppose $r \ge 4$:
   - If $\Delta \le 2$: the function $u(x) := x / \log_2 x$ on $[2, \infty)$ attains its minimum at $x = e$, where $u(e) = e \ln 2 > 1.88$, so $4 \log_2 r / \log_2 \log_2 r > 7.5 > 2 \ge \Delta$.
   - If $\Delta \in \{3, 4, 5, 6, 7, 8\}$: we have $r \ge \prod_{j=1}^\Delta (p_j' - 1) \ge 8$, so $\log_2 r \ge 3 > e$. Since $u(x)$ is strictly increasing on $[e, \infty)$, direct evaluation at $r_{\min}(\Delta) = \prod_{j=1}^\Delta (p_j' - 1)$ (verified in exact integer arithmetic in `verify.py`: $\Delta = 3, r_{\min} = 8$; $\Delta = 4, r_{\min} = 48$; $\dots$; $\Delta = 8, r_{\min} = 1658880$) gives $\Delta \le 1.78\,\frac{\log_2 r_{\min}}{\log_2 \log_2 r_{\min}} < \frac{4 \log_2 r}{\log_2 \log_2 r}$.
   - If $\Delta \ge 9$: from $e^\Delta = \sum_{n=0}^\infty \Delta^n / n! \ge \Delta^\Delta / \Delta!$ and $e < 3$, we have $r \ge \Delta! \ge (\Delta/3)^\Delta$. For $\Delta \ge 9$, $\Delta/3 \ge \sqrt{\Delta}$, hence $\log_2 r \ge \Delta \log_2(\Delta/3) \ge \frac{1}{2} \Delta \log_2 \Delta > 14 > e$. By monotonicity of $u$ on $[e, \infty)$ and $\frac{1}{2} \Delta \log_2 \Delta < \Delta^2$ (as $\log_2 \Delta < 2\Delta$),
     $$\frac{\log_2 r}{\log_2 \log_2 r} \ge \frac{\frac{1}{2} \Delta \log_2 \Delta}{\log_2(\frac{1}{2} \Delta \log_2 \Delta)} > \frac{\frac{1}{2} \Delta \log_2 \Delta}{2 \log_2 \Delta} = \frac{\Delta}{4},$$
     so $\Delta < \frac{4 \log_2 r}{\log_2 \log_2 r}$. $\square$

---

#### Lemma 2.5 (Non-Binary Block Sensitivity vs. Efron–Stein Degree)
*Let $\Sigma = \prod_{i=1}^s \Sigma_i$ be any finite product alphabet and $g : \Sigma \to \{0,1\}$ be a Boolean function with Efron–Stein degree $d := \deg_{\mathrm{ES}}(g) \ge 1$. For $a \in \Sigma$, a subset $B \subseteq \{1,\dots,s\}$ is a **sensitive block** of $g$ at $a$ if there exists $b \in \Sigma$ differing from $a$ only on $B$ such that $g(b) \neq g(a)$. Let $\mathrm{bs}(g, a)$ be the maximum number of pairwise disjoint sensitive blocks at $a$, and $\mathrm{bs}(g) := \max_{a \in \Sigma} \mathrm{bs}(g, a)$. Then*
$$\mathrm{bs}(g) \le 2 d^2.$$

**Proof.** Fix $a \in \Sigma$ and $k = \mathrm{bs}(g, a)$ pairwise disjoint sensitive blocks $B_1, \dots, B_k$ with witnesses $b^{(1)}, \dots, b^{(k)}$. Define the map $\psi : \{0,1\}^k \to \Sigma$ by setting $\psi(x)_i := b^{(j)}_i$ if $i \in B_j$ and $x_j = 1$, and $\psi(x)_i := a_i$ otherwise. Consider the binary Boolean function $h(x) := g(\psi(x))$ (replacing $h$ by $1 - h$ if $g(a) = 1$, so $h(0^k) = 0$ and $h(e_j) = 1$ for all $j \in \{1,\dots,k\}$).

For any Efron–Stein component $g_A(z_A)$ with $|A| \le d$, the composition $g_A(\psi(x))$ depends only on the blocks $\{j \in \{1,\dots,k\} : B_j \cap A \neq \emptyset\}$. Because $B_1, \dots, B_k$ are pairwise disjoint, at most $|A| \le d$ blocks intersect $A$; any real function of $\le d$ Boolean variables is a multilinear polynomial of degree $\le d$. Summing over $|A| \le d$, $h(x) = \sum_{|S| \le d} c_S \prod_{j \in S} x_j$ has real multilinear degree $\le d$.

If $k \le d$, then $k \le d \le 2 d^2$ holds trivially; assume therefore that $k \ge d$. Symmetrize $h$ via $p(t) := \sum_{j=0}^d \alpha_j \binom{t}{j}$, where $\alpha_j := \binom{k}{j}^{-1} \sum_{|S|=j} c_S$ (well-defined since $k \ge d$). Then $p \in \mathbb{R}[t]$ has degree $\le d$, satisfies $p(i) = \mathbb{E}_{|x|=i}[h(x)] \in [0, 1]$ for every integer $i \in \{0, 1, \dots, k\}$, and $p(0) = 0$, $p(1) = 1$.

Set $q(t) := 2 p(t) - 1$, so $\deg(q) \le d$, $|q(i)| \le 1$ for $i = 0, \dots, k$, and $q(1) - q(0) = 2$. Let $M := \max_{t \in [0, k]} |q(t)| \ge 1$, attained at $t^* \in [0, k]$, and let $i^* \in \{0, \dots, k\}$ be a nearest integer to $t^*$, so $|t^* - i^*| \le \frac{1}{2}$. By the Mean Value Theorem on $[0, 1]$ and on $[t^*, i^*]$ (or $[i^*, t^*]$),
$$\max_{t \in [0, k]} |q'(t)| \ge \max\big\{2,\; 2(M - 1)\big\}.$$
On the other hand, by Markov's inequality (A. A. Markov, 1889) rescaled from $[-1, 1]$ to $[0, k]$,
$$\max_{t \in [0, k]} |q'(t)| \le \frac{2 d^2}{k} M.$$
If $M \le 2$, then $2 \le \frac{2d^2}{k} M \le \frac{4d^2}{k}$, so $k \le 2 d^2$. If $M > 2$, then $M < 2(M - 1) \le \frac{2d^2}{k} M$, so $k < 2 d^2$. In both cases $k \le 2 d^2$. $\square$

---

#### Lemma 2.6 (Non-Binary Nisan–Smolensky Hitting-Set Lemma)
*Let $g : \Sigma = \prod_{i=1}^s \Sigma_i \to \{0,1\}$ have Efron–Stein degree $d := \deg_{\mathrm{ES}}(g) \ge 1$, and let $A \subseteq \{1,\dots,s\}$ be any max-degree set with $|A| = d$ and $g_A \not\equiv 0$. Suppose $(C, \alpha)$ is a **certificate** of $g$, i.e., $C \subseteq \{1,\dots,s\}$ and $\alpha \in \prod_{i \in C} \Sigma_i$ such that the restricted function $g_\alpha : \prod_{i \notin C} \Sigma_i \to \{0,1\}$ defined by $g_\alpha(z_{\bar{C}}) := g(\alpha, z_{\bar{C}})$ is constant. Then $A \cap C \neq \emptyset$. Moreover, for any restriction $\rho = (C, \alpha)$, $\deg_{\mathrm{ES}}(g_\alpha) \le \deg_{\mathrm{ES}}(g)$.*

**Proof.** Write $g = \sum_{|B| \le d} g_B$ with $g_B \in V_B$, and let $\{V'_D\}_{D \subseteq \bar{C}}$ be the orthogonal Efron–Stein subspaces of $\prod_{i \notin C} \Sigma_i$. For each $B \subseteq \{1,\dots,s\}$ with $|B| \le d$:
- If $B \cap C \neq \emptyset$, then $z_{\bar{C}} \mapsto g_B(\alpha|_{B \cap C}, z_{B \setminus C})$ depends only on the coordinates $B \setminus C$, so it lies in $\bigoplus_{D \subseteq B \setminus C} V'_D$, which contains only components of size $|D| \le |B \setminus C| \le d - 1$.
- If $B \cap C = \emptyset$, then $z_{\bar{C}} \mapsto g_B(z_B)$ still depends only on $B \subseteq \bar{C}$ and satisfies $\mathbb{E}_{z_i}[g_B(z_B)] = 0$ for all $i \in B$, so it lies in $V'_B$.

Hence every component of $g_\alpha$ has size $\le d$, proving $\deg_{\mathrm{ES}}(g_\alpha) \le d$. Moreover, if $A \cap C = \emptyset$ and $|A| = d$, no other term $g_B$ ($B \neq A$, $|B| \le d$) can have $A \subseteq B \setminus C$, so the unique $V'_A$-component of $g_\alpha$ equals $g_A \not\equiv 0$. This contradicts $g_\alpha$ being constant (all non-empty components of a constant function vanish). Therefore $A \cap C \neq \emptyset$. $\square$

---

#### Lemma 2.7 (Non-Binary Midrijānis Decision Tree Bound)
*Let $g : \Sigma = \prod_{i=1}^s \Sigma_i \to \{0,1\}$ have Efron–Stein degree $d := \deg_{\mathrm{ES}}(g) \ge 0$. Then there exists a deterministic coordinate-query decision tree computing $g$ (where each query reads one coordinate $z_i \in \Sigma_i$) of depth $\mathrm{DT}(g) \le d \cdot \mathrm{bs}(g) \le 2 d^3$. Moreover, the queries are grouped into at most $\mathrm{bs}(g) \le 2 d^2$ adaptive batches of size at most $d$ each.*

**Proof.** We induct on $\mathrm{bs}(g)$. If $\mathrm{bs}(g) = 0$, then $g$ is constant and $\mathrm{DT}(g) = 0$. Suppose $\mathrm{bs}(g) \ge 1$, so $d' := \deg_{\mathrm{ES}}(g) \ge 1$ (and $d' \le d$). Choose any subset $A \subseteq \{1,\dots,s\}$ with $|A| = d'$ and $g_A \not\equiv 0$, and query all $|A| = d'$ coordinates in $A$ as a single batch.

Fix any outcome $\alpha \in \prod_{i \in A} \Sigma_i$. We claim $\mathrm{bs}(g_\alpha) \le \mathrm{bs}(g) - 1$. Let $x \in \prod_{i \notin A} \Sigma_i$ be arbitrary, set $\tilde{x} := (\alpha, x) \in \Sigma$, and let $B_1, \dots, B_k \subseteq \bar{A}$ be $k = \mathrm{bs}(g_\alpha, x)$ pairwise disjoint sensitive blocks of $g_\alpha$ at $x$. Each $B_j$ is also a sensitive block of $g$ at $\tilde{x}$ disjoint from $A$. Set $U := B_1 \cup \dots \cup B_k$. Because $U \cap A = \emptyset$, Lemma 2.6 implies that $(U, \tilde{x}|_U)$ is **not** a certificate of $g$; hence there exists $y \in \Sigma$ agreeing with $\tilde{x}$ on $U$ with $g(y) \neq g(\tilde{x})$. Then $B_{k+1} := \{i : y_i \neq \tilde{x}_i\}$ is a sensitive block of $g$ at $\tilde{x}$ disjoint from $U$. Thus $\mathrm{bs}(g) \ge \mathrm{bs}(g, \tilde{x}) \ge k + 1 = \mathrm{bs}(g_\alpha, x) + 1$. Taking the maximum over $x$ yields $\mathrm{bs}(g_\alpha) \le \mathrm{bs}(g) - 1$.

By Lemma 2.6, $\deg_{\mathrm{ES}}(g_\alpha) \le d' \le d$. By induction, $g_\alpha$ is computed in at most $\mathrm{bs}(g_\alpha) \le \mathrm{bs}(g) - 1$ batches of size $\le d$, giving total depth $\le d' + d \cdot (\mathrm{bs}(g) - 1) \le d \cdot \mathrm{bs}(g) \le 2 d^3$ (using Lemma 2.5) and at most $\mathrm{bs}(g) \le 2 d^2$ batches. $\square$

---

#### Completing the Proof of Theorem 1(a) (Protocol Synthesis)
Recall $r \ge 2$ and $m \ge \lceil (r^2 + 5r)/4 \rceil \ge 2r$. By Lemmas 2.1–2.3, there exist $d, L \in [r]$ and a purely $T$-periodic Boolean function $g : \mathbb{Z}_T \to \{0,1\}$ such that $f(t) = g(t \bmod T)$ for all $t \in [d, m + n - L]$. Because $d \le r$, $L \le r$, and $m \ge 2r$, the intervals $[0, d-1]$ and $[m - L + 1, m]$ are disjoint subsets of $[m]$ (and $[0, d-1]$ and $[n - L + 1, n]$ are disjoint subsets of $[n]$).

**Deterministic Protocol for $H$:**
1. **Corner check ($4$ bits, $2$ rounds):** Alice sends $2$ bits specifying whether $x < d$, $x > m - L$, or $d \le x \le m - L$. Bob sends $2$ bits specifying whether $y < d$, $y > n - L$, or $d \le y \le n - L$.
   - If $x < d$ and $y < d$: Alice sends $x \in [d-1]$ ($\lceil \log_2 r \rceil$ bits) and Bob replies $f(x+y)$ ($1$ bit). Total: $5 + \lceil \log_2 r \rceil$ bits.
   - If $x > m - L$ and $y > n - L$: Alice sends $x - (m - L + 1) \in [L-1]$ ($\lceil \log_2 r \rceil$ bits) and Bob replies $f(x+y)$ ($1$ bit). Total: $5 + \lceil \log_2 r \rceil$ bits.
2. **Periodic core:** In every remaining case, NOT ($x < d \land y < d$) implies $x + y \ge d$, and NOT ($x > m - L \land y > n - L$) implies either $x \le m - L$ (so $x + y \le m + n - L$) or $y \le n - L$ (so $x + y \le m + n - L$). Hence $d \le x + y \le m + n - L$ and $f(x + y) = g((x + y) \bmod T)$.
   - If $T = 1$, $g$ is constant and both output $g(0)$ with $0$ extra bits ($4$ bits total).
   - If $T \ge 2$, let $T = \prod_{i=1}^s q_i$ be the prime-power factorization of Lemma 2.4. Under CRT, $z_i := (x + y) \bmod q_i = ((x \bmod q_i) + (y \bmod q_i)) \bmod q_i$. Alice and Bob simulate the batched decision tree of Lemma 2.7 for $\bar{g} : \prod_{i=1}^s \mathbb{Z}_{q_i} \to \{0,1\}$: for each batch $A$ ($|A| \le \Delta$), Alice sends $(x \bmod q_i)_{i \in A}$ in one message ($\sum_{i \in A} \lceil \log_2 q_i \rceil$ bits), and Bob computes $(z_i)_{i \in A}$ and sends it back in one message ($\sum_{i \in A} \lceil \log_2 q_i \rceil$ bits), keeping both players synchronized at the same tree node. By Lemma 2.4(1), $q_i \le 2r$, so $\lceil \log_2 q_i \rceil \le \lceil \log_2 r \rceil + 1$. Since total queries $\le 2\Delta^3$ and total batches $\le 2\Delta^2$, the worst-case cost is at most
     $$D(H) \le 4 + 4 \Delta^3 (\lceil \log_2 r \rceil + 1)$$
     in at most $2 + 4\Delta^2$ rounds (which also exceeds $5 + \lceil \log_2 r \rceil$ and $2\lceil \log_2 r \rceil + 3$ whenever $\Delta \ge 1$). Substituting Lemma 2.4(3)—$\Delta \le 2$ for $r \in \{2,3\}$ (giving $D(H) \le 4 + 32 \cdot 3 = 100$) and $\Delta \le \frac{4\log_2 r}{\log_2\log_2 r}$ for $r \ge 4$ (giving $4\Delta^3 \le 256 (\log_2 r / \log_2\log_2 r)^3$)—completes the proof of Theorem 1(a). $\square$

---

### 2.2 Proof of Theorem 1(b) (Superlinear Lower Bound)

Let $E_0 : \{0,1\}^6 \to \{0,1\}$ be Kushilevitz's $6$-variable Boolean function [NW95], defined by the degree-$3$ multilinear polynomial
$$E_0(u_1, \dots, u_6) := \sum_{i=1}^6 u_i - \sum_{1 \le i < j \le 6} u_i u_j + \sum_{\{a,b,c\} \in \mathcal{T}} u_a u_b u_c,$$
where $\mathcal{T}$ consists of the $10$ triples (indexing from $1$ to $6$)
$$\{1,2,3\},\; \{1,2,4\},\; \{1,3,5\},\; \{1,4,6\},\; \{1,5,6\},\; \{2,3,6\},\; \{2,4,5\},\; \{2,5,6\},\; \{3,4,5\},\; \{3,4,6\}.$$
Direct evaluation over all $64$ inputs (verified in `verify.py`) confirms:
- $E_0(u) \in \{0, 1\}$ for all $u \in \{0,1\}^6$;
- $E_0(0^6) = 0$ and $E_0(e_i) = 1$ for all $i \in \{1,\dots,6\}$;
- $E_0$ has real degree $3$, zero constant term, and exactly $s_1 = 6 + 15 + 10 = 31$ nonzero monomials.

For each $t \ge 1$, let $k := 6^t$ and define the $t$-fold iterated composition $E_0^{\circ t} : \{0,1\}^k \to \{0,1\}$ recursively by $E_0^{\circ 1} := E_0$ and $E_0^{\circ t}(u^{(1)}, \dots, u^{(6)}) := E_0\big(E_0^{\circ (t-1)}(u^{(1)}), \dots, E_0^{\circ (t-1)}(u^{(6)})\big)$ on $6$ disjoint blocks of $6^{t-1}$ variables. By induction on $t$:
1. $E_0^{\circ t}(0^k) = 0$ and $E_0^{\circ t}(e_i) = 1$ for all $i \in \{1, \dots, k\}$.
2. Because the $6$ inner polynomials are on disjoint variable sets and have zero constant term, no monomial cancellation occurs upon expansion: $E_0^{\circ t}$ has real multilinear degree $d_t = 3^t$ and exact monomial sparsity $s_t$ satisfying $s_t = 6 s_{t-1} + 15 s_{t-1}^2 + 10 s_{t-1}^3$. Hence $10 s_{t-1}^3 < s_t < 31 s_{t-1}^3$, which by induction gives $10^{(3^t - 1)/2} < s_t \le 31^{(3^t - 1)/2} < 6^{3^t}$ for all $t \ge 1$, and directly $3^{3^t} < s_t$ for all $t \ge 1$ (base $s_1 = 31 > 27 = 3^3$, step $s_t > 10 s_{t-1}^3 > (3^{3^{t-1}})^3 = 3^{3^t}$).

Now let $p_1 < p_2 < \dots < p_k$ be the first $k = 6^t$ **odd** primes ($p_1 = 3, p_2 = 5, \dots$), let $T_t := \prod_{i=1}^k p_i$, and set $m_t = n_t := T_t - 1$. Define $f_t : [2 T_t - 2] \to \{0, 1\}$ by
$$f_t(z) := E_0^{\circ t}\big(\mathbf{1}_{z \equiv 2 \pmod{p_1}},\, \dots,\, \mathbf{1}_{z \equiv 2 \pmod{p_k}}\big),$$
and let $F_t : \{0,1\}^{m_t} \times \{0,1\}^{m_t} \to \{0,1\}$ be $F_t(X,Y) = f_t(|X|+|Y|)$, with $T_t \times T_t$ Hankel matrix $H_t$.

**Communication Lower Bound:** For each $a \in \{0,1\}^k$, let $x(a) \in \{0, 1, \dots, T_t - 1\}$ be the unique CRT solution to $x(a) \equiv a_i \pmod{p_i}$ ($1 \le i \le k$). Since every $p_i \ge 3$ and $a_i, b_i \in \{0,1\}$, we have
$$x(a) + x(b) \equiv 2 \pmod{p_i} \iff a_i + b_i = 2 \iff a_i \wedge b_i = 1.$$
Therefore $(H_t)_{x(a), x(b)} = f_t(x(a) + x(b)) = E_0^{\circ t}(a_1 \wedge b_1, \dots, a_k \wedge b_k)$. Thus $H_t$ contains the communication matrix $M_{E_0^{\circ t} \circ \mathrm{AND}^k}$ as a submatrix. Because $E_0^{\circ t}(0^k) = 0$ and $E_0^{\circ t}(e_i) = 1$ for all $i \in \{1,\dots,k\}$, restricting to pairs $(a, b)$ with $|a \wedge b| \in \{0, 1\}$ computes the Unique Disjointness promise problem $\mathrm{UDISJ}_k$. By Kalyanasundaram–Schnitger (1992) and Razborov (1992) (see [KN97, Theorem 4.11]),
$$D(F_t) \ge R_{1/3}(F_t) \ge R_{1/3}(\mathrm{UDISJ}_{6^t}) = \Omega(6^t).$$

**Rank Bounds:**
- *Lower bound on $r_t$:* For any Boolean function $h : \{0,1\}^k \to \{0,1\}$ with multilinear expansion $h(u) = \sum_A c_A \prod_{i \in A} u_i$, the matrix $M_{h \circ \mathrm{AND}^k}(a, b) = \sum_A c_A (\prod_{i \in A} a_i)(\prod_{i \in A} b_i) = (U D U^T)_{a, b}$, where $U_{a, A} := \prod_{i \in A} a_i$ is lower-triangular (under any size-nondecreasing order on subsets) with $1$s on the diagonal and $D = \mathrm{diag}(c_A)$. Thus $\mathrm{rank}_{\mathbb{R}}(M_{h \circ \mathrm{AND}^k}) = |\{A : c_A \neq 0\}|$. Since $M_{E_0^{\circ t} \circ \mathrm{AND}^k}$ is a submatrix of $H_t$,
  $$r_t = \mathrm{rank}_{\mathbb{R}}(H_t) \ge s_t > 3^{3^t}.$$
- *Upper bound on $r_t$:* Expanding $E_0^{\circ t}$ as $\sum_{|A| \le 3^t} c_A \prod_{i \in A} u_i$ expresses $f_t(z)$ as a linear combination of $s_t$ indicator functions $z \mapsto \mathbf{1}_{z \equiv 2 \pmod{P_A}}$, where $P_A := \prod_{i \in A} p_i \le p_k^{3^t}$. A $P_A$-periodic Hankel matrix has at most $P_A$ distinct rows, hence rank at most $P_A$. By subadditivity of matrix rank,
  $$r_t \le \sum_{A : c_A \neq 0} P_A \le s_t \cdot p_k^{3^t} < (6 p_k)^{3^t}.$$
  Since $p_k$ is the $(k+1)$-th prime (as $p_1 = 3$ skips $2$) and $k + 1 = 6^t + 1 \ge 7$, Rosser–Schoenfeld's bound $p_n < n(\ln n + \ln\ln n)$ ($n \ge 6$) [RS62, Theorem 3] gives $p_k \le 3 t \cdot 6^t$ for all $t \ge 1$: for $t = 1$, $p_7 = 17 \le 18$; for $t \ge 2$, $\frac{6^t+1}{6^t} \le \frac{37}{36}$, $\ln(6^t+1) \le t\ln 6 + \frac{1}{36} < 1.82 t$, and using $\ln u < u/2$ for all $u > 0$ gives $\ln\ln(6^t+1) < 0.91 t$, so $(6^t+1)(\ln(6^t+1)+\ln\ln(6^t+1)) < \frac{37}{36}(2.73 t) 6^t < 3 t \cdot 6^t$. Therefore
  $$3^{3^t} < r_t < (18 t \cdot 6^t)^{3^t}.$$

Taking logarithms, $3^t \log_2 3 < \log_2 r_t = O(t \cdot 3^t)$ (so $\log_2 r_t \in [\Omega(3^t),\, O(t \cdot 3^t)]$) and $\log_2 \log_2 r_t = \Theta(t)$, whence $3^t = \Omega(\log_2 r_t / \log_2 \log_2 r_t)$ and
$$D(F_t) \ge R_{1/3}(F_t) = \Omega(6^t) = \Omega\!\left((3^t)^{\log_3 6}\right) = \Omega\!\left(\left(\frac{\log_2 r_t}{\log_2 \log_2 r_t}\right)^{\log_3 6}\right). \qquad \square$$

---

## 3. Theorem 2: Infinite Bounded-Round Deterministic Hierarchy for Balanced Symmetric Boolean Functions

> **Theorem 2 (Bounded-Round Hierarchy for Balanced Symmetric Boolean Functions).**
> For every integer $r \ge 1$ and every integer $K \ge 12$, there exists an explicit balanced symmetric Boolean function $F_{r,K} : \{0,1\}^m \times \{0,1\}^m \to \{0,1\}$ with $\log_2 m = \Theta(r K^r \log K)$ such that:
> 1. $D_{r+1}^{A\to B}(F_{r,K}) = D_{r+1}^{B\to A}(F_{r,K}) = O(r^2 \log K) = O(r \log\log m)$;
> 2. $D_r(F_{r,K}) = \min\big(D_r^{A\to B}(F_{r,K}),\, D_r^{B\to A}(F_{r,K})\big) > \frac{K}{4} - 2 = \Omega\!\left(\left(\frac{\log m}{r \log\log m}\right)^{1/r}\right)$.
>
> In particular, for every fixed constant $r \ge 1$, $D_{r+1}(F_{r,K}) = O(\log\log m)$ whereas $D_r(F_{r,K}) = \Omega\big((\log m / \log\log m)^{1/r}\big)$.

### 3.1 Explicit Construction of $F_{r,K}$

Fix $r \ge 1$ and $K \ge 12$. Consider the complete $K$-ary tree $\mathcal{T}$ of depth $r$ whose nodes at depth $j \in \{0, 1, \dots, r\}$ are indexed by tuples $v \in \mathbb{Z}_K^j$ (with root $\emptyset$ at depth $0$ and leaves $v \in \mathbb{Z}_K^r$ at depth $r$). The number of non-root nodes is $P := \sum_{j=1}^r K^j = K\frac{K^r - 1}{K - 1} \le 2 K^r$.

Choose $P$ pairwise distinct primes **strictly greater than $K$** (taking the first $P$ primes $> K$):
- a prime $p_v > K$ for each internal node $v \in \bigcup_{j=1}^{r-1} \mathbb{Z}_K^j$;
- a prime $q_v > K$ for each leaf $v \in \mathbb{Z}_K^r$.

Because every $p_v, q_v$ is a prime strictly greater than $K$, the $P + 1$ moduli $\{K\} \cup \{p_v\} \cup \{q_v\}$ are **pairwise coprime**. Set
$$T := K \cdot \prod_{j=1}^{r-1} \prod_{v \in \mathbb{Z}_K^j} p_v \cdot \prod_{v \in \mathbb{Z}_K^r} q_v, \qquad m := T - 1.$$
Let $P_{\max}$ be the largest prime used. Since at most $K$ primes are $\le K$, $P_{\max}$ is at most the $(K + 2K^r)$-th prime $\le p_{3 K^r} = O(r K^r \log K)$. Meanwhile, since the $K^r$ leaf primes $q_v$ are pairwise distinct, the largest $\lceil K^r / 2 \rceil$ of them each exceed $K^r / 2$, giving $\log_2 T \ge \frac{K^r}{2}\log_2(K^r / 2) = \Omega(r K^r \log K)$, while $\log_2 T \le (P+1)\log_2 P_{\max} = O(r K^r \log K)$, so $\log_2 m = \Theta(r K^r \log K)$ and $\log_2 \log_2 m = \Theta(r \log K)$.

Define $f_{r,K} : [2m] \to \{0, 1\}$ by walking down $\mathcal{T}$ from the root using modular residues of $z = x + y$:
1. $a_0(z) := z \bmod K \in \mathbb{Z}_K$.
2. For $j = 1, 2, \dots, r - 1$, let $v_j(z) := (a_0(z), \dots, a_{j-1}(z)) \in \mathbb{Z}_K^j$ and set
   $$a_j(z) := (z \bmod p_{v_j(z)}) \bmod K \in \mathbb{Z}_K.$$
3. At leaf $v_r(z) := (a_0(z), \dots, a_{r-1}(z)) \in \mathbb{Z}_K^r$, define
   $$f_{r,K}(z) := (z \bmod q_{v_r(z)}) \bmod 2 \in \{0, 1\}.$$

Finally, define the balanced symmetric Boolean function $F_{r,K}(X,Y) := f_{r,K}(|X| + |Y|)$ on $\{0,1\}^m \times \{0,1\}^m$. Because $f_{r,K}(z)$ depends only on $z \bmod T$, its reduced Hankel matrix $H_{r,K}$ is the $T \times T$ symmetric matrix $H_{x,y} = f_{r,K}((x+y) \bmod T)$ on $\mathbb{Z}_T \times \mathbb{Z}_T$.

### 3.2 Proof of the $(r+1)$-Round Upper Bound

By symmetry of $H_{r,K}$, $D_{r+1}^{A\to B}(F_{r,K}) = D_{r+1}^{B\to A}(F_{r,K})$. Alice and Bob compute $f_{r,K}(x+y)$ in $r+1$ rounds (with Alice starting):
- **Round 1 ($A \to B$):** Alice sends $x \bmod K$ ($\lceil \log_2 K \rceil$ bits). Bob computes $a_0 = (x + y) \bmod K$, determining $v_1 = (a_0)$.
- **Rounds $j = 2, \dots, r$:** At the start of round $j$, the active sender (Bob if $j$ is even, Alice if $j$ is odd) knows $v_{j-1} = (a_0, \dots, a_{j-2})$, while the receiver knows $v_{j-2}$ (for $j=2$, $\emptyset$). The sender transmits $a_{j-2}$ ($\lceil \log_2 K \rceil$ bits) together with its own residue $(x \text{ or } y) \bmod p_{v_{j-1}}$ ($\lceil \log_2 p_{v_{j-1}} \rceil$ bits). The receiver computes $(x+y) \bmod p_{v_{j-1}}$, hence $a_{j-1}$ and $v_j = (a_0, \dots, a_{j-1})$.
- **Round $r + 1$:** The active sender knows the leaf $v_r = (a_0, \dots, a_{r-1})$ and transmits $a_{r-1}$ ($\lceil \log_2 K \rceil$ bits) together with its residue $(x \text{ or } y) \bmod q_{v_r}$ ($\lceil \log_2 q_{v_r} \rceil$ bits). The receiver computes $(x + y) \bmod q_{v_r}$ and outputs $((x+y) \bmod q_{v_r}) \bmod 2 = f_{r,K}(x+y)$.

Total communication is at most $(r+1)\lceil \log_2 K \rceil + r \lceil \log_2 P_{\max} \rceil = O(r^2 \log K) = O(r \log\log m)$ bits.

### 3.3 Proof of the $r$-Round Lower Bound (Density Round Elimination)

Define **Tree Pointer Chasing** $\mathrm{TPC}_{r,K} : \mathcal{X}_1^{(r)} \times \mathcal{X}_2^{(r)} \to \{0,1\}$ recursively in $r \ge 1$ (where **Player 1** speaks in Round 1 and **Player 2** holds the root pointer):
- For $r = 1$: $\mathcal{X}_1^{(1)} := \{0,1\}^K$, $\mathcal{X}_2^{(1)} := \mathbb{Z}_K$, and $\mathrm{TPC}_{1,K}(b, a_0) := b_{a_0}$.
- For $r \ge 2$: $\mathcal{X}_1^{(r)} := \big(\mathcal{X}_2^{(r-1)}\big)^K$, $\mathcal{X}_2^{(r)} := \mathbb{Z}_K \times \big(\mathcal{X}_1^{(r-1)}\big)^K$, and for $x = (x^{(0)}, \dots, x^{(K-1)}) \in \mathcal{X}_1^{(r)}$ and $y = (a_0, (y^{(0)}, \dots, y^{(K-1)})) \in \mathcal{X}_2^{(r)}$,
  $$\mathrm{TPC}_{r,K}(x, y) := \mathrm{TPC}_{r-1,K}\big(y^{(a_0)},\, x^{(a_0)}\big).$$
  (Unrolling the recursion: Player 2 holds $a_0 \in \mathbb{Z}_K$ and all pointers at even depths $2, 4, \dots < r$, plus leaf bits if $r$ is even; Player 1 holds all pointers at odd depths $1, 3, \dots < r$, plus leaf bits if $r$ is odd.)

**Submatrix Embedding into $H_{r,K}$:** Because $\{K\} \cup \{p_v\} \cup \{q_v\}$ are pairwise coprime and every $p_v, q_v > K \ge 2$, the Chinese Remainder Theorem allows Alice and Bob to choose each residue independently:
- To embed $\mathrm{TPC}_{r,K}$ with **Alice as Player 1** (speaking first): restrict Alice to $x \bmod K = 0$, $x \bmod p_v = 0$ at even depths $j$, $x \bmod p_v \in \{0, \dots, K-1\}$ arbitrarily at odd depths $j$, and at leaves $v \in \mathbb{Z}_K^r$ set $x \bmod q_v \in \{0,1\}$ arbitrarily (if $r$ is odd) or $x \bmod q_v = 0$ (if $r$ is even). Restrict Bob oppositely: $y \bmod K \in \mathbb{Z}_K$ arbitrary, $y \bmod p_v \in \{0, \dots, K-1\}$ arbitrary at even depths $j$, $y \bmod p_v = 0$ at odd depths $j$, and at leaves $y \bmod q_v = 0$ (if $r$ is odd) or $y \bmod q_v \in \{0,1\}$ (if $r$ is even). Because $0 \le a < K < p_v$ and $0 \le b \le 1 < q_v$, the sum $x + y$ reproduces every pointer and leaf bit of $\mathrm{TPC}_{r,K}$ identically.
- By symmetry of $H_{r,K}$, swapping Alice and Bob embeds $\mathrm{TPC}_{r,K}$ with **Bob as Player 1**.

Therefore, $D_r(F_{r,K}) = \min(D_r^{A\to B}(F_{r,K}), D_r^{B\to A}(F_{r,K})) \ge D_r^{\mathrm{P1}}(\mathrm{TPC}_{r,K})$, where $D_r^{\mathrm{P1}}$ denotes $r$-round deterministic communication complexity with Player 1 speaking first.

#### Lemma 3.1 (Constant-Invariant Density Round Elimination for $\mathrm{TPC}_{r,K}$)
*For every $r \ge 1$ and $K \ge 12$, if $\mathcal{S}_1 \subseteq \mathcal{X}_1^{(r)}$ and $\mathcal{S}_2 \subseteq \mathcal{X}_2^{(r)}$ have densities $\mu(\mathcal{S}_1) := |\mathcal{S}_1|/|\mathcal{X}_1^{(r)}| \ge 2^{-\delta_1}$ and $\mu(\mathcal{S}_2) := |\mathcal{S}_2|/|\mathcal{X}_2^{(r)}| \ge 2^{-\delta_2}$ with $0 \le \delta_1 \le 2$ and $0 \le \delta_2 \le 1$, then every $r$-round deterministic protocol (Player 1 starting) computing $\mathrm{TPC}_{r,K}$ on $\mathcal{S}_1 \times \mathcal{S}_2$ exchanges strictly more than $\frac{K}{4} - 2$ bits.*

**Proof.** We induct on $r \ge 1$. Suppose for contradiction that a protocol $\Pi$ computes $\mathrm{TPC}_{r,K}$ on $\mathcal{S}_1 \times \mathcal{S}_2$ with total worst-case cost $c \le \frac{K}{4} - 2$ (for fixed-length rounds $c_1 + \dots + c_r \le c$, or more generally variable-length prefix-free round messages where Kraft's inequality gives at most $2^c$ distinct Round-1 messages, so the argument below holds uniformly with $c_1$ replaced by $c$).

- **Base case ($r = 1$):** Here $\mathcal{S}_1 \subseteq \{0,1\}^K$ has $|\mathcal{S}_1| \ge 2^{K - \delta_1}$ and $\mathcal{S}_2 \subseteq \mathbb{Z}_K$ has $s := |\mathcal{S}_2| \ge K \cdot 2^{-\delta_2} \ge K / 2$. Since every string in $\{0,1\}^s$ extends to $2^{K - s}$ strings in $\{0,1\}^K$, the restriction of $\mathcal{S}_1$ to the coordinates in $\mathcal{S}_2$ contains at least $|\mathcal{S}_1| / 2^{K - s} \ge 2^{s - \delta_1}$ distinct $s$-bit strings. Any two inputs in $\mathcal{S}_1$ differing on some $a \in \mathcal{S}_2$ must send distinct Round-1 messages, so $2^{c_1} \ge 2^{s - \delta_1}$ and
  $$c \ge c_1 \ge s - \delta_1 \ge \frac{K}{2} - 2 > \frac{K}{4} - 2,$$
  a contradiction (as $K \ge 12$).

- **Inductive step ($r \ge 2$):** In Round 1, Player 1 sends $c_1$ bits, partitioning $\mathcal{S}_1$ into at most $2^{c_1}$ classes. Pick a largest message class $\mathcal{S}'_1 \subseteq \mathcal{S}_1$ (with Round-1 message $m_1$); its density in $\mathcal{X}_1^{(r)} = (\mathcal{X}_2^{(r-1)})^K$ satisfies $\mu(\mathcal{S}'_1) \ge 2^{-(\delta_1 + c_1)}$.
  For each $a \in \mathbb{Z}_K$:
  - Let $\mathcal{P}_a := \{x^{(a)} : x \in \mathcal{S}'_1\} \subseteq \mathcal{X}_2^{(r-1)}$ be the $a$-th coordinate projection, with density $\alpha_a := |\mathcal{P}_a| / |\mathcal{X}_2^{(r-1)}|$. Since $\mathcal{S}'_1 \subseteq \prod_{a=0}^{K-1} \mathcal{P}_a$,
    $$2^{-(\delta_1 + c_1)} \le \mu(\mathcal{S}'_1) \le \prod_{a=0}^{K-1} \alpha_a \implies \sum_{a=0}^{K-1} \log_2(1/\alpha_a) \le \delta_1 + c_1.$$
  - Let $\beta_a := |\{y \in (\mathcal{X}_1^{(r-1)})^K : (a, y) \in \mathcal{S}_2\}| / |\mathcal{X}_1^{(r-1)}|^K$. Then $\frac{1}{K} \sum_{a=0}^{K-1} \beta_a = \mu(\mathcal{S}_2) \ge 2^{-\delta_2}$.

  Define $B_{\mathrm{good}} := \{a \in \mathbb{Z}_K : \beta_a \ge \frac{1}{2} 2^{-\delta_2}\}$. Since $\beta_a \le 1$, we have $2^{-\delta_2} \le \frac{|B_{\mathrm{good}}|}{K} + \frac{1}{2} 2^{-\delta_2}$, whence $|B_{\mathrm{good}}| \ge \frac{K}{2} 2^{-\delta_2}$. Choosing $a^* \in B_{\mathrm{good}}$ minimizing $\log_2(1/\alpha_a)$ yields
  $$\delta'_2 := \log_2(1/\alpha_{a^*}) \le \frac{\delta_1 + c_1}{|B_{\mathrm{good}}|} \le \frac{2 \cdot 2^{\delta_2} (\delta_1 + c_1)}{K} \le \frac{4(2 + c)}{K} \le \frac{4(K/4)}{K} = 1.$$
  Meanwhile, since $\beta_{a^*} \ge 2^{-(\delta_2 + 1)}$, averaging over the remaining $K - 1$ coordinates $y^{(-a^*)} \in (\mathcal{X}_1^{(r-1)})^{K-1}$ gives a fixed $y^{(-a^*)}$ such that the slice $\mathcal{T}_1 := \{w \in \mathcal{X}_1^{(r-1)} : (a^*, w, y^{(-a^*)}) \in \mathcal{S}_2\}$ has density at least $2^{-\delta'_1}$ in $\mathcal{X}_1^{(r-1)}$, where
  $$\delta'_1 := \delta_2 + 1 \le 1 + 1 = 2.$$
  Set $\mathcal{T}_2 := \mathcal{P}_{a^*} \subseteq \mathcal{X}_2^{(r-1)}$ (density $2^{-\delta'_2}$), and for each $u \in \mathcal{T}_2$ fix a witness $\phi(u) \in \mathcal{S}'_1$ with $\phi(u)^{(a^*)} = u$. Running Rounds $2, \dots, r$ of $\Pi$ starting from message $m_1$ on inputs $(a^*, w, y^{(-a^*)}) \in \mathcal{S}_2$ (held by new Player 1) and $\phi(u) \in \mathcal{S}'_1$ (held by new Player 2) computes $\mathrm{TPC}_{r,K}(\phi(u), (a^*, w, y^{(-a^*)})) = \mathrm{TPC}_{r-1,K}(w, u)$ for all $(w, u) \in \mathcal{T}_1 \times \mathcal{T}_2$ in $r - 1$ rounds with cost $c_2 + \dots + c_r \le c \le \frac{K}{4} - 2$, contradicting the induction hypothesis. $\square$

Applying Lemma 3.1 with $\mathcal{S}_1 = \mathcal{X}_1^{(r)}$, $\mathcal{S}_2 = \mathcal{X}_2^{(r)}$ ($\delta_1 = \delta_2 = 0$) gives $D_r(F_{r,K}) > \frac{K}{4} - 2$. Since $\log_2 m = \Theta(r K^r \log K)$ and $\log_2\log_2 m = \Theta(r \log K)$, we have $K = \Theta\big((\frac{\log m}{r \log\log m})^{1/r}\big)$, proving Theorem 2. $\square$

---

## 4. Theorem 3: One-Way Direction Symmetry Beyond Determinism

> **Theorem 3 (One-Way Direction Symmetry Taxonomy for Symmetric Boolean Functions).**
> Let $F : \{0,1\}^m \times \{0,1\}^n \to \{0,1\}$ be a symmetric Boolean function with $m \le n$ and reduced $(m+1) \times (n+1)$ Hankel matrix $H_{i,j} = f(i+j)$.
> 1. *(Nondeterministic, Unambiguous, and Las Vegas One-Way)*
>    - $N^{A\to B}(F) = N^{B\to A}(F) = \lceil \log_2 \mathrm{rank}_{\mathbb{B}}(H) \rceil$ and $U^{A\to B}(F) = U^{B\to A}(F) = \lceil \log_2 \mathrm{rank}_{\mathrm{bin}}(H) \rceil$.
>    - For every $\varepsilon \in [0, 1)$, $R_{0,\varepsilon}^{A\to B}(F) \le D_1^{A\to B}(F) \le \left\lceil \frac{1}{1-\varepsilon} R_{0,\varepsilon}^{B\to A}(F) \right\rceil$ (for both public- and private-coin $R_{0,\varepsilon}$) and $Q_{0,\varepsilon}^{A\to B}(F) \le D_1^{A\to B}(F) \le \left\lceil \frac{1}{1-\varepsilon} Q_{0,\varepsilon}^{B\to A}(F) \right\rceil$ (for unentangled $Q_{0,\varepsilon}$, with or without public coins; tight with the ceiling).
> 2. *(Non-Maximal Universal Direction Symmetry)* Suppose $\#\mathrm{row}(H) < m + 1$, and let $\lambda \ge 1$ be the minimal period of `TR03-083` Theorem 1. For every one-way model $\mathcal{C} \in \{R_\varepsilon^{\mathrm{pub}}, R_\varepsilon^{\mathrm{priv}}, R_{0,\varepsilon}, Q_\varepsilon, Q_\varepsilon^*\}$ (preserving the exact error $\varepsilon$):
>    - if $\lambda \mid (n - m)$, then $\mathcal{C}^{A\to B}(F) = \mathcal{C}^{B\to A}(F)$;
>    - for all $m \le n$ with $\#\mathrm{row}(H) < m + 1$, $\frac{1}{2}(\mathcal{C}^{B\to A}(F) - 1) \le \mathcal{C}^{A\to B}(F) \le 2\,\mathcal{C}^{B\to A}(F) + 1$.
> 3. *(Strict Failure of Exact Non-Maximal Symmetry and Shorter-Party Optimality when $\lambda \nmid (n - m)$)*
>    - **(Message-size & VC reversal at $m=4, n=5$):** For $f_1 = (1,1,0,1,0,1,0,1,0,0)$ ($\#\mathrm{row}=\#\mathrm{col}=4 < 5$, $\lambda = 2$), $\mathrm{VC}(H^T) = 2 > 1 = \mathrm{VC}(H)$, and for $3$-message public-coin one-way protocols $\varepsilon_{A\to B}(H,3) = \frac{2}{15} > \frac{1}{8} = \varepsilon_{B\to A}(H,3)$; thus $S_{1/8}^{\mathrm{pub},A\to B}(F_1) = 4 > 3 = S_{1/8}^{\mathrm{pub},B\to A}(F_1)$.
>    - **(Bit-complexity reversal at $m=5, n=6$):** For $f_2 = (1,1,0,0,1,0,0,1,0,0,1,1)$ ($\#\mathrm{row}=\#\mathrm{col}=5 < 6$, $\lambda = 3$), for $1$-bit ($2$-message) public-coin one-way protocols $\varepsilon_{A\to B}(H,2) = \frac{5}{18} > \frac{27}{98} = \varepsilon_{B\to A}(H,2)$; thus $R_{27/98}^{\mathrm{pub},A\to B}(F_2) = 2 > 1 = R_{27/98}^{\mathrm{pub},B\to A}(F_2)$.
> 4. *(Maximal Regime $m < n$, $\#\mathrm{row}(H) = m + 1$)*
>    - **(Exponential $B \to A$ vs. $A \to B$ gap):** For every $m \ge 1$ and $n = 2^{m+1}-1$, taking $f$ to be a binary de Bruijn sequence of order $m+1$ gives $R_\varepsilon^{\mathrm{pub},A\to B}(F),\, Q_\varepsilon^{A\to B}(F) \le D_1^{A\to B}(F) = \lceil \log_2(m+1) \rceil$ while $R_\varepsilon^{\mathrm{pub},B\to A}(F), Q_\varepsilon^{B\to A}(F) \ge (1 - H_2(\varepsilon))(m+1)$ for all $\varepsilon \in (0, 1/2)$.
>    - **(Exponential Reverse VC-Dimension Gap):** For every $k \ge 2$, $m = 2^k - 1$, and $n = k(2m+2)+m$, there is a symmetric Boolean function with $\mathrm{VC}(H^T) \ge k$ and $\mathrm{VC}(H) \le \log_2 k + O(\log\log k)$.
>    - **(Universal Upper Bounds):** For every $(m+1) \times (n+1)$ Boolean Hankel matrix with $m \le n$,
>      $$R_\varepsilon^{\mathrm{pub},A\to B}(F) \le \min\!\left\{\left\lceil \frac{n+1}{m+1} \right\rceil R_\varepsilon^{\mathrm{pub},B\to A}(F),\; 2^{R_\varepsilon^{\mathrm{pub},B\to A}(F)},\; \lceil \log_2(m+1) \rceil\right\}.$$

### 4.1 Proof of Theorem 3(1)

- In a nondeterministic one-way $A \to B$ protocol with $K$ messages (in the standard [KN97, Kla00] model where the sender may also reject locally without emitting a message when no $1$-certificate exists), each message $c \in \{1,\dots,K\}$ defines the set $A_c \subseteq [m]$ of rows allowed to send $c$ and the set $B_c \subseteq [n]$ of columns on which Bob accepts $c$; correctness means $H^{-1}(1) = \bigcup_{c=1}^K (A_c \times B_c)$, i.e., a cover of $H^{-1}(1)$ by $K$ $1$-monochromatic rectangles, whose minimum size is the Boolean rank $\mathrm{rank}_{\mathbb{B}}(H) = \mathrm{rank}_{\mathbb{B}}(H^T)$. Unambiguous one-way protocols correspond identically to partitions into disjoint $1$-monochromatic rectangles, giving binary rank $\mathrm{rank}_{\mathrm{bin}}(H) = \mathrm{rank}_{\mathrm{bin}}(H^T)$.
- Separately for each Las Vegas model:
  - By Ďuriš–Hromkovič–Rolim–Schnitger [DHRS97] (and directly via conditional mutual information $I(Y : M, R) = I(Y : M \mid R) \le c$ for a uniform distinct column $Y$ and public coin $R$), every total Boolean function satisfies $R_{0,\varepsilon}^{B\to A}(F) \ge (1-\varepsilon)\log_2 \#\mathrm{col}(H)$ (for both public- and private-coin protocols).
  - By the proof of Klauck [Kla00, Theorem 4] (via Holevo's bound, conditioning on any public coin if present), every total Boolean function satisfies $Q_{0,\varepsilon}^{B\to A}(F) \ge (1-\varepsilon)\log_2 \#\mathrm{col}(H)$ (for unentangled one-way quantum Las Vegas protocols, with or without public coins).

  Combining each bound independently with `TR03-083` Theorem 4 ($\#\mathrm{row}(H) \le \#\mathrm{col}(H)$ for $m \le n$) and taking ceilings yields
  $$R_{0,\varepsilon}^{A\to B}(F) \le D_1^{A\to B}(F) = \lceil \log_2 \#\mathrm{row}(H) \rceil \le \left\lceil \frac{1}{1-\varepsilon} R_{0,\varepsilon}^{B\to A}(F) \right\rceil, \qquad Q_{0,\varepsilon}^{A\to B}(F) \le D_1^{A\to B}(F) = \lceil \log_2 \#\mathrm{row}(H) \rceil \le \left\lceil \frac{1}{1-\varepsilon} Q_{0,\varepsilon}^{B\to A}(F) \right\rceil.$$
  *(Remark on tightness of the ceiling: without the outer ceiling, the inequality $R_{0,\varepsilon}^{A\to B}(F) \le \frac{1}{1-\varepsilon} R_{0,\varepsilon}^{B\to A}(F)$ can fail by strictly less than $1$, e.g., at $m = 5, n = 6, f = (1,0,0,1,0,1,0,1,0,1,0,0), \varepsilon = 1/5$, where $R_{0,1/5}^{B\to A}(F) = 2$ and $R_{0,1/5}^{A\to B}(F) = 3 = \lceil 2 / (4/5) \rceil$.)* $\square$

### 4.2 Proof of Theorem 3(2) (Non-Maximal Block-Symmetry Theorem)

Assume $m \le n$ and $\#\mathrm{row}(H) < m + 1$. By `TR03-083` Theorem 1, Corollary 3, and Theorem 2, there exist integers $0 \le m_0 < m_1 \le m$ and $\lambda \in \{1, \dots, m_1 - m_0\}$ such that:
1. $f$ is $\lambda$-periodic on $[m_0 .. m_1 + n]$ (denote its $\lambda$-periodic extension to $\mathbb{Z}$ by $f_{\mathrm{per}}$);
2. $K := \#\mathrm{row}(H) = \#\mathrm{col}(H) = m_0 + \lambda + (m - m_1)$;
3. The $K$ pairwise distinct rows of $H$ are indexed by $A \cup P \cup B$, where $A := \{0, \dots, m_0 - 1\}$, $P := \{m_0, \dots, m_0 + \lambda - 1\}$, and $B := \{m_1 + 1, \dots, m\}$;
4. Symmetrically (since $f$ is $\lambda$-periodic on $[m_0 .. (m_1 + n - m) + m]$), the $K$ pairwise distinct columns of $H$ are indexed by $A' \cup P' \cup B'$, where $A' := \{0, \dots, m_0 - 1\}$, $P' := \{m_0, \dots, m_0 + \lambda - 1\}$, and $B' := \{m_1 + n - m + 1, \dots, n\}$.

Let $H_{\mathrm{red}}$ be the $K \times K$ submatrix of $H$ on $(A \cup P \cup B) \times (A' \cup P' \cup B')$. Because deduplicating identical rows and columns preserves $\mathcal{C}^{A\to B}$ and $\mathcal{C}^{B\to A}$, it suffices to work with $H_{\mathrm{red}}$. Check its $2 \times 2$ block decomposition into $(A \cup P,\, B)$ vs. $(A' \cup P',\, B')$:
- **Top-left block $M_1 := H_{A \cup P,\, A' \cup P'}$:** For $i, j \in \{0, \dots, m_0 + \lambda - 1\}$, $(M_1)_{i, j} = f(i + j) = (M_1)_{j, i}$, so **$M_1 = M_1^T$ is symmetric**.
- **Bottom-right block $M_2 := H_{B,\, B'}$:** Indexing $B$ by $u \in \{1, \dots, m - m_1\}$ (row $m_1 + u$) and $B'$ by $v \in \{1, \dots, m - m_1\}$ (col $m_1 + n - m + v$), we have $(M_2)_{u, v} = f(2 m_1 + n - m + u + v) = (M_2)_{v, u}$, so **$M_2 = M_2^T$ is symmetric**.
- **Off-diagonal blocks $H_{A \cup P,\, B'}$ and $H_{B,\, A' \cup P'}$:**
  - For $i \in A \cup P$ ($0 \le i \le m_0 + \lambda - 1 \le m_1 - 1$) and $v \in \{1, \dots, m - m_1\}$, the sum $i + (m_1 + n - m + v)$ lies in $[m_1 + 1,\, m_1 - 1 + n] \subseteq [m_0 .. m_1 + n]$, hence $(H_{A \cup P,\, B'})_{i, v} = f_{\mathrm{per}}(i + m_1 + n - m + v)$. Meanwhile, for any $j \in P'$ ($m_0 \le j \le m_0 + \lambda - 1 \le m_1 - 1$), $i + j \in [m_0,\, 2m_1 - 2] \subseteq [m_0 .. m_1 + n]$, so $(M_1)_{i, j} = f_{\mathrm{per}}(i + j)$. Letting $j_v \in P'$ be the unique index with $j_v \equiv m_1 + n - m + v \pmod{\lambda}$, we obtain
    $$(H_{A \cup P,\, B'})_{i, v} = (M_1)_{i,\, j_v} \qquad \forall i \in A \cup P,\; v \in \{1,\dots,m-m_1\}.$$
  - Symmetrically, for $u \in \{1, \dots, m - m_1\}$ and $j \in A' \cup P'$, the sum $(m_1 + u) + j$ lies in $[m_1 + 1,\, m + m_1 - 1] \subseteq [m_0 .. m_1 + n]$, so letting $i_u \in P$ be the unique index with $i_u \equiv m_1 + u \pmod{\lambda}$,
    $$(H_{B,\, A' \cup P'})_{u, j} = (M_1)_{i_u,\, j} \qquad \forall u \in \{1,\dots,m-m_1\},\; j \in A' \cup P'.$$

**Case 1 ($\lambda \mid (n - m)$):** Then $i_u = j_u$ for all $u \in \{1, \dots, m - m_1\}$, so $(H_{A \cup P,\, B'})_{i, u} = (M_1)_{i, i_u} = (M_1)_{i_u, i} = (H_{B,\, A' \cup P'})_{u, i}$. Together with $M_1 = M_1^T$ and $M_2 = M_2^T$, this means $H_{\mathrm{red}} = H_{\mathrm{red}}^T$ is literally symmetric! Hence $\mathcal{C}^{A\to B}(F) = \mathcal{C}^{B\to A}(F)$ identically for every model $\mathcal{C}$.

**Case 2 (Arbitrary $m \le n$ with $\#\mathrm{row}(H) < m + 1$):** Let $\Pi$ be an optimal $B \to A$ protocol for $H_{\mathrm{red}}$ in model $\mathcal{C}$ of cost $c = \mathcal{C}^{B\to A}(F)$ and error $\le \varepsilon$. Restricting $\Pi$ to $M_1$ and $M_2$ and transposing (using $M_1 = M_1^T$ and $M_2 = M_2^T$) yields $A \to B$ protocols $\Pi_1$ for $M_1$ and $\Pi_2$ for $M_2$, each of cost $\le c$ and exact error $\le \varepsilon$. Construct an $A \to B$ protocol $\Pi'$ for $H_{\mathrm{red}}$:
- If Alice's input $x \in A \cup P$, she sends flag bit `0` together with her $\Pi_1$-message for $x$ (padded to length $2c$). On receiving `0`, Bob evaluates $\Pi_1$ on $y$ (if $y \in A' \cup P'$) or on $j_v \in P'$ (if $y = v \in B'$), computing $(M_1)_{x, y}$ or $(M_1)_{x, j_v} = H_{\mathrm{red}}(x, y)$ with error $\le \varepsilon$.
- If Alice's input $x = u \in B$, she sends flag bit `1` together with **both** her $\Pi_1$-message for $i_u \in P$ (cost $\le c$) and her $\Pi_2$-message for $u \in B$ (cost $\le c$). On receiving `1`, Bob uses *only* the first message if $y \in A' \cup P'$ (computing $(M_1)_{i_u, y} = H_{\mathrm{red}}(x, y)$) and *only* the second message if $y \in B'$ (computing $(M_2)_{u, y} = H_{\mathrm{red}}(x, y)$).

Because for every input pair $(x, y)$ Bob evaluates **exactly one** sub-protocol ($\Pi_1$ or $\Pi_2$), there is **zero error inflation** (no union bound): $\Pi'$ has exact error $\le \varepsilon$ (and zero error for Las Vegas) and cost at most $2c + 1$ bits (or qubits, with Alice sending $|0\rangle|\psi_x^{(1)}\rangle|0\rangle$ or $|1\rangle|\psi_{i_u}^{(1)}\rangle|\psi_u^{(2)}\rangle$ and Bob measuring the flag qubit first). Thus $\mathcal{C}^{A\to B}(F) \le 2\mathcal{C}^{B\to A}(F) + 1$. Reversing the roles of rows and columns in the identical construction gives $\mathcal{C}^{B\to A}(F) \le 2\mathcal{C}^{A\to B}(F) + 1$. $\square$

### 4.3 Proof of Theorem 3(3) (Exact Primal–Dual Witnesses for $\lambda \nmid (n-m)$)

Both witnesses are verified in exact rational (`Fraction`) arithmetic in `verify.py`.

#### Witness 1 ($m = 4 < n = 5$, $K = 3$ messages, and VC-dimension reversal)
Let $f_1 = (1, 1, 0, 1, 0, 1, 0, 1, 0, 0)$ (period $\lambda = 2$ on $[1..8]$, $m_0 = 1$, $m_1 = 3$, $n - m = 1 \not\equiv 0 \pmod 2$). Its $5 \times 6$ Hankel matrix $H_1$ has $\#\mathrm{row}(H_1) = \#\mathrm{col}(H_1) = 4 < 5$; keeping unique rows $\{0, 1, 2, 4\}$ and unique columns $\{0, 1, 2, 5\}$ yields the $4 \times 4$ reduced matrix
$$M_1 = \begin{pmatrix} 1 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 0 & 1 & 0 & 0 \end{pmatrix}.$$
- **VC-dimension reversal:** Columns $\{0, 3\}$ of $M_1$ have row restrictions $(1,1), (1,0), (0,1), (0,0)$, so $\mathrm{VC}(H_1^T) = 2$. Conversely, direct inspection of all $\binom{4}{2} = 6$ pairs of rows of $M_1$ shows every pair realizes at most $3$ of the $4$ bit-pairs across the $4$ columns (each omits $(0,0)$, $(0,1)$, or $(1,1)$), so $\mathrm{VC}(H_1) = 1 < 2 = \mathrm{VC}(H_1^T)$.
- **Upper bound $\varepsilon_{B\to A}(M_1, 3) \le \frac{1}{8}$:** Consider the explicit public-coin $3$-message $B \to A$ protocol on $M_1$ (where Bob maps columns $(0,1,2,3)$ to messages in $\{0,1,2\}$ and Alice outputs $1$ with the listed probabilities for rows $(0,1,2,3)$):
  - Prob. $1/8$: msg $(0,0,1,2)$, dec $0 \mapsto (1,1,0,1)$, $1 \mapsto (0,1,0,0)$, $2 \mapsto (1,0,1,0)$.
  - Prob. $1/4$: msg $(0,1,0,2)$, dec $0 \mapsto (\tfrac{1}{2},1,0,0)$, $1 \mapsto (1,0,1,1)$, $2 \mapsto (1,0,1,0)$.
  - Prob. $1/8$: msg $(0,1,1,2)$, dec $0 \mapsto (1,1,0,0)$, $1 \mapsto (0,0,1,1)$, $2 \mapsto (1,0,1,0)$.
  - Prob. $1/8$: msg $(0,1,2,0)$, dec $0 \mapsto (1,0,1,0)$, $1 \mapsto (1,0,1,1)$, $2 \mapsto (0,1,0,0)$.
  - Prob. $1/4$: msg $(0,1,2,1)$, dec $0 \mapsto (1,1,0,0)$, $1 \mapsto (1,0,1,\tfrac{1}{2})$, $2 \mapsto (0,1,0,0)$.
  - Prob. $1/8$: msg $(0,1,2,2)$, dec $0 \mapsto (1,1,0,0)$, $1 \mapsto (1,0,1,1)$, $2 \mapsto (0,1,0,0)$.

  Direct entrywise summation over all $16$ entries $(i,j)$ yields error $\le \frac{1}{8}$ on every entry.
- **Lower bound $\varepsilon_{A\to B}(M_1, 3) \ge \frac{2}{15}$:** Define the probability distribution $\mu_1$ on $\{0,1,2,3\}^2$ by
  $$15\,\mu_1 = \begin{pmatrix} 2 & 1 & 0 & 1 \\ 1 & 1 & 0 & 1 \\ 2 & 0 & 0 & 2 \\ 1 & 1 & 0 & 2 \end{pmatrix}, \qquad \sum_{i,j} 15\,\mu_1(i,j) = 15.$$
  For any deterministic $3$-message $A \to B$ protocol with row-partition $S_0 \sqcup S_1 \sqcup S_2 = \{0,1,2,3\}$, the minimum $\mu_1$-error is $\sum_{b=0}^2 \sum_{j=0}^3 \min\big(\sum_{i \in S_b : (M_1)_{i,j}=0} \mu_1(i,j),\, \sum_{i \in S_b : (M_1)_{i,j}=1} \mu_1(i,j)\big)$. Exhaustive evaluation over all $14$ canonical partitions of $4$ rows into $\le 3$ classes confirms every partition has $\mu_1$-error $\ge \frac{2}{15}$. By Yao's minimax principle, $\varepsilon_{A\to B}(M_1, 3) \ge \frac{2}{15} > \frac{1}{8}$. Hence at $\varepsilon = 1/8$, $S_{1/8}^{\mathrm{pub},A\to B}(F_1) = 4 > 3 = S_{1/8}^{\mathrm{pub},B\to A}(F_1)$.

#### Witness 2 ($m = 5 < n = 6$, $1$-bit reversal $R_{27/98}^{\mathrm{pub},A\to B} = 2 > 1 = R_{27/98}^{\mathrm{pub},B\to A}$)
Let $f_2 = (1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1)$ (period $\lambda = 3$ on $[1..10]$, $m_0 = 1$, $m_1 = 4$, $n - m = 1 \not\equiv 0 \pmod 3$). Its $6 \times 7$ Hankel matrix $H_2$ has $\#\mathrm{row}(H_2) = \#\mathrm{col}(H_2) = 5 < 6$; keeping unique rows $\{0,1,2,3,5\}$ and unique columns $\{0,1,2,3,6\}$ gives the $5 \times 5$ reduced matrix
$$M_2 = \begin{pmatrix} 1 & 1 & 0 & 0 & 0 \\ 1 & 0 & 0 & 1 & 1 \\ 0 & 0 & 1 & 0 & 0 \\ 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & 1 \end{pmatrix}.$$
- **Upper bound $\varepsilon_{B\to A}(M_2, 2) \le \frac{27}{98}$:** The $1$-bit ($2$-message) public-coin $B \to A$ protocol on $M_2$ assigning probabilities $w/98$ to the $11$ column-mappings below (listing Bob's message vector on columns $(0,1,2,3,4)$ and Alice's probability of outputting $1$ on rows $(0,1,2,3,4)$ for message $0$ and message $1$) achieves exact error $\le \frac{27}{98}$ on all $25$ entries:
  - $w = 6$: $(0,1,0,0,0)$, $0 \mapsto (0,1,\tfrac{1}{2},0,1)$, $1 \mapsto (1,0,0,1,0)$.
  - $w = 9$: $(0,0,1,0,0)$, $0 \mapsto (1,1,0,\tfrac{8}{9},0)$, $1 \mapsto (0,0,1,0,1)$.
  - $w = 10$: $(0,1,1,0,0)$, $0 \mapsto (0,1,0,0,0)$, $1 \mapsto (1,0,1,1,1)$.
  - $w = 10$: $(0,1,0,1,0)$, $0 \mapsto (\tfrac{2}{5},1,1,0,1)$, $1 \mapsto (0,0,0,1,0)$.
  - $w = 7$: $(0,0,1,1,0)$, $0 \mapsto (1,1,0,1,\tfrac{5}{7})$, $1 \mapsto (0,0,1,0,0)$.
  - $w = 6$: $(0,1,1,1,0)$, $0 \mapsto (1,1,0,0,1)$, $1 \mapsto (0,0,\tfrac{2}{3},1,0)$.
  - $w = 1$: $(0,1,0,0,1)$, $0 \mapsto (0,1,1,0,0)$, $1 \mapsto (1,0,0,1,1)$.
  - $w = 11$: $(0,0,1,0,1)$, $0 \mapsto (1,1,0,\tfrac{3}{11},0)$, $1 \mapsto (0,0,\tfrac{2}{11},0,1)$.
  - $w = 11$: $(0,1,1,0,1)$, $0 \mapsto (\tfrac{7}{11},1,0,0,0)$, $1 \mapsto (0,0,0,1,1)$.
  - $w = 13$: $(0,0,0,1,1)$, $0 \mapsto (1,0,1,0,0)$, $1 \mapsto (0,1,0,0,\tfrac{7}{13})$.
  - $w = 14$: $(0,0,1,1,1)$, $0 \mapsto (1,0,0,\tfrac{9}{14},0)$, $1 \mapsto (0,\tfrac{5}{7},\tfrac{6}{7},0,1)$.

  Note $\sum w = 98$, and every fractional decoding probability $p/q$ multiplies a weight $w$ divisible by $q$, so this splits directly into a uniform mixture of $98$ deterministic $1$-bit $B \to A$ protocols.
- **Lower bound $\varepsilon_{A\to B}(M_2, 2) \ge \frac{5}{18}$:** Define the probability distribution $\mu_2$ on $\{0,1,2,3,4\}^2$ by
  $$18\,\mu_2 = \begin{pmatrix} 2 & 1 & 0 & 0 & 1 \\ 1 & 1 & 1 & 0 & 1 \\ 1 & 1 & 1 & 0 & 1 \\ 2 & 1 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 & 1 \end{pmatrix}, \qquad \sum_{i,j} 18\,\mu_2(i,j) = 18.$$
  Exhaustive evaluation over all $16$ canonical partitions of $5$ rows into $\le 2$ classes confirms every deterministic $1$-bit $A \to B$ protocol has $\mu_2$-error at least $\frac{5}{18}$. Since $\frac{5}{18} = \frac{245}{882} > \frac{243}{882} = \frac{27}{98}$, at $\varepsilon = \frac{27}{98} < \frac{1}{3}$ we have $R_{\varepsilon}^{\mathrm{pub},B\to A}(F_2) = 1$ and $R_{\varepsilon}^{\mathrm{pub},A\to B}(F_2) \ge 2$. Moreover, $R_{\varepsilon}^{\mathrm{pub},A\to B}(F_2) \le 2$ (hence $= 2$): rows $2, 4$ of $M_2$ differ only in column $4$, and rows $0, 3$ differ only in column $0$, so the uniform mixture of the four $4$-message ($2$-bit) deterministic $A \to B$ protocols—two merging $\{2,4\}$ (decoding column $4$ as $0$ or $1$) and two merging $\{0,3\}$ (decoding column $0$ as $0$ or $1$)—has exact error $\frac{1}{4} < \frac{27}{98}$ on entries $(0,0), (3,0), (2,4), (4,4)$ and error $0$ on all other $21$ entries. $\square$

### 4.4 Proof of Theorem 3(4) (Maximal Regime $m < n$)

- **Exponential $B \to A$ vs. $A \to B$ separation via de Bruijn sequences:** Let $m \ge 1$ and $n := 2^{m+1} - 1$. Let $w \in \{0,1\}^{2^{m+1}+m}$ be a binary de Bruijn sequence of order $m + 1$ (linearized by appending its first $m$ bits), so every string $s \in \{0,1\}^{m+1}$ appears as a contiguous substring $w[j..j+m]$ for a unique $j \in [n]$. Set $f(t) := w_t$ for $t \in [m+n]$. Then the columns of $H$ enumerate all of $\{0,1\}^{m+1}$, so $H$ is identical to the communication matrix of $\mathrm{INDEX}_{m+1}$ (Bob holding the $(m+1)$-bit string $s$, Alice holding the index $i \in [m]$). Hence $R_\varepsilon^{\mathrm{pub},A\to B}(F),\, Q_\varepsilon^{A\to B}(F) \le D_1^{A\to B}(F) = \lceil \log_2(m+1) \rceil$, whereas by Kremer–Nisan–Ron [KNR99] and Nayak [Nay99], $R_\varepsilon^{\mathrm{pub},B\to A}(F),\, Q_\varepsilon^{B\to A}(F) \ge (1 - H_2(\varepsilon))(m+1)$.
- **Exponential reverse VC-dimension gap ($\mathrm{VC}(H^T) \gg \mathrm{VC}(H)$ for $m < n$):** Fix $k \ge 2$, put $m := 2^k - 1$, $B := 2m + 2$, and $n := k B + m$. For $t \in \{1, \dots, k\}$ and $i \in \{0, \dots, 2^k - 1\}$, let $\mathrm{bit}_t(i) := \lfloor i / 2^{t-1} \rfloor \bmod 2$ be the $t$-th binary digit of $i$. Define $f : [m + n] \to \{0,1\}$ by
  $$f(z) := \begin{cases} \mathrm{bit}_t(i) & \text{if } z = t B + i \text{ for some } t \in \{1,\dots,k\},\; i \in [m], \\ 0 & \text{otherwise.} \end{cases}$$
  1. *Lower bound on $\mathrm{VC}(H^T)$:* For columns $y_t := t B$ ($t = 1, \dots, k$) and rows $x \in [m] = \{0, \dots, 2^k - 1\}$, we have $H_{x, y_t} = f(t B + x) = \mathrm{bit}_t(x)$. As $x$ varies over $[m]$, the vector $(\mathrm{bit}_1(x), \dots, \mathrm{bit}_k(x))$ hits all $2^k$ patterns in $\{0,1\}^k$. Thus $\mathrm{VC}(H^T) \ge k$.
  2. *Upper bound on $\mathrm{VC}(H)$:* Let $I = \{x_1 < x_2 < \dots < x_d\} \subseteq [m]$ be any set of $d \ge 1$ rows. Because the $k$ blocks $[tB,\, tB+m]$ are separated by gaps of $m + 1$ zero entries (endpoint distance $m + 2$), every column window $[y,\, y+m]$ intersects at most one block $[tB,\, tB+m]$. Any non-zero column therefore has $y = tB + r$ for a unique $t \in \{1, \dots, k\}$ and $r \in [-m, m]$, yielding entry $H_{x, y} = \mathbf{1}_{x + r \in [0, m]} \cdot \mathrm{bit}_t(x + r)$.
     Fix $t \in \{1, \dots, k\}$:
     - First, consider the unclipped periodic vector $v_t(r) := (\mathrm{bit}_t(x_1 + r), \dots, \mathrm{bit}_t(x_d + r))$ as $r$ varies over $\mathbb{Z}_{2^t}$. Each coordinate $x_j + r \bmod 2^t$ transitions between $0$ and $1$ at exactly two residues ($r \equiv -x_j$ and $r \equiv 2^{t-1} - x_j \pmod{2^t}$), so across all $r \in \mathbb{Z}$, $v_t(r)$ takes at most $2d$ distinct values.
     - Second, for any $r \in [-m, m]$, the indicator vector $(\mathbf{1}_{x_1 + r \in [0,m]}, \dots, \mathbf{1}_{x_d + r \in [0,m]})$ is either all-$1$ (if $r = 0$), a suffix of $1$s (if $r < 0$, at most $d$ non-all-zero suffixes), or a prefix of $1$s (if $r > 0$, at most $d$ non-all-zero prefixes), giving at most $2d + 1$ clipping masks.
     - Multiplying, each block $t$ produces at most $2d(2d+1)$ distinct non-zero restrictions on $I$. Summing over $t \in \{1, \dots, k\}$ and adding the all-zero column gives at most $1 + 2 k d (2d + 1)$ distinct column restrictions on $I$. If $I$ is shattered, $2^d \le 1 + 2 k d (2d + 1)$, which forces $d \le \log_2 k + O(\log\log k)$ (and strictly $d < k$ for all $k \ge 14$, since $2^{14} = 16384 > 11369 = 1 + 2 \cdot 14^2 \cdot 29$).
- **Universal upper bounds for $m \le n$:**
  1. Partitioning the $n+1$ columns of $H$ into $q := \lceil (n+1)/(m+1) \rceil$ overlapping $(m+1) \times (m+1)$ contiguous blocks $H^{(s)}$ (each of which is symmetric, so $R_\varepsilon^{\mathrm{pub},A\to B}(H^{(s)}) = R_\varepsilon^{\mathrm{pub},B\to A}(H^{(s)}) \le R_\varepsilon^{\mathrm{pub},B\to A}(H)$): Alice sends her $A \to B$ message for each of the $q$ blocks using shared randomness, and Bob decodes solely from the block containing his column $y$ (preserving exact error $\varepsilon$), giving $R_\varepsilon^{\mathrm{pub},A\to B}(F) \le \lceil \frac{n+1}{m+1} \rceil R_\varepsilon^{\mathrm{pub},B\to A}(F)$.
  2. For *any* Boolean matrix $M$ with $c = R_\varepsilon^{\mathrm{pub},B\to A}(M)$, on shared coin $r$ the deterministic $B \to A$ protocol has decoding function $\mathrm{Dec}_r(x, \cdot) \in \{0,1\}^{2^c}$: Alice simply sends her entire $2^c$-bit decoding table to Bob, who looks up entry $m_r(y)$ with exact error $\varepsilon$, giving $R_\varepsilon^{\mathrm{pub},A\to B}(F) \le 2^{R_\varepsilon^{\mathrm{pub},B\to A}(F)}$.
  3. Sending $x \in [m]$ directly gives $R_\varepsilon^{\mathrm{pub},A\to B}(F) \le \lceil \log_2(m+1) \rceil$. $\square$

*Open remark:* In the maximal regime $m < n$ ($\#\mathrm{row}(H) = m+1$), it remains an intriguing open question whether $R_\varepsilon^{\mathrm{pub},A\to B}(F) = \omega(R_\varepsilon^{\mathrm{pub},B\to A}(F))$ is possible, or whether Hankel structure forces $R_\varepsilon^{\mathrm{pub},A\to B}(F) \le O(R_\varepsilon^{\mathrm{pub},B\to A}(F))$ (note that our Block-of-Index Hankel matrix separates $\mathrm{VC}(H^T)$ from $\mathrm{VC}(H)$ exponentially, yet its block boundaries embed $\mathrm{GT}_m$ so $R_\varepsilon^{\mathrm{pub},B\to A}(H) = \Theta(k)$).

---

## 5. Verification and References

All finite algebraic identities, recurrence closure bounds, Kushilevitz $E_0$ properties, exact CRT-AND rank computations, small-scale $\mathrm{TPC}_{r,K}$ protocol simulations, Block-of-Index VC-dimension separations, and exact rational primal/dual LP certificates for Theorem 3(3) are independently verified in pure-stdlib exact arithmetic (zero `float`, zero `complex`, zero `ast.Div`, zero `ast.Pow`, zero `pow()`, zero `random`) in `verify.py`.

### References
- **[AJL03/05]** J. Arpe, A. Jakoby, M. Liśkiewicz, *"One-Way Communication Complexity of Symmetric Boolean Functions"*, ECCC `TR03-083` (2003); *RAIRO – Theor. Inform. Appl.* **39**(4):687–706 (2005).
- **[DHRS97]** P. Ďuriš, J. Hromkovič, J. D. P. Rolim, G. Schnitger, *"Las Vegas Versus Determinism for One-Way Communication Complexity, Finite Automata, and Polynomial-Time Computations"*, STACS 1997 / ECCC `TR97-029`.
- **[Kla00]** H. Klauck, *"On Quantum and Probabilistic Communication: Las Vegas and One-Way Protocols"*, STOC 2000, pp. 644–651.
- **[KN97]** E. Kushilevitz, N. Nisan, *Communication Complexity*, Cambridge University Press (1997).
- **[KNR99]** I. Kremer, N. Nisan, D. Ron, *"On Randomized One-Round Communication Complexity"*, *Comput. Complexity* **8**(1):21–49 (1999).
- **[Mar89]** A. A. Markov, *"On a question of D. I. Mendeleev"*, *Zap. Imp. Akad. Nauk* **62** (1889), 1–24.
- **[Mid04]** G. Midrijānis, *"Exact Quantum Query Complexity for Total Boolean Functions"*, `arXiv:quant-ph/0403168` (2004).
- **[Nay99]** A. Nayak, *"Optimal Lower Bounds for Quantum Automata and Random Access Codes"*, FOCS 1999, pp. 369–376.
- **[NS94]** N. Nisan, M. Szegedy, *"On the Degree of Boolean Functions as Real Polynomials"*, *Comput. Complexity* **4**(4):301–313 (1994).
- **[NW95]** N. Nisan, A. Wigderson, *"On Rank vs. Communication Complexity"*, *Combinatorica* **15**(4):557–565 (1995).
- **[RS62]** J. B. Rosser, L. Schoenfeld, *"Approximate Formulas for Some Functions of Prime Numbers"*, *Illinois J. Math.* **6**(1):64–94 (1962).
