# Proof: Relativized Exponential Separation $(\mathrm{MQ}^2)^A \not\subseteq \mathrm{BQP}^A$ and One-Way Permutation Obstruction

**Target:** Tereza Tušarová, *"A New Sibling of BQP"*, `arXiv:cs/0507057v1` (2005) / *Unconventional Computation (UC 2005)*, LNCS, pp. 206–213, Springer, `doi:10.1007/11560319_19` (Question on the relation between $\mathrm{MQ}^2$ and $\mathrm{BQP}$).

---

## 1. Exact Definitions and Permutation-Inversion Gadget in $\mathrm{MQ}^2$

Following Tušarová (`notation.tex L9–14`, `class_mq2.tex L10–20`, `algorithms.tex L1–16`):
- A family of real matrices $T = \{T_M\}_{M=1}^\infty$ ($T_M \in \mathbb{R}^{M \times M}$) is **poly-computable** (relative to a fixed oracle $A \subseteq \{0,1\}^*$) iff $f^A(i, j, M) = \langle j | T_M^A | i \rangle$ is computable in deterministic time polynomial in the binary lengths $|i| + |j| + |M|$ with oracle $A$.
- A language $L$ is in $\mathrm{MQ}^2$ (resp. $(\mathrm{MQ}^2)^A$) iff there exist a poly-computable matrix family $T$ (unitary for the given fixed oracle $A$), a poly-computable unit-vector family $I(x)$ (matching the ambient dimension $M = M(|x|)$), and a polynomial-time (resp. $\mathrm{P}^A$) acceptance predicate $a(x, c) \in \{0,1\}$ such that
  *(Relativization-model note: Under `cs/0507057`'s fixed-oracle $\mathrm{FP}^A$ relativization—or universally across permutation oracles $\pi$—$T^A$ is unitary; by contrast, `cs/0409051` `Def. 5.8`'s stricter condition requiring $T^O$ to remain unitary across arbitrary non-bijective Boolean oracles $O$ is not satisfied by $T_{2^{m+1}}^O$ when $O$ encodes a non-bijective map and is not claimed here.)*
  $$x \in L \implies \sum_{c : a(x, c) = 1} \left|\langle c | (T_M)^2 | I(x) \rangle\right|^2 \ge \frac{2}{3}, \qquad x \notin L \implies \sum_{c : a(x, c) = 1} \left|\langle c | (T_M)^2 | I(x) \rangle\right|^2 \le \frac{1}{3}.$$

### Lemma 1 (Two-Block Permutation-Transpose Gadget)
Let $m \ge 1$, $N = 2^m$, and let $\pi : \{0,1\}^m \to \{0,1\}^m$ be any bijection. Define the $2^{m+1} \times 2^{m+1}$ matrix $T_{2^{m+1}}(\pi)$ indexed by pairs $(b, u) \in \{0,1\} \times \{0,1\}^m$ (identifying $(b, u)$ with the $(m+1)$-bit integer $b \cdot 2^m + u$) by
$$T_{2^{m+1}}(\pi) := \begin{pmatrix} 0 & P_\pi^T \\ I_{2^m} & 0 \end{pmatrix}, \qquad\text{i.e.,}\qquad \langle (b_2, v) | T_{2^{m+1}}(\pi) | (b_1, u) \rangle = \begin{cases} 1 & \text{if } b_1 = 0,\, b_2 = 1,\, u = v,\\ 1 & \text{if } b_1 = 1,\, b_2 = 0,\, \pi(v) = u,\\ 0 & \text{otherwise.} \end{cases}$$
Then:
1. **Unitarity:** $T_{2^{m+1}}(\pi)$ is a real permutation matrix (every row and every column has a single $1$ and all other entries $0$, since $\pi$ is a bijection), hence orthogonal/unitary: $T_{2^{m+1}}(\pi)^T T_{2^{m+1}}(\pi) = I_{2^{m+1}}$.
2. **Forward-only entry complexity:** Evaluating any entry $\langle (b_2, v) | T_{2^{m+1}}(\pi) | (b_1, u) \rangle$ requires at most **one** forward evaluation of $\pi(v)$ (never $\pi^{-1}$).
3. **Exact inverse retrieval in $T^2$:** For every $y \in \{0,1\}^m$,
   $$T_{2^{m+1}}(\pi)^2 = \begin{pmatrix} P_\pi^T & 0 \\ 0 & P_\pi^T \end{pmatrix} \implies T_{2^{m+1}}(\pi)^2 |0, y\rangle = |0, \pi^{-1}(y)\rangle.$$
   With $a(x, (b, w)) := \mathbf{1}[b = 0 \text{ and } w_1 = 1]$ (where $w_1$ denotes the first bit of $w \in \{0,1\}^m$),
   $$\sum_{c : a(x, c) = 1} \left|\langle c | T_{2^{m+1}}(\pi)^2 | 0, y \rangle\right|^2 = \begin{cases} 1 & \text{if } \pi^{-1}(y)_1 = 1,\\ 0 & \text{if } \pi^{-1}(y)_1 = 0. \end{cases}$$

*Proof.* Immediate from $(P_\pi)_{u, v} = \mathbf{1}[\pi(v) = u]$, $(P_\pi^T)_{v, u} = (P_\pi)_{u, v}$, and $P_\pi^T |u\rangle = \sum_v \mathbf{1}[\pi(v) = u] |v\rangle = |\pi^{-1}(u)\rangle$. Squaring the $2\times 2$ anti-diagonal block matrix yields $\mathrm{diag}(P_\pi^T, P_\pi^T)$, so $|0, y\rangle \mapsto |1, y\rangle \mapsto |0, \pi^{-1}(y)\rangle$. $\square$

### Theorem 1 (Unrelativized Conditional Obstruction: One-Way Permutations)
Let $h = \{h_m : \{0,1\}^m \to \{0,1\}^m\}_{m \ge 1}$ be any polynomial-time computable family of bijections. Then the inverse-bit language
$$L_h := \{ y \in \{0,1\}^* : |y| \ge 1 \text{ and } h_{|y|}^{-1}(y)_1 = 1 \}$$
belongs to $\mathrm{MQ}^2$ (with exact acceptance probability $1$ vs $0$). Consequently, if $\mathrm{MQ}^2 \subseteq \mathrm{BQP}$, then every polynomial-time bijection family has its inverse bit computable in $\mathrm{BQP}$ (hence no worst-case quantum-hard one-way permutations exist).

*Proof.* Define $T_M := T_{2^{m+1}}(h_m)$ when $M = 2^{m+1}$ ($m \ge 1$) and $T_M := I_M$ otherwise; notice testing $M = 2^{m+1}$ and evaluating $\langle j | T_M | i \rangle$ via Lemma 1 runs in time $\mathrm{poly}(|i| + |j| + |M|) = \mathrm{poly}(m)$. On input $y \in \{0,1\}^m$ ($m \ge 1$; map $\varepsilon \mapsto |0\rangle$ with $a(\varepsilon, c)=0$), set $I(y) := |0, y\rangle$ and $a(y, (b, w)) := \mathbf{1}[b = 0 \text{ and } w_1 = 1]$. Both $I$ and $a$ are polynomial-time computable, and Lemma 1 gives acceptance probability $1$ iff $y \in L_h$ and $0$ otherwise. $\square$

---

## 2. Self-Contained Weighted Adversary Lower Bound for Relativized Permutation Inversion

Fix $m \ge 2$ and $N = 2^m$. Consider an oracle encoding any family of bijections $\{\pi_r \in S_{2^r}\}_{r \ge 1}$ as a Boolean oracle $A \subseteq \{0,1\}^*$: for each $r \ge 1$, $v \in \{0,1\}^r$, and $j \in \{1, \dots, r\}$, the prefix-free query string
$$q(r, v, j) := 0^r \| 1 \| v \| 0^{j-1} \| 1$$
(length $2r + 1 + j \in [2r+2, 3r+1]$; leading run of zeros uniquely determines $r$, the next $r$ bits give $v$, and the trailing `0^{j-1}1` gives $j$) has $A(q(r, v, j)) := \pi_r(v)_j \in \{0, 1\}$, while all other strings answer $0$.

Fix all $\pi_r$ for $r \neq m$, and let $\pi = \pi_m$ vary over $S_N$. Partition $S_N$ into
$$X := \{ \pi \in S_N : \pi^{-1}(0^m)_1 = 0 \}, \qquad Y := \{ \pi \in S_N : \pi^{-1}(0^m)_1 = 1 \},$$
so $|X| = |Y| = N!/2$. Define the symmetric bipartite relation $R \subseteq X \times Y$ by
$$(\pi, \pi') \in R \iff \pi' = \pi \circ (\pi^{-1}(0^m),\; z) \quad\text{for some } z \in \{0,1\}^m \text{ with } z_1 = 1,$$
and let $\Gamma \in \{0,1\}^{X \times Y}$ be its indicator matrix. Notice $(\pi', \pi)$ pairs uniquely via $w := \pi^{-1}(0^m)$ ($w_1 = 0$), so every $\pi \in X$ has exact degree $N/2$ in $\Gamma$ and every $\pi' \in Y$ has exact degree $N/2$ in $\Gamma$.

### Lemma 2 (Weighted Adversary Bound)
Let $Q^A$ be any quantum query algorithm (on fixed input $1^m$) making at most $T$ Boolean queries to $A$, with acceptance probability $p_\pi := \Pr[Q^{A(\pi)}(1^m) = 1]$. If $p_\pi \le 1/3$ for all $\pi \in X$ and $p_{\pi'} \ge 2/3$ for all $\pi' \in Y$, then
$$T \ge \frac{3 - 2\sqrt{2}}{12\sqrt{2}} \sqrt{N} > \frac{1}{100} \cdot 2^{m/2}.$$

*Proof.* Set $u_\pi := 1/\sqrt{|X|}$ ($\pi \in X$) and $v_{\pi'} := 1/\sqrt{|Y|}$ ($\pi' \in Y$), so $\|u\|_2 = \|v\|_2 = 1$. Let $|\psi_t^\pi\rangle$ be the normalized state of $Q^{A(\pi)}(1^m)$ immediately before the $(t+1)$-th query ($t = 0, \dots, T-1$), and $|\psi_T^\pi\rangle$ the final state before measurement. Define the progress measure
$$W_t := \sum_{\pi \in X,\, \pi' \in Y} u_\pi \Gamma_{\pi, \pi'} v_{\pi'} \langle \psi_t^\pi | \psi_t^{\pi'} \rangle.$$

1. **Initial value:** Since $|\psi_0^\pi\rangle = |\psi_0^{\pi'}\rangle$ is independent of $\pi$, $\langle \psi_0^\pi | \psi_0^{\pi'} \rangle = 1$. Because $\Gamma$ is $(N/2)$-regular on both sides and $|X|=|Y|$,
   $$W_0 = \frac{1}{|X|} \sum_{(\pi,\pi')\in R} 1 = \frac{|X| \cdot (N/2)}{|X|} = \frac{N}{2}.$$

2. **Final value:** Let $\Pi_1$ project onto accepting states and $\Pi_0 = I - \Pi_1$, with $p_\pi = \|\Pi_1 |\psi_T^\pi\rangle\|^2 \le 1/3$ and $p_{\pi'} = \|\Pi_1 |\psi_T^{\pi'}\rangle\|^2 \ge 2/3$. By Cauchy–Schwarz,
   $$|\langle \psi_T^\pi | \psi_T^{\pi'} \rangle| \le \sqrt{(1 - p_\pi)(1 - p_{\pi'})} + \sqrt{p_\pi p_{\pi'}}.$$
   Note $1 - (\sqrt{(1-p)(1-q)} + \sqrt{pq})^2 = (\sqrt{q(1-p)} - \sqrt{p(1-q)})^2$. On $p \in [0, 1/3]$ and $q \in [2/3, 1]$, we have $q(1-p) > p(1-q)$; the difference $\sqrt{q(1-p)} - \sqrt{p(1-q)}$ is decreasing in $p$ and increasing in $q$, hence minimized at $(p, q) = (1/3, 2/3)$, where its square is $(2/3 - 1/3)^2 = 1/9$. Thus $|\langle \psi_T^\pi | \psi_T^{\pi'} \rangle| \le \sqrt{8/9} = 2\sqrt{2}/3$, giving
   $$|W_T| \le \frac{2\sqrt{2}}{3} \cdot \frac{N}{2}.$$

3. **Single-step change:** Before query $t+1$, decompose $|\psi_t^\pi\rangle$ according to whether the query register addresses $q(m, i, j)$ for some $i \in \{0,1\}^m$ and $j \in \{1..m\}$ (input $i$ of $\pi_m$) or any fixed query string $\bot$ (including $r \neq m$):
   $$|\psi_t^\pi\rangle = |\bot\rangle |\tilde{\phi}_{t,\bot}^\pi\rangle + \sum_{i \in \{0,1\}^m} |i\rangle |\tilde{\phi}_{t,i}^\pi\rangle, \qquad \||\tilde{\phi}_{t,\bot}^\pi\rangle\|^2 + \sum_{i \in \{0,1\}^m} \||\tilde{\phi}_{t,i}^\pi\rangle\|^2 = 1.$$
   The query unitary $O_\pi$ acts identically for $\pi$ and $\pi'$ on $|\tilde{\phi}_{t,\bot}\rangle$ and on every $i$ where $\pi(i) = \pi'(i)$, while non-query unitaries preserve inner products. Hence
   $$\left|\langle \psi_t^\pi | \psi_t^{\pi'} \rangle - \langle \psi_{t+1}^\pi | \psi_{t+1}^{\pi'} \rangle\right| \le 2 \sum_{i : \pi(i) \neq \pi'(i)} \||\tilde{\phi}_{t,i}^\pi\rangle\| \, \||\tilde{\phi}_{t,i}^{\pi'}\rangle\|.$$
   Define nonnegative vectors $\alpha_i \in \mathbb{R}_{\ge 0}^X$, $\beta_i \in \mathbb{R}_{\ge 0}^Y$ by $(\alpha_i)_\pi := u_\pi \||\tilde{\phi}_{t,i}^\pi\rangle\|$, $(\beta_i)_{\pi'} := v_{\pi'} \||\tilde{\phi}_{t,i}^{\pi'}\rangle\|$, and the masked matrix $(\Gamma_i)_{\pi, \pi'} := \Gamma_{\pi, \pi'} \cdot \mathbf{1}[\pi(i) \neq \pi'(i)]$. Notice $\sum_i \|\alpha_i\|_2^2 \le \sum_\pi u_\pi^2 \cdot 1 = 1$ and similarly $\sum_i \|\beta_i\|_2^2 \le 1$.

   For $(\pi, \pi') \in R$ with $\pi' = \pi \circ (x_0\; x_1)$ ($x_0 = \pi^{-1}(0^m)$, $x_1 = (\pi')^{-1}(0^m)$), $\pi(i) \neq \pi'(i)$ holds iff $i = x_0$ or $i = x_1$ (mutually exclusive since $x_0 \in \{w : w_1 = 0\}$ and $x_1 \in \{z : z_1 = 1\}$). Split $\Gamma_i = A_i + B_i$ accordingly:
   - $(A_i)_{\pi,\pi'} = 1$ iff $(\pi,\pi')\in R$ and $\pi(i) = 0^m$: each row $\pi$ has sum $\le N/2$, and each column $\pi'$ has sum $\le 1$ (uniquely $\pi = \pi' \circ ((\pi')^{-1}(0^m)\; i)$ when $i_1 = 0$, else $0$).
   - $(B_i)_{\pi,\pi'} = 1$ iff $(\pi,\pi')\in R$ and $\pi'(i) = 0^m$: symmetrically each row has sum $\le 1$ and each column has sum $\le N/2$.
   By Schur's Cauchy–Schwarz bound ($\alpha^T M \beta \le \sqrt{(\max_x \sum_y M_{xy})(\max_y \sum_x M_{xy})} \|\alpha\|_2 \|\beta\|_2$, proved from $\sum_{xy} M_{xy} \alpha_x \beta_y \le \sqrt{\sum_{xy} M_{xy}\alpha_x^2}\sqrt{\sum_{xy} M_{xy}\beta_y^2}$), both $\alpha_i^T A_i \beta_i$ and $\alpha_i^T B_i \beta_i$ are at most $\sqrt{N/2}\,\|\alpha_i\|_2 \|\beta_i\|_2$, so $\alpha_i^T \Gamma_i \beta_i \le \sqrt{2N}\,\|\alpha_i\|_2 \|\beta_i\|_2$. Summing over $i$ and applying Cauchy–Schwarz yields
   $$|W_t - W_{t+1}| \le 2 \sqrt{2N} \sum_{i \in \{0,1\}^m} \|\alpha_i\|_2 \|\beta_i\|_2 \le 2\sqrt{2N} \sqrt{\sum_i \|\alpha_i\|_2^2}\sqrt{\sum_i \|\beta_i\|_2^2} \le 2\sqrt{2N}.$$

4. **Conclusion:**
   $$\left(1 - \frac{2\sqrt{2}}{3}\right) \frac{N}{2} \le W_0 - |W_T| \le \sum_{t=0}^{T-1} |W_t - W_{t+1}| \le 2 T \sqrt{2N} \implies T \ge \frac{3 - 2\sqrt{2}}{12\sqrt{2}}\sqrt{N}.$$
   Since $(300\sqrt{2})^2 = 180000 > 179776 = 424^2 \implies 300\sqrt{2} > 424 \implies \frac{3 - 2\sqrt{2}}{12\sqrt{2}} = \frac{3\sqrt{2}-4}{24} > \frac{1}{100}$, we get $T > \frac{1}{100} \cdot 2^{m/2}$. $\square$

---

## 3. Diagonalization: Existence of Oracle $A$ with $(\mathrm{MQ}^2)^A \not\subseteq \mathrm{BQP}^A$

### Theorem 2 (Relativized Exponential Separation)
There exists a Boolean oracle $A \subseteq \{0,1\}^*$ such that $(\mathrm{MQ}^2)^A \not\subseteq \mathrm{BQP}^A$.

*Proof.* Fix a standard universal finite quantum gate set (e.g., $\{\mathrm{CNOT}, H, T\}$) so that all polynomial-time oracle quantum Turing machines (or uniform circuit families) form a countable enumeration $M_1, M_2, \dots$, where $M_k^A$ on any input of length $m$ runs in time (hence makes queries at most) $T_k(m) := m^k + k$. We build $A$ encoding a sequence of permutations $\{\pi_m \in S_{2^m}\}_{m \ge 1}$ in stages:
- Initialize $m_0 := 0$, $T_0(0) := 0$.
- At stage $k \ge 1$, pick $m_k := \max(3 m_{k-1} + 2,\, T_{k-1}(m_{k-1}) + 1,\, 32 k^2 + 1)$.
  - For every $m$ strictly between $m_{k-1}$ and $m_k$, set $\pi_m := \mathrm{id}_{2^m}$.
  - Temporarily fix $\pi_m := \mathrm{id}_{2^m}$ for all $m \in (m_k, T_k(m_k)]$. Because $m_k > T_{k-1}(m_{k-1})$ and $q(m_k, v, j)$ has length $\ge 2m_k + 2$, no earlier machine $M_j$ ($j < k$) on input $1^{m_j}$ ever queried any string belonging to $\pi_{m_k}$; meanwhile, $M_k^A(1^{m_k})$ cannot query any string of length $> T_k(m_k)$.
  - Check $m_k > 32 k^2$: for $m > 32 k^2$, $2^{m/2}/(m^k + k)$ is increasing (its log-derivative is $\frac{\ln 2}{2} - \frac{k m^{k-1}}{m^k + k} > \frac{\ln 2}{2} - \frac{k}{m} > 0$), and at $m = 32 k^2$ we have $32 + 1 < 655 < 2^{16}/100$ for $k=1$, while for $k \ge 2$, $\log_2(100(m^k + k)) \le 8 + k\log_2(32k^2) \le 8 + 5k + 2k^2 < 16k^2 = m/2$. Thus $T_k(m_k) < \frac{1}{100} 2^{m_k/2}$.
  - By Lemma 2, $M_k^A(1^{m_k})$ cannot satisfy both $p_\pi \le 1/3$ for all $\pi \in X$ and $p_{\pi'} \ge 2/3$ for all $\pi' \in Y$. Pick a witness $\pi_{m_k} \in S_{2^{m_k}}$ on which $M_k^A(1^{m_k})$ violates the $\mathrm{BQP}$ threshold for $\pi_{m_k}^{-1}(0^{m_k})_1$.

Define the oracle language
$$L^A := \{ 1^m : m \ge 1 \text{ and } \pi_m^{-1}(0^m)_1 = 1 \}.$$
1. **$L^A \notin \mathrm{BQP}^A$:** By construction, every $M_k^A$ fails on input $1^{m_k}$ (and no later stage modifies any query of length $\le T_k(m_k)$ since $m_{k+1} > T_k(m_k)$).
2. **$L^A \in (\mathrm{MQ}^2)^A$:** Define $T_M^A := T_{2^{m+1}}(\pi_m)$ when $M = 2^{m+1}$ ($m \ge 1$) and $I_M$ otherwise; on $x \in \{0,1\}^m$ ($m \ge 1$), set $I(x) := |0, 0^m\rangle$ and $a(x, (b, w)) := \mathbf{1}[x = 1^m,\, b = 0,\, w_1 = 1]$ (for $x = \varepsilon$, $I(\varepsilon)=|0\rangle, a=0$). Each entry of $T_{2^{m+1}}^A$ is computed in $\mathrm{poly}(m)$ time with at most $m$ queries $q(m, v, 1..m)$ to $A$. By Lemma 1, acceptance probability is $0$ whenever $x \neq 1^m$, and equals $\pi_m^{-1}(0^m)_1 \in \{0, 1\}$ when $x = 1^m$. $\square$

---

## 4. Scope & Exact Computational Verification

- **Scope:** Resolves Tušarová's open relation between $\mathrm{MQ}^2$ and $\mathrm{BQP}$ (`cs/0507057`) in the relativized $(\mathrm{MQ}^2)^A \not\subseteq \mathrm{BQP}^A$ direction (under `cs/0507057`'s fixed-oracle $\mathrm{FP}^A$ relativization / across permutation oracles $\pi$; `cs/0409051` `Def. 5.8` total-Boolean-oracle unitarity is not claimed) and establishes the unrelativized one-way-permutation implication (Theorem 1). Unconditional unrelativized $\mathrm{MQ}^2 \neq \mathrm{BQP}$ would separate $\mathrm{BPP}$ from $\mathrm{PSPACE}$; the reverse oracle inclusion $\mathrm{BQP}^B \not\subseteq (\mathrm{MQ}^2)^B$ remains open and outside scope.
- **Verification (`verify.py`):** Exact integer/rational pure-stdlib script verifies orthogonality and $1$-vs-$0$ acceptance of $T_{2^{m+1}}(\pi)$ across $m \in \{2, 3, 4\}$ (`N \in \{8, 16, 32\}`), exhaustive $N=4$ ($24$ permutations, $12 \times 12$ $\Gamma$ and $\Gamma_i = A_i + B_i$ exact Schur/spectral norm $\le \sqrt{2N}$ via integer Gram PSD minors) and $N=6$ ($720$ permutations, $360 \times 360$ degree bounds), exact monotonicity/threshold integers (`180000 > 179776` and $100(m^k+k) < 2^{m/2}$ for $k=1..50$), exact `Lemma 2` single-step drop $|W_0 - W_1| \le 2\sqrt{2N}$ on $N=4$ (including verification of the 1-Boolean-query $3/10$-error circuit on $S_4$ alongside the $N=2^{14}$ threshold forcing $T \ge 2$), and a 2-block $\mathrm{BPP} \subseteq \mathrm{MQ}^2$ sanity check.
