# Proof: Polynomial Speedups for Few-Distinct-Transition Viterbi Path, Approximate General-Weight Viterbi, and Dense All-$k$ Mismatch Graph Pattern Matching

## 1. Main Theorems & Primary Sources

We establish truly polynomial speedups over the classical $O(n^2 \ell)$ dynamic programming barrier for three closely connected problems in fine-grained complexity and pattern matching:

1. **Few-Distinct-Transition Viterbi Path with Completely Arbitrary Real Emissions** (Viterbi [Vit67]; Backurs & Tzamos [BT17, *ICML 2017*, `arXiv:1607.04229v2`, Definition 2 (`preliminaries.tex` L18–22) & Theorem 3 (`introduction.tex` L52–55)]):
   - Given an $n$-state transition weight matrix $A \in (\mathbb{R} \cup \{+\infty\})^{n \times n}$ whose **finite** entries take at most $W \ge 1$ distinct real values, an **arbitrary** real emission matrix $B \in (\mathbb{R} \cup \{+\infty\})^{n \times \sigma}$, an arbitrary initial cost vector $\pi_0 \in (\mathbb{R} \cup \{+\infty\})^n$, and an observation sequence $S = (s_1, \dots, s_\ell) \in [\sigma]^\ell$, compute the exact minimum path cost
     $$\mathrm{OPT} \;:=\; \min_{u_0, u_1, \dots, u_\ell \in [n]} \left( \pi_0(u_0) + \sum_{i=1}^\ell \bigl(A(u_{i-1}, u_i) + B(u_i, s_i)\bigr) \right)$$
     and an optimal state sequence $(u_0, u_1, \dots, u_\ell)$ (setting $\pi_0(1) = 0$ and $\pi_0(u) = +\infty$ for $u \ne 1$ recovers the fixed-start $u_0 = 1$ definition of [BT17, Def. 2]).
   - While general-weight Viterbi requires $\Omega(n^2 \ell)^{1-o(1)}$ time under the APSP and Min-Weight $k$-Clique hypotheses [BT17, Theorems 1–2], Backurs & Tzamos [BT17, Theorem 3 & Theorem 5] gave a subpolynomial $n^2 \ell / 2^{\Omega(\sqrt{\log n})}$ whp speedup when $A$ has fewer than $2^{\varepsilon \sqrt{\log n}}$ distinct transition values and $\ell = 2^{\omega(\sqrt{\log n})}$ (with completely arbitrary real $B$).
2. **Approximating General Non-Negative-Weight Viterbi Path** (Bringmann, Grønlund, Künnemann & Larsen [BGKL24, *ITCS 2024* / *TheoretiCS* 3:22, `arXiv:2311.10204`, §1.1 L221 & §9 L923]):
   - [BGKL24] identified *"approximating the Viterbi path in time $O((m\ell)^{1-\epsilon})$"* as a principal downstream barrier blocked by the NFA Acceptance Hypothesis (recently refuted by Ce Jin [Jin26, `arXiv:2612.28350`] for Boolean NFA acceptance).
3. **Exact All-$k$ Mismatch (Minimum Hamming Distance) Pattern Matching on Dense Labeled Graphs** (Amir, Lewenstein & Lewenstein [ALL00]; Navarro [Nav00]; Equi, Mäkinen, Tomescu & Grossi [EMTG23]; [BGKL24, §1.1 L207 & §9 L924]):
   - Given a directed graph $G = (V, E)$ on $n$ vertices with node labels $\mathrm{lab} : V \to \Sigma$ (or edge labels / multi-labeled transitions $\delta \subseteq V \times \Sigma \times V$) and a pattern $P = (p_1, \dots, p_\ell) \in \Sigma^\ell$, compute the exact minimum Hamming distance between $P$ and any length-$\ell$ walk in $G$ (together with an optimal walk).

### Notation & Fast Matrix Multiplication Hypothesis

Throughout, let $\lambda := \min\{n, \ell\}$, and let $\tilde{O}(f)$ hide $\mathrm{polylog}(n\ell)$ factors (never $\mathrm{polylog}(1/\xi)$ or $\mathrm{polylog}(M/m)$). Write $\mathrm{MM}(N_1, N_2, N_3)$ for the time to multiply an $N_1 \times N_2$ Boolean matrix by an $N_2 \times N_3$ Boolean matrix on the standard $O(\log(N_1 N_2 N_3))$-bit word RAM. Assume there is a constant $\gamma \in (0, 1]$ such that
$$\mathrm{MM}(N, N, N) \;=\; O\!\left(N^{3 - \gamma}\right). \tag{1}$$
By peer-reviewed matrix multiplication bounds, (1) holds unconditionally with:
- $\gamma_{\mathrm{Str}} := \frac{19}{100} = 0.19$ via Strassen's algorithm [Str69] (since $\omega \le \log_2 7$ and $7^{100} < 2^{281}$, so $\log_2 7 < 2.81 = 3 - 0.19$);
- $\gamma_{\mathrm{WXXZ}} := \frac{6284}{10000} = 0.6284$ via Williams, Xu, Xu & Zhou [WXXZ24, *SODA 2024*, `arXiv:2307.07970`, Abstract & Table 1], which proves $\omega \le 2.371552 < 2.3716 = 3 - 0.6284$ (strictly absorbing the $+o(1)$ in $N^{\omega + o(1)}$).

Define the closed-form saving exponent
$$\varepsilon_0(\gamma) \;:=\; \frac{\gamma^2}{4(2 + \gamma)} \;>\; 0, \qquad\text{and for } \delta \ge 0,\qquad \varepsilon^*(\gamma, \delta) \;:=\; \frac{\gamma^2 - (8 + 2\gamma)\delta}{4(2 + \gamma)}.$$
Concretely:
- With [WXXZ24] ($\gamma = 6284/10000$): $\varepsilon_0 = \frac{2468041}{65710000} > 0.03755$, and $\varepsilon^*(\gamma, \delta) > 0$ for all $\delta \le \frac{426}{10000} = 0.0426$ (exact threshold $\frac{\gamma^2}{8 + 2\gamma} > 0.042659$).
- With [Str69] ($\gamma = 19/100$): $\varepsilon_0 = \frac{361}{87600} > 0.00412$, and $\varepsilon^*(\gamma, \delta) > 0$ for all $\delta \le \frac{4}{1000} = 0.004$.

### Computational Models
- **Theorem 1** runs in the **comparison-addition real-RAM model** on input weights $A, B, \pi_0$ (using only $+, \le$ on real weights; zero bit-manipulation, rounding, or logarithms on weights) augmented with standard $O(\log(n\ell))$-bit word-RAM operations on indices, counters, and Boolean matrices. Replacing $(+, \min, +\infty)$ by $(\times, \max, 0)$ yields the identical algorithm directly in the **multiplicative-probability real-RAM model** on $[0, 1]$ with zero logarithms.
- **Theorem 2** runs in the standard **real-RAM model** (additionally multiplying/dividing real weights by $1 + \xi/2$ and $2\ell$ to construct the geometric rounding grid).
- **Theorem 3** runs in the standard $O(\log(n\ell|\Sigma|))$-bit **word-RAM model**.

---

### Theorem 1 (Few-Distinct-Transition Viterbi Path with Arbitrary Real Emissions)
Assume (1) with constant $\gamma \in (0, 1]$. Given $A \in (\mathbb{R} \cup \{+\infty\})^{n \times n}$ whose finite entries take at most $W \ge 1$ distinct real values, **completely arbitrary** $B \in (\mathbb{R} \cup \{+\infty\})^{n \times \sigma}$ and $\pi_0 \in (\mathbb{R} \cup \{+\infty\})^n$, and $S = (s_1, \dots, s_\ell) \in [\sigma]^\ell$, there is a **Las Vegas (zero-error)** randomized algorithm that outputs the exact optimal Viterbi cost $\mathrm{OPT}$ and an optimal path $(u_0, \dots, u_\ell)$ in worst-case time $O(n^2 \ell)$, and with probability at least $1 - (n\ell)^{-2}$ (and in expectation) in time
$$\tilde{O}\!\left(W \cdot \frac{n^2 \ell}{\min\{n, \ell\}^{\varepsilon_0(\gamma)}}\right), \qquad \varepsilon_0(\gamma) = \frac{\gamma^2}{4(2 + \gamma)}.$$
Moreover:
1. **(Adaptive $W$-exponent):** When $W \le \lambda^\delta$ with $0 \le \delta < \frac{\gamma^2}{8 + 2\gamma}$, tuning the internal parameters to $\delta$ yields high-probability and expected time $\tilde{O}\!\bigl(n^2 \ell / \lambda^{\varepsilon^*(\gamma, \delta)}\bigr)$ (improving the $W$-dependence from $W^1$ to $W^{(4+\gamma)/(2(2+\gamma))}$). In particular, for **every** $(n, \ell)$ with $\ell = 2^{\omega(\sqrt{\log n})}$ and $W < 2^{c\sqrt{\log n}}$ (the full regime of [BT17, Theorems 3 & 5]), we have $W = \lambda^{o(1)}$, strictly improving [BT17]'s $2^{\Omega(\sqrt{\log n})}$ speedup to $\lambda^{\varepsilon_0(\gamma) - o(1)} = 2^{\omega(\sqrt{\log n})}$ across the entire $\ell = 2^{\omega(\sqrt{\log n})}$ regime of [BT17, Theorem 5], and improving it from subpolynomial $2^{\Omega(\sqrt{\log n})}$ to a truly polynomial speedup $n^{\Omega(1)}$ across the entire $\ell = n^{\Theta(1)}$ regime of [BT17, Theorem 3] — while extending to polynomially many distinct transition weights $W \le \lambda^{0.0426}$ under [WXXZ24].
2. **(Multiplicative HMMs without logarithms):** Replacing $(\mathbb{R} \cup \{+\infty\}, \min, +)$ by $([0, 1], \max, \times)$ computes $\max_{u_0, \dots, u_\ell} \tilde{\pi}_0(u_0) \prod_{i=1}^\ell \tilde{A}(u_{i-1}, u_i) \tilde{B}(u_i, s_i)$ with the exact same time bounds and zero logarithms.
3. **(Symbol-dependent transition matrices / Weighted NFAs):** If each symbol $a \in \Sigma$ has its own transition matrix $A^{(a)} \in (\mathbb{R} \cup \{+\infty\})^{n \times n}$ whose finite entries take at most $W$ distinct real values (and $B \in (\mathbb{R} \cup \{+\infty\})^{n \times \sigma}$ is arbitrary), the exact same algorithm computes the optimal walk and cost in high-probability and expected time
   $$\tilde{O}\!\left(|\Sigma_{\mathrm{obs}}| \cdot W \cdot \frac{n^2 \ell}{\min\{n, \ell\}^{\varepsilon_0(\gamma)}}\right),$$
   where $\Sigma_{\mathrm{obs}} := \{s_1, \dots, s_\ell\} \subseteq \Sigma$ has size $|\Sigma_{\mathrm{obs}}| \le \min\{|\Sigma|, \ell\}$ (plus input reading time).

---

### Theorem 2 (Strongly-Polynomial $(1 + \xi)$-Multiplicative & Additive Approximation for General Viterbi Path)
Assume (1) with constant $\gamma \in (0, 1]$ and let $\varepsilon_0 := \varepsilon_0(\gamma)$.
1. **Strongly-Polynomial $(1 + \xi)$-Multiplicative Approximation (Zero Aspect-Ratio Dependence):** Given **completely arbitrary** non-negative weights $A \in (\mathbb{R}_{\ge 0} \cup \{+\infty\})^{n \times n}$, $B \in (\mathbb{R}_{\ge 0} \cup \{+\infty\})^{n \times \sigma}$, $\pi_0 \in (\mathbb{R}_{\ge 0} \cup \{+\infty\})^n$, observation sequence $S \in [\sigma]^\ell$, and accuracy parameter $\xi \in (0, 1]$, a Las Vegas algorithm outputs a valid path $\widehat{\pi}$ satisfying $\mathrm{OPT} \le \mathrm{cost}(\widehat{\pi}) \le (1 + \xi)\,\mathrm{OPT}$ (or $+\infty$ iff no finite-cost path exists) in worst-case time $O(n^2 \ell)$, and with probability at least $1 - O\bigl(\frac{\log(n\ell)}{(n\ell)^2}\bigr)$ (and in expectation) in time
   $$\tilde{O}\!\left(\frac{1}{\xi} \cdot \frac{n^2 \ell}{\min\{n, \ell\}^{\varepsilon_0}}\right),$$
   with **zero dependence** on $|\Sigma|$ or the weight aspect ratio $\max/\min$.
2. **Additive $\xi M \ell$-Approximation (Unbounded Arbitrary Real $B$):** Given $A \in ([L, L + M] \cup \{+\infty\})^{n \times n}$ ($L \in \mathbb{R}, M > 0$), **completely arbitrary** $B \in (\mathbb{R} \cup \{+\infty\})^{n \times \sigma}$ and $\pi_0 \in (\mathbb{R} \cup \{+\infty\})^n$, and $\xi \in (0, 1]$, a Las Vegas algorithm outputs a path $\widehat{\pi}$ with $\mathrm{OPT} \le \mathrm{cost}(\widehat{\pi}) \le \mathrm{OPT} + \xi M \ell$ in the same high-probability and expected time $\tilde{O}\!\left(\frac{1}{\xi} \cdot \frac{n^2 \ell}{\min\{n, \ell\}^{\varepsilon_0}}\right)$.

---

### Theorem 3 (Exact All-$k$ Mismatch / Minimum Hamming Distance Pattern Matching on Dense Labeled Graphs)
Assume (1) with constant $\gamma \in (0, 1]$ and let $\varepsilon_0 := \varepsilon_0(\gamma)$.
1. **Node-Labeled Directed Graphs (Zero $|\Sigma|$ Factor):** Given a directed graph $G = (V, E)$ on $n$ vertices with node labels $\mathrm{lab} : V \to \Sigma$ and a pattern $P = (p_1, \dots, p_\ell) \in \Sigma^\ell$, a Las Vegas algorithm computes the exact minimum Hamming distance $\min_{(v_1, \dots, v_\ell)} |\{i \in [\ell] : \mathrm{lab}(v_i) \ne p_i\}|$ over all length-$\ell$ walks $(v_1, \dots, v_\ell)$ in $G$ (and an optimal walk) in worst-case time $O(n^2 \ell)$ and high-probability/expected time
   $$\tilde{O}\!\left(\frac{n^2 \ell}{\min\{n, \ell\}^{\varepsilon_0}}\right).$$
2. **Edge-Labeled & Multi-Labeled Graphs (NFA Hamming Distance):** Given a directed multi-labeled graph $(V, \delta)$ with $\delta \subseteq V \times \Sigma \times V$ on $n$ vertices and a pattern $P = (p_1, \dots, p_\ell) \in \Sigma^\ell$, a Las Vegas algorithm computes the exact minimum Hamming distance between $P$ and any edge-label sequence along a length-$\ell$ walk in $G$ (and an optimal walk) in worst-case time $O(n^2 \ell + |\delta| \log \ell)$ and high-probability/expected time
   $$\tilde{O}\!\left(|\Sigma_{\mathrm{obs}}| \cdot \frac{n^2 \ell}{\min\{n, \ell\}^{\varepsilon_0}}\right) + O(|\delta| \log \ell),$$
   where $\Sigma_{\mathrm{obs}} = \{p_1, \dots, p_\ell\}$ (the input-reading term reduces to $O(|\delta|)$ via direct indexing when $|\Sigma| \le |\delta|$ or randomized hashing).

---

## 2. Preliminary Building Blocks

### Lemma 2.1 (Rectangular Matrix Multiplication Blocking)
Suppose $\mathrm{MM}(N, N, N) = O(N^{3 - \gamma})$ for some $\gamma \in (0, 1]$. Then for all integers $N_1, N_2, N_3 \ge 1$ and every integer $1 \le L \le \min\{N_1, N_2, N_3\}$,
$$\mathrm{MM}(N_1, N_2, N_3) \;=\; O\!\left(\frac{N_1 N_2 N_3}{L^\gamma}\right).$$

*Proof.* Partition the $N_1 \times N_2$ and $N_2 \times N_3$ matrices into grids of $\lceil N_1/L \rceil \times \lceil N_2/L \rceil$ and $\lceil N_2/L \rceil \times \lceil N_3/L \rceil$ blocks of size $L \times L$ (zero-padding partial boundary blocks). Computing the block product performs $\lceil N_1/L \rceil \lceil N_2/L \rceil \lceil N_3/L \rceil$ square $L \times L$ Boolean multiplications and adds the resulting $L \times L$ blocks in $O(L^2)$ each. Since $N_i \ge L$ implies $\lceil N_i/L \rceil \le 2 N_i / L$ for $i \in \{1, 2, 3\}$, the total time is at most $8 \frac{N_1 N_2 N_3}{L^3} \cdot O(L^{3 - \gamma}) = O(N_1 N_2 N_3 / L^\gamma)$. $\square$

---

### Lemma 2.2 (Rectangular Boolean-by-Real $(\min, +)$ Bucket Product)
Let $A_{\mathrm{bool}} \in \{0, 1\}^{n \times n}$ be a Boolean matrix and $M \in (\mathbb{R} \cup \{+\infty\})^{n \times k}$ ($n, k \ge 1$) be an arbitrary real matrix. Define the $n \times k$ matrix $C \in (\mathbb{R} \cup \{+\infty\})^{n \times k}$ by
$$C[u, q] \;:=\; \min_{\substack{v \in [n] \\ A_{\mathrm{bool}}[u, v] = 1}} M[v, q] \qquad (\min \emptyset := +\infty).$$
For any integer bucket parameter $1 \le Q_1 \le n$, $C$ can be computed deterministically in the comparison-addition real-RAM model in time
$$O\!\left(k n \log n \;+\; Q_1 \cdot \mathrm{MM}(n, n, k) \;+\; \frac{n^2 k}{Q_1}\right).$$
*(Note: This is a direct rectangular adaptation of the classic quantile-bucket / dominance-product technique of Matoušek [Mat91] and Duan–Pettie [DP09]; we include its complete proof to keep the reduction self-contained and independent of unrefereed MM exponents.)*

*Proof.* Set $s_1 := \lceil n / Q_1 \rceil \ge 1$.
1. **Column bucketing:** For each column $q \in [k]$, collect all rows $v \in [n]$ with $M[v, q] < +\infty$ and sort them in non-decreasing order of $M[v, q]$ (breaking ties by vertex index): $v_{q, 1}, \dots, v_{q, m_q}$ ($0 \le m_q \le n$). Partition this list into at most $Q_1$ contiguous buckets $S_{q, 1}, \dots, S_{q, Q_1}$ of size at most $s_1$, placing $v_{q, j}$ in bucket $p = \lfloor (j - 1)/s_1 \rfloor + 1 \in \{1, \dots, Q_1\}$ (since $j \le n \le Q_1 s_1$). Time across all $k$ columns: $O(k n \log n)$.
2. **Batched Boolean MM:** For each $p \in \{1, \dots, Q_1\}$, form the $n \times k$ Boolean matrix $I^{(p)}[v, q] := \mathbf{1}[v \in S_{q, p}]$ and compute the Boolean product $P^{(p)} := A_{\mathrm{bool}} \cdot I^{(p)} \in \{0, 1\}^{n \times k}$. Thus $P^{(p)}[u, q] = 1$ iff $u$ has at least one neighbor $v \in S_{q, p}$ with $A_{\mathrm{bool}}[u, v] = 1$. Total time: $O(Q_1 \cdot \mathrm{MM}(n, n, k))$ (which subsumes the $O(Q_1 n k)$ matrix construction cost since $\mathrm{MM}(n, n, k) \ge n k$).
3. **Earliest-bucket scan:** For each $(u, q) \in [n] \times [k]$, find the smallest $p^* \in \{1, \dots, Q_1\}$ such that $P^{(p^*)}[u, q] = 1$. If no such $p^*$ exists, then $u$ has no neighbor $v$ with $A_{\mathrm{bool}}[u, v] = 1$ and $M[v, q] < +\infty$, so set $C[u, q] := +\infty$. Otherwise, scan all $v \in S_{q, p^*}$ and set
   $$C[u, q] \;:=\; \min\bigl\{M[v, q] : v \in S_{q, p^*},\; A_{\mathrm{bool}}[u, v] = 1\bigr\}.$$
   **Correctness (exact even under arbitrary ties):** Let $v_{q, j^*}$ be the earliest index in the sorted finite list of column $q$ with $A_{\mathrm{bool}}[u, v_{q, j^*}] = 1$. Because the list is sorted non-decreasingly, $M[v_{q, j^*}, q] = \min_{v : A_{\mathrm{bool}}[u, v] = 1} M[v, q]$. By minimality of $j^*$, no bucket preceding the bucket of $v_{q, j^*}$ contains any neighbor of $u$, while the bucket of $v_{q, j^*}$ does; hence $v_{q, j^*} \in S_{q, p^*}$ and scanning $S_{q, p^*}$ returns the exact minimum $M[v_{q, j^*}, q]$.
   **Time:** Finding $p^*$ takes $O(Q_1 n k)$ total (subsumed by Step 2), and scanning $S_{q, p^*}$ of size at most $s_1 = \lceil n / Q_1 \rceil \le 2n / Q_1$ takes $O(n^2 k / Q_1)$ total. $\square$

*(Notice that if we multiply $W$ Boolean matrices $A_1, \dots, A_W$ against the same real matrix $M$, Step 1 is performed only **once**, while Steps 2–3 repeat $W$ times, costing $O(k n \log n + W Q_1 \cdot \mathrm{MM}(n, n, k) + W n^2 k / Q_1)$.)*

---

### Lemma 2.3 (Tie-Safe Quantile Slice Partition)
Let $H \in (\mathbb{R} \cup \{+\infty\})^n$ be any vector ($n \ge 1$) and let $1 \le Q_2 \le n$ be an integer, with slice capacity $s_2 := \lceil n / Q_2 \rceil$. In $O(n \log n)$ comparisons, $[n]$ can be partitioned into $m$ non-empty subsets (**slices**) $B_1, B_2, \dots, B_m$ such that:
1. **(Slice count bound):** $1 \le m \le 2 Q_2 - 1$.
2. **(Strict value separation):** Define $\tau^{\max}_q := \max_{v \in B_q} H[v]$ and $\tau^{\min}_q := \min_{v \in B_q} H[v]$ (ordering $+\infty > x$ for all $x \in \mathbb{R}$). Then
   $$\tau^{\max}_1 \ge \tau^{\min}_1 \;>\; \tau^{\max}_2 \ge \tau^{\min}_2 \;>\; \dots \;>\; \tau^{\max}_m \ge \tau^{\min}_m.$$
3. **(Small-or-Constant dichotomy):** Every slice $B_q$ ($1 \le q \le m$) is **either** a **small slice** satisfying $|B_q| \le s_2$, **or** a **heavy tie-slice** satisfying $|B_q| > s_2$ on which $H$ is **constant** ($H[v] = \tau^{\min}_q = \tau^{\max}_q$ for all $v \in B_q$).

*Proof.* Sort $[n]$ in non-increasing order of $H[v]$ (placing $+\infty$ first) in $O(n \log n)$ time, and group equal values into maximal constant tie-classes $V^{(1)}, \dots, V^{(d)}$ with values $y_1 > y_2 > \dots > y_d$ ($\bigsqcup_{r=1}^d V^{(r)} = [n]$). Scan $r = 1, \dots, d$ greedily maintaining a current light block $C$:
- If $|V^{(r)}| > s_2$: flush $C$ as a small slice (if non-empty), reset $C := \emptyset$, and emit $V^{(r)}$ alone as a heavy tie-slice.
- If $|V^{(r)}| \le s_2$: if $C \ne \emptyset$ and $|C| + |V^{(r)}| > s_2$, flush $C$ as a small slice and set $C := V^{(r)}$; otherwise append $V^{(r)}$ to $C$.
After $r = d$, flush $C$ if non-empty.

Properties 2 and 3 hold immediately because no tie-class $V^{(r)}$ is ever split across slices, values strictly decrease from $V^{(r)}$ to $V^{(r+1)}$, and every emitted slice is either a single tie-class of size $> s_2$ or a union of tie-classes of total size $\le s_2$.

For Property 1, let $h \ge 0$ be the number of heavy tie-slices. Removing them leaves at most $h + 1$ maximal contiguous runs of small slices, of lengths $\ell_0, \ell_1, \dots, \ell_h \ge 0$. Within any run, every pair of consecutive small slices $(B_q, B_{q+1})$ satisfies $|B_q| + |B_{q+1}| \ge s_2 + 1$ (otherwise the first tie-class of $B_{q+1}$ would have been appended to $B_q$!). Pairing consecutive small slices inside each run yields $\sum_{j=0}^h \lfloor \ell_j / 2 \rfloor$ disjoint pairs of size $\ge s_2 + 1$, disjoint from the $h$ heavy tie-slices (each of size $\ge s_2 + 1$). Letting $P := h + \sum_{j=0}^h \lfloor \ell_j / 2 \rfloor$, disjointness inside $[n]$ gives
$$P (s_2 + 1) \;\le\; n \;\le\; Q_2 s_2 \;<\; Q_2 (s_2 + 1),$$
since $Q_2 \ge 1$ and $s_2 = \lceil n / Q_2 \rceil \ge n / Q_2$. Thus $P \le Q_2 - 1$. Since $\ell_j \le 2\lfloor \ell_j / 2 \rfloor + 1$ for every $j \in \{0, \dots, h\}$, the total number of slices is
$$m \;=\; h + \sum_{j=0}^h \ell_j \;\le\; h + \sum_{j=0}^h \bigl(2 \lfloor \ell_j / 2 \rfloor + 1\bigr) \;=\; 2P - h + (h + 1) \;=\; 2P + 1 \;\le\; 2 Q_2 - 1. \qquad \square$$

---

## 3. Proof of Theorem 1 (Unified Las Vegas Algorithm)

We prove the general symbol-dependent version (Theorem 1(3)) directly; setting $|\Sigma_{\mathrm{obs}}| = 1$ (a single shared transition matrix $A^{(a)} \equiv A$) immediately yields the main statement of Theorem 1 with zero $|\Sigma|$ factor, and replacing $(\mathbb{R} \cup \{+\infty\}, \min, +)$ with $([0, 1], \max, \times)$ (order-isomorphic on $(0, 1]$ with $0$ replacing $+\infty$) yields Theorem 1(2) verbatim.

### 3.1 Parameters, Fallback Threshold & Preprocessing

Let $\lambda := \min\{n, \ell\}$ and let $S_{\mathrm{trans}} \subseteq \Sigma$ be the set of distinct transition symbols occurring in $S$ (for standard HMMs / Viterbi Path, $|S_{\mathrm{trans}}| = 1$; for symbol-dependent $A^{(a)}$, $|S_{\mathrm{trans}}| = |\Sigma_{\mathrm{obs}}| \le \min\{|\Sigma|, \ell\}$). Denote $W_{\mathrm{tot}} := |S_{\mathrm{trans}}| \cdot W$.

Fix $\gamma \in (0, 1]$ from (1) and a target weight exponent $\delta \in \bigl[0, \frac{\gamma^2}{8 + 2\gamma}\bigr)$ (set $\delta := 0$ for the universal parameter choice; or set $\delta$ so $W_{\mathrm{tot}} \le \lambda^\delta$ for the adaptive choice). Define the four exponents:
$$\eta := \frac{\gamma + 2\delta}{2(2 + \gamma)}, \qquad \alpha := \frac{\gamma}{2}\eta, \qquad \rho := \left(1 + \frac{\gamma}{2}\right)\eta - \delta, \qquad \beta_1 := \frac{\gamma}{2}.$$
Observe that
$$\rho \;=\; \frac{2 + \gamma}{2}\cdot\frac{\gamma + 2\delta}{2(2 + \gamma)} - \delta \;=\; \frac{\gamma - 2\delta}{4} \;\le\; \frac{\gamma}{4} \;<\; \frac{\gamma}{2} \;\le\; \frac{1}{2} \;<\; 1,$$
while $\rho - \eta = \frac{\gamma}{2}\eta - \delta = \frac{\gamma^2 - (8 + 2\gamma)\delta}{4(2 + \gamma)} = \varepsilon^*(\gamma, \delta) > 0$ and $\alpha = \frac{\gamma}{2}\eta < \eta$. Thus
$$0 \;<\; \alpha \;<\; \eta \;<\; \rho \;<\; \beta_1 \;=\; \frac{\gamma}{2} \;\le\; \frac{1}{2} \;<\; 1$$
holds unconditionally.

Set the integer parameters
$$t := c := \lfloor \lambda^\eta \rfloor, \qquad r := \lfloor \lambda^\rho \rfloor, \qquad Q_1 := \lfloor \lambda^{\gamma / 2} \rfloor, \qquad Q_2 := \lfloor \lambda^\alpha \rfloor.$$
**Small-instance / large-$W$ fallback & worst-case cap:** If $\lambda < 2$ or $W_{\mathrm{tot}} \ge \lambda^{\varepsilon_0(\gamma)}$ (in the universal case $\delta = 0$), we immediately run the textbook $O(n^2 \ell)$ Viterbi dynamic program. Furthermore, to guarantee an unconditional $O(n^2 \ell)$ worst-case running time across all parameter regimes (absorbing any $\mathrm{polylog}$ overshoot when $W_{\mathrm{tot}}$ is near $\lambda^{\varepsilon_0(\gamma)}$), we dovetail the Las Vegas algorithm step-for-step with textbook $O(n^2 \ell)$ DP and halt as soon as either finishes (increasing runtime by at most a factor of $2$, preserving zero-error exactness, and capping worst-case time at $O(n^2 \ell)$). Henceforth assume $\lambda \ge 2$ (so $n\ell \ge 4$ and $\lambda^\alpha > 1 \implies Q_2 = \lfloor \lambda^\alpha \rfloor \ge 1$) and
$$1 \;\le\; Q_2 \;\le\; t \;=\; c \;\le\; r \;\le\; Q_1 \;\le\; \lambda \;\le\; \min\{n, \ell\}.$$

**Preprocessing:** For each symbol $a \in S_{\mathrm{trans}}$, scan $A^{(a)}$ in $O(n^2 \log n)$ comparisons to identify its $W_a \le W$ distinct finite real values $w_{a, 1} < \dots < w_{a, W_a}$ and construct the pairwise-disjoint Boolean indicator matrices $A^{(a)}_1, \dots, A^{(a)}_{W_a} \in \{0, 1\}^{n \times n}$ where $A^{(a)}_p[u, v] = 1 \iff A^{(a)}(u, v) = w_{a, p}$. Time:
$$O\bigl(|S_{\mathrm{trans}}| (n^2 \log n + W n^2) + n \ell\bigr) \;=\; \tilde{O}\!\left(W_{\mathrm{tot}} \cdot \frac{n^2 \ell}{\lambda}\right),$$
using $n^2 \le n^2 \ell / \lambda$ and $n\ell \le n^2 \ell / \lambda$.

---

### 3.2 Exact DP Recurrence & Hitting-Set Sampling (`lem:sampling`)

Define the exact Viterbi DP arrays $D_0, D_1, \dots, D_\ell \in (\mathbb{R} \cup \{+\infty\})^n$ and pre-emission arrays $E_1, \dots, E_\ell \in (\mathbb{R} \cup \{+\infty\})^n$ by
$$D_0[u] := \pi_0(u), \qquad E_i[v] := \min_{u \in [n]} \bigl(D_{i-1}[u] + A^{(s_i)}(u, v)\bigr), \qquad D_i[v] := E_i[v] + B(v, s_i) \quad (1 \le i \le \ell),$$
with $+\infty$ absorbing addition ($x + (+\infty) = (+\infty) + x = +\infty$). Note that $\mathrm{OPT} = \min_{v \in [n]} D_\ell[v]$.

For each $j \in \{0, 1, \dots, \ell - 1\}$, sample an ordered multiset $R_j = (R_j[1], \dots, R_j[r])$ of $r$ states uniformly and independently with replacement from $[n]$. For each $i \in \{1, \dots, \ell\}$ and $v \in [n]$, define the **heavy estimate**
$$H_i[v] \;:=\; \min_{u \in R_{i-1}} \bigl(D_{i-1}[u] + A^{(s_i)}(u, v)\bigr) \;\ge\; E_i[v],$$
and the set of **strict improvers**
$$\mathcal{I}_i(v) \;:=\; \bigl\{u \in [n] : D_{i-1}[u] + A^{(s_i)}(u, v) < H_i[v]\bigr\}$$
(where $x < +\infty$ for all $x \in \mathbb{R}$, and $+\infty \not< +\infty$).

#### Lemma 3.1 (Hitting-Set Bound for Arbitrary Real Weights & Ties)
Set $K := \lceil (3n/r)\ln(n\ell) \rceil$. With probability at least $1 - (n\ell)^{-2}$, every pair $(i, v) \in [\ell] \times [n]$ satisfies $|\mathcal{I}_i(v)| < K$.

*Proof.* Fix $(i, v) \in [\ell] \times [n]$. The quantities $f(u) := D_{i-1}[u] + A^{(s_i)}(u, v) \in \mathbb{R} \cup \{+\infty\}$ depend only on the input, not on $R_{i-1}$. Sort $[n]$ in non-decreasing order of $f(u)$ (placing $+\infty$ last, breaking ties arbitrarily): $f(u_1) \le f(u_2) \le \dots \le f(u_n)$. If $K > n$, then $|\mathcal{I}_i(v)| \le n < K$ deterministically. Otherwise $K \le n$; let $P_{i, v} := \{u_1, \dots, u_K\}$ ($|P_{i, v}| = K$). Whenever $R_{i-1} \cap P_{i, v} \ne \emptyset$, picking any $u_j \in R_{i-1} \cap P_{i, v}$ gives $H_i[v] \le f(u_j) \le f(u_K)$, so no $u_m$ with $m \ge K$ can satisfy $f(u_m) < H_i[v]$ (including if $f(u_K) = +\infty$); hence $\mathcal{I}_i(v) \subseteq \{u_1, \dots, u_{K-1}\}$ and $|\mathcal{I}_i(v)| < K$. Therefore
$$\Pr\bigl[|\mathcal{I}_i(v)| \ge K\bigr] \;\le\; \Pr\bigl[R_{i-1} \cap P_{i, v} = \emptyset\bigr] \;=\; \left(1 - \frac{K}{n}\right)^r \;\le\; \exp\!\left(-\frac{r K}{n}\right) \;\le\; (n\ell)^{-3}.$$
A union bound over all $n\ell$ pairs $(i, v)$ yields failure probability at most $n\ell \cdot (n\ell)^{-3} = (n\ell)^{-2}$. $\square$

---

### 3.3 Batched Backward Traversal via Boolean-by-Real Bucket Product (`lem:sample-ancestors`)

Partition the $\ell$ layers $\{1, \dots, \ell\}$ into $\lceil \ell / t \rceil$ contiguous **blocks** $(b_m, e_m]$ with $b_m = m t$ and $e_m = \min\{\ell, (m+1)t\}$ ($m = 0, 1, \dots, \lceil \ell/t \rceil - 1$). For every block $(b, e]$, every $i \in \{b+1, \dots, e\}$, and every sample slot $\mathrm{idx} \in [r]$ with $v = R_{i-1}[\mathrm{idx}]$, define the backward-routing vector $S_{i, \mathrm{idx}} \in (\mathbb{R} \cup \{+\infty\})^n$ by
$$S_{i, \mathrm{idx}}[w] \;:=\; \min_{\substack{w = u_b, u_{b+1}, \dots, u_{i-1} = v}} \sum_{h = b + 1}^{i - 1} \bigl(A^{(s_h)}(u_{h-1}, u_h) + B(u_h, s_h)\bigr),$$
where for $i - 1 = b$ (empty sum) we set $S_{b+1, \mathrm{idx}}[v] := 0$ and $S_{b+1, \mathrm{idx}}[w] := +\infty$ for $w \ne v$.

#### Lemma 3.2 (Batched Backward Traversal with Arbitrary Real Emissions)
All $r \ell$ vectors $S_{i, \mathrm{idx}}$ across all blocks can be computed deterministically in total time
$$O\!\left(t r n \ell \log n \;+\; |S_{\mathrm{trans}}| W t Q_1 \cdot \mathrm{MM}(n, n, r\ell) \;+\; W t \cdot \frac{n^2 r \ell}{Q_1}\right) \;=\; \tilde{O}\!\left(W_{\mathrm{tot}} \cdot \frac{n^2 r t \ell}{\lambda^{\gamma / 2}}\right).$$

*Proof.* For each sampled column $q = (i, \mathrm{idx})$ in block $(b, e]$, let $d_q := (i - 1) - b \in \{0, 1, \dots, t - 1\}$.
- For $d_q = 0$, $S_{i, \mathrm{idx}}$ is initialized directly in $O(n)$ time ($O(n r \ell / t)$ total).
- For $d_q \ge 1$, initialize column $q$ at layer $j_q(0) := i - 1$ to the vector $\widetilde{M}^{(0)}[\cdot, q]$ with $\widetilde{M}^{(0)}[v, q] := B(v, s_{i-1})$ and $+\infty$ elsewhere.

Run $t - 1$ synchronized backward rounds $s = 1, 2, \dots, t - 1$ over all currently active columns (those with $d_q \ge s$; let $k_s \le r \ell$ be the number of active columns in round $s$):
1. In round $s$, each active column $q$ sits at layer $j = j_q(s - 1) = i - s > b$ and must step across the transition matrix $A^{(s_j)}$ from layer $j - 1$ to layer $j$. Group the $k_s$ active columns by their symbol $a = s_j \in S_{\mathrm{trans}}$, forming submatrices $\widetilde{M}_a \in (\mathbb{R} \cup \{+\infty\})^{n \times k_{s, a}}$ with $\sum_{a \in S_{\mathrm{trans}}} k_{s, a} = k_s \le r\ell$.
2. For each symbol $a \in S_{\mathrm{trans}}$ with $k_{s, a} \ge 1$, apply **Lemma 2.2** with parameter $Q_1$ once to sort the $k_{s, a}$ columns of $\widetilde{M}_a$ into buckets, and compute $C_{a, p} := \text{BooleanRealMinProduct}(A^{(a)}_p, \widetilde{M}_a, Q_1)$ for each $p \in \{1, \dots, W_a\}$. Set
   $$M^{(s)}[u, q] \;:=\; \min_{p \in [W_a]} \bigl(w_{a, p} + C_{a, p}[u, q]\bigr) \;=\; \min_{x \in [n]} \bigl(A^{(a)}(u, x) + \widetilde{M}^{(s-1)}[x, q]\bigr).$$
3. If $s = d_q$ (meaning $j_q(s) = i - 1 - s = b$), record $S_{i, \mathrm{idx}}[u] := M^{(s)}[u, q]$ and retire column $q$. Otherwise ($j_q(s) > b$), perform the pointwise diagonal emission shift
   $$\widetilde{M}^{(s)}[u, q] \;:=\; M^{(s)}[u, q] + B(u, s_{j_q(s)}) \qquad (u \in [n]).$$

**Correctness:** By induction on $s \in \{1, \dots, d_q\}$, $M^{(s)}[u, q]$ equals the exact minimum cost of a walk from $u$ at layer $i - 1 - s$ to $v$ at layer $i - 1$, summing $A^{(s_h)}(u_{h-1}, u_h) + B(u_h, s_h)$ over $i - s \le h \le i - 1$ (excluding $B(u, s_{i-1-s})$). At $s = d_q$, $i - 1 - s = b$, so $M^{(d_q)}[\cdot, q] = S_{i, \mathrm{idx}}$ identically (even under arbitrary real weights, negative weights, ties, and $+\infty$).

**Running time:** In round $s$, column sorting sums to $\sum_a O(k_{s, a} n \log n) = O(r \ell n \log n)$. For Boolean MMs, monotonicity ($\mathrm{MM}(n, n, k_{s, a}) \le \mathrm{MM}(n, n, r\ell)$ by zero-padding) and **Lemma 2.1** with $L = \lambda \le \min\{n, n, r\ell\}$ give
$$\sum_{a \in S_{\mathrm{trans}}} W_a Q_1 \cdot \mathrm{MM}(n, n, k_{s, a}) \;\le\; |S_{\mathrm{trans}}| W Q_1 \cdot \mathrm{MM}(n, n, r\ell) \;=\; O\!\left(W_{\mathrm{tot}} Q_1 \cdot \frac{n^2 r \ell}{\lambda^\gamma}\right).$$
The bucket scans sum to $\sum_a O(W_a n^2 k_{s, a} / Q_1) = O(W n^2 r \ell / Q_1)$, and the $\min_p$ combination plus $B$-shifts cost $O(W n r \ell)$ (subsumed since $Q_1 \le n$). Summing over $s = 1, \dots, t - 1$ and substituting $Q_1 = \lfloor \lambda^{\gamma/2} \rfloor = \Theta(\lambda^{\gamma/2})$ gives
$$O\!\left(t r n \ell \log n \;+\; W_{\mathrm{tot}} \cdot \frac{n^2 r t \ell}{\lambda^{\gamma / 2}}\right) \;=\; \tilde{O}\!\left(W_{\mathrm{tot}} \cdot \frac{n^2 r t \ell}{\lambda^{\gamma / 2}}\right),$$
because $t r n \ell / (n^2 \ell) = t r / n \le t r / \lambda < t r / \lambda^{\gamma/2}$ (since $\gamma/2 \le 1/2 < 1$). $\square$

---

### 3.4 Computing Heavy Estimates (`lem:compute-H`)

#### Lemma 3.3 (Block Heavy-Estimate Computation)
For any block $(b, e]$, given the exact array $D_b$ and all vectors $S_{i, \mathrm{idx}}$ ($b < i \le e$, $\mathrm{idx} \in [r]$), we can compute $H_i[v]$ and witnessing parents $H^{\mathrm{par}}_i[v] \in R_{i-1} \cup \{-1\}$ (such that $H_i[v] = D_{i-1}[H^{\mathrm{par}}_i[v]] + A^{(s_i)}(H^{\mathrm{par}}_i[v], v)$ whenever $H_i[v] < +\infty$) for all $b < i \le e$ and $v \in [n]$ in $O(n r (e - b))$ time ($O(n r \ell)$ total across all blocks).

*Proof.* For each $i \in \{b+1, \dots, e\}$ and $\mathrm{idx} \in [r]$ with $u = R_{i-1}[\mathrm{idx}]$:
1. By optimality of subpaths, $D_{i-1}[u] = \min_{w \in [n]} (D_b[w] + S_{i, \mathrm{idx}}[w])$, computed in $O(n)$ time.
2. For each $v \in [n]$, if $D_{i-1}[u] + A^{(s_i)}(u, v) < H_i[v]$, update $H_i[v] \leftarrow D_{i-1}[u] + A^{(s_i)}(u, v)$ and $H^{\mathrm{par}}_i[v] \leftarrow u$, in $O(n)$ time.
Across $r$ samples per layer and $e - b$ layers, total time is $O(n r (e - b))$. $\square$

---

### 3.5 Prefix-Union Quantile Completion & Las Vegas Fallback (`lem:complete`)

#### Lemma 3.4 (Exact Block Completion with Zero-Error Las Vegas Fallback)
Let $(b, e]$ be a block of length $e - b \le t$. Given exact $D_b$ and $(H_i, H^{\mathrm{par}}_i)$ for $b < i \le e$, we can compute exact $(D_i, \mathrm{parent}_i)$ for all $b < i \le e$ **deterministically with zero error**:
- Whenever every $(i, v) \in (b, e] \times [n]$ satisfies $|\mathcal{I}_i(v)| < K = \lceil (3n/r)\ln(n\ell) \rceil$, the block runs in time
  $$O\!\left(t n \log n \;+\; W_{\mathrm{tot}} Q_2 \cdot \frac{n}{c} \cdot \mathrm{MM}(n, c, t) \;+\; \frac{n^2 t c}{r}\log(n\ell) \;+\; W t n \log Q_2 \;+\; W \cdot \frac{n^2 t}{Q_2}\right).$$
- Even if the hitting-set event fails on some layer $i \in (b, e]$, the per-layer fallback caps that layer's Phase B1 completion time at $O\!\left(n^2 + \frac{n^2 c}{r}\log(n\ell)\right)$ while returning exact $(D_i, \mathrm{parent}_i)$ (and global dovetailing in §3.1/§3.6 caps total worst-case runtime unconditionally at $O(n^2 \ell)$).

*Proof.* Partition $[n]$ into $g := \lceil n / c \rceil$ fixed pairwise-disjoint groups $C_1, \dots, C_g$, each of size at most $c$.

**Phase A (Batched Prefix-Union Boolean MMs):**
1. For each layer $i \in (b, e]$, apply **Lemma 2.3** to $H_i$ with parameter $Q_2$ in $O(n \log n)$ time ($O(t n \log n)$ for the block), obtaining $m_i \le 2 Q_2 - 1$ strictly separated slices $B_{i, 1}, \dots, B_{i, m_i}$ with thresholds $\tau^{\min}_{i, 1} > \dots > \tau^{\min}_{i, m_i}$ and heavy-tie flags. For each $q \in \{1, \dots, 2 Q_2 - 1\}$, define the prefix set
   $$U_{i, q} \;:=\; \begin{cases} B_{i, 1} \cup \dots \cup B_{i, q} & \text{if } q \le m_i, \\ \emptyset & \text{if } q > m_i. \end{cases}$$
2. Group the layers $i \in (b, e]$ by their transition symbol $a = s_i \in S_{\mathrm{trans}}$ into subsets $L_a$ of size $t_a \le t$ ($\sum_a t_a = e - b \le t$). For each symbol $a \in S_{\mathrm{trans}}$ with $t_a \ge 1$, each prefix index $q \in \{1, \dots, 2 Q_2 - 1\}$, each group $j \in \{1, \dots, g\}$, and each weight index $p \in \{1, \dots, W_a\}$: form the $|C_j| \times t_a$ Boolean matrix $D^{(a, j, q)}$ whose column for $i \in L_a$ is the indicator of $U_{i, q} \cap C_j$, and compute the Boolean product $A^{(a)}_p[\cdot, C_j] \cdot D^{(a, j, q)}$. Recording the non-zero entries produces, for every $i \in (b, e]$, $u \in [n]$, $p \in [W_{s_i}]$, and $q \in [m_i]$, the exact group list
   $$\mathcal{L}_{i, u, p, q} \;:=\; \bigl\{j \in [g] : \exists v \in U_{i, q} \cap C_j \text{ with } A^{(s_i)}_p[u, v] = 1\bigr\}.$$
   **Phase A time:** By monotonicity ($\mathrm{MM}(n, |C_j|, t_a) \le \mathrm{MM}(n, c, t)$), total time across all $a, q, j, p$ is $O\bigl(W_{\mathrm{tot}} Q_2 (n/c) \cdot \mathrm{MM}(n, c, t)\bigr)$.

**Phase B (Sequential Layer Completion):**
Process $i = b + 1, \dots, e$ sequentially (with exact $D_{i-1}$ known):
1. Initialize $E_i[v] := H_i[v]$ and $E^{\mathrm{par}}_i[v] := H^{\mathrm{par}}_i[v]$ for all $v \in [n]$, and initialize a counter $\mathrm{scans} := 0$.
2. Iterate over every $u \in [n]$ with $D_{i-1}[u] < +\infty$ and every weight index $p \in \{1, \dots, W_{s_i}\}$. Let $\mathrm{val} := D_{i-1}[u] + w_{s_i, p} \in \mathbb{R}$.
   - **Binary search:** Since $\tau^{\min}_{i, 1} > \tau^{\min}_{i, 2} > \dots > \tau^{\min}_{i, m_i}$ is strictly decreasing, compute in $O(\log Q_2)$ comparisons
     $$q^* \;:=\; \max\bigl(\{0\} \cup \{q \in \{1, \dots, m_i\} : \tau^{\min}_{i, q} > \mathrm{val}\}\bigr).$$
   - **Phase B1 (Prefix group scans):** If $q^* \ge 1$, iterate over each group index $j \in \mathcal{L}_{i, u, p, q^*}$: increment $\mathrm{scans} \leftarrow \mathrm{scans} + 1$; if $\mathrm{scans} > n K$, abort Phase B for layer $i$ and compute $(E_i, E^{\mathrm{par}}_i)$ directly by textbook $O(n^2)$ DP! Otherwise, scan all $v \in C_j$, and whenever $A^{(s_i)}_p[u, v] = 1$ and $\mathrm{val} < E_i[v]$, update $E_i[v] \leftarrow \mathrm{val}$ and $E^{\mathrm{par}}_i[v] \leftarrow u$.
   - **Phase B2 (Boundary slice scan):** If $q^* < m_i$ **and** $B_{i, q^* + 1}$ is a **small slice** ($|B_{i, q^* + 1}| \le s_2 = \lceil n/Q_2 \rceil$), scan every $v \in B_{i, q^* + 1}$, and whenever $A^{(s_i)}_p[u, v] = 1$ and $\mathrm{val} < E_i[v]$, update $E_i[v] \leftarrow \mathrm{val}$ and $E^{\mathrm{par}}_i[v] \leftarrow u$. *(If $B_{i, q^* + 1}$ is a heavy tie-slice, skip it completely!)*
3. Set $D_i[v] := E_i[v] + B(v, s_i)$ and $\mathrm{parent}_i[v] := E^{\mathrm{par}}_i[v]$ (when $D_i[v] < +\infty$) for all $v \in [n]$ in $O(n)$ time.

**Exact Deterministic Correctness (Zero Error):**
Fix any $v \in [n]$. If $E^{\mathrm{exact}}_i[v] = H_i[v]$, then initialization already sets $E_i[v] = H_i[v]$ with valid parent $H^{\mathrm{par}}_i[v]$. Otherwise $E^{\mathrm{exact}}_i[v] < H_i[v]$; let $u^* \in [n]$ achieve $D_{i-1}[u^*] + A^{(s_i)}(u^*, v) = E^{\mathrm{exact}}_i[v] < H_i[v]$, with $A^{(s_i)}(u^*, v) = w_{s_i, p^*}$ and $\mathrm{val}^* := D_{i-1}[u^*] + w_{s_i, p^*} < H_i[v]$. Let $q(v) \in \{1, \dots, m_i\}$ be the unique slice containing $v$, and let $q^*$ be the binary-search index for $(u^*, p^*)$:
- If $q(v) \le q^*$: then $v \in U_{i, q^*} \cap C_j$ (where $j$ is $v$'s group), so $j \in \mathcal{L}_{i, u^*, p^*, q^*}$ and Phase B1 inspects $(u^*, v)$.
- If $q(v) = q^* + 1$: by maximality of $q^*$, $\tau^{\min}_{i, q^* + 1} \le \mathrm{val}^* < H_i[v] \le \tau^{\max}_{i, q^* + 1}$. Therefore $H_i$ is **not constant** on $B_{i, q^* + 1}$, so by Lemma 2.3(3), $B_{i, q^* + 1}$ **must be a small slice**! Hence Phase B2 inspects $(u^*, v)$.
- Could $q(v) \ge q^* + 2$? Impossible: by Lemma 2.3(2), $H_i[v] \le \tau^{\max}_{i, q(v)} < \tau^{\min}_{i, q^* + 1} \le \mathrm{val}^*$, contradicting $\mathrm{val}^* < H_i[v]$!

Thus $(u^*, v)$ is **always** inspected (or layer $i$ falls back to exact $O(n^2)$ DP), proving $E_i = E^{\mathrm{exact}}_i$ and $D_i = D^{\mathrm{exact}}_i$ deterministically with probability $1$!

**Injective Strict-Improver Charging for Phase B1:**
Every group scan $(u, p, j)$ executed in Phase B1 of layer $i$ has $j \in \mathcal{L}_{i, u, p, q^*(u, p)}$ with $q^* = q^*(u, p) \ge 1$. By definition of $\mathcal{L}_{i, u, p, q^*}$, there exists at least one witness vertex $v \in U_{i, q^*} \cap C_j$ such that $A^{(s_i)}_p[u, v] = 1$. Because $v \in U_{i, q^*} = B_{i, 1} \cup \dots \cup B_{i, q^*}$, Lemma 2.3(2) gives
$$H_i[v] \;\ge\; \tau^{\min}_{i, q^*} \;>\; \mathrm{val} \;=\; D_{i-1}[u] + A^{(s_i)}(u, v),$$
so $u \in \mathcal{I}_i(v)$ is a **strict improver** for $(i, v)$. Moreover, the map $(u, p, j) \mapsto (u, v)$ is **injective**: $v$ uniquely determines its group $j$ (as $C_1, \dots, C_g$ partition $[n]$), and $(u, v)$ uniquely determines the weight index $p$ (as $A^{(s_i)}_1, \dots, A^{(s_i)}_{W_{s_i}}$ have pairwise disjoint supports!). Consequently, the total number of Phase B1 group scans in layer $i$ is **always** at most
$$\sum_{v \in [n]} |\mathcal{I}_i(v)|.$$
Notice there is **zero factor of $W$** in this bound! Whenever $|\mathcal{I}_i(v)| < K$ for all $v \in [n]$, the total scan count is strictly less than $n K$, so the fallback is **never triggered**, and each group scan costs $O(|C_j|) = O(c)$, totaling $O(n K c) = O\bigl(\frac{n^2 c}{r}\log(n\ell)\bigr)$ per layer and $O\bigl(\frac{n^2 t c}{r}\log(n\ell)\bigr)$ for the block.

**Phase B2 time:** Per layer $i$, each of the at most $n W$ pairs $(u, p)$ performs one binary search in $O(\log Q_2)$ time and scans at most one small slice of size $\le \lceil n / Q_2 \rceil \le 2 n / Q_2$, totaling $O(W t n \log Q_2 + W n^2 t / Q_2)$ for the block. $\square$

---

### 3.6 Total Runtime, Exact Exponent Balance, and Path Recovery

Running Lemma 3.2 once globally, then iterating Lemmas 3.3 and 3.4 over all $\lceil \ell / t \rceil \le 2\ell / t$ blocks, and finally tracing `parent` backwards from $\arg\min_v D_\ell[v]$ in $O(\ell)$ time recovers $\mathrm{OPT}$ and an exact optimal path $(u_0, \dots, u_\ell)$ with probability $1$.

By Lemma 3.1, with probability at least $1 - (n\ell)^{-2}$, $|\mathcal{I}_i(v)| < K$ holds for all $(i, v) \in [\ell] \times [n]$, so the fallback never triggers. Applying **Lemma 2.1** with $L = t = c \le n$ gives $\mathrm{MM}(n, c, t) = O(n c t / t^\gamma)$, so summing Preprocessing + Lemma 3.2 + Lemma 3.3 + $\lceil \ell/t \rceil \times$ Lemma 3.4 yields total time
$$\tilde{O}\!\left(
  \underbrace{W_{\mathrm{tot}} \frac{n^2 \ell}{\lambda}}_{\text{Preproc.}}
  \;+\; \underbrace{W_{\mathrm{tot}} \frac{n^2 r t \ell}{\lambda^{\gamma/2}}}_{\text{Lem. 3.2}}
  \;+\; \underbrace{n r \ell}_{\text{Lem. 3.3}}
  \;+\; \underbrace{W_{\mathrm{tot}} Q_2 \frac{n^2 \ell}{t^\gamma}}_{\text{Phase A}}
  \;+\; \underbrace{\frac{n^2 \ell c}{r}}_{\text{Phase B1}}
  \;+\; \underbrace{W \frac{n^2 \ell}{Q_2}}_{\text{Phase B2}}
\right)$$
(using $\ell n \log n \le \tilde{O}(n^2 \ell / \lambda)$ and $W n \ell \log Q_2 \le \tilde{O}(W n^2 \ell / Q_2)$ since $Q_2 \le n$).

Substituting $t = c = \Theta(\lambda^\eta)$, $r = \Theta(\lambda^\rho)$, $Q_2 = \Theta(\lambda^\alpha)$, and $W_{\mathrm{tot}} \le \lambda^\delta$:
- **Preprocessing:** $\lambda^{\delta - 1}$;
- **Lemma 3.2:** $\lambda^{\delta + \rho + \eta - \gamma/2}$;
- **Lemma 3.3:** $n r \ell / (n^2 \ell) = r / n \le \lambda^{\rho - 1}$;
- **Phase A:** $\lambda^{\delta + \alpha - \gamma \eta}$;
- **Phase B1:** $\lambda^{\eta - \rho}$;
- **Phase B2:** $W / Q_2 \le W_{\mathrm{tot}} / Q_2 \le \lambda^{\delta - \alpha}$.

With $\eta = \frac{\gamma + 2\delta}{2(2 + \gamma)}$, $\alpha = \frac{\gamma}{2}\eta$, $\rho = \left(1 + \frac{\gamma}{2}\right)\eta - \delta$, direct algebraic substitution verifies that all four bottleneck exponents are **identically equal**:
$$\delta + \rho + \eta - \frac{\gamma}{2} \;=\; \delta + \alpha - \gamma \eta \;=\; \eta - \rho \;=\; \delta - \alpha \;=\; -\frac{\gamma^2 - (8 + 2\gamma)\delta}{4(2 + \gamma)} \;=\; -\varepsilon^*(\gamma, \delta),$$
while the two non-bottleneck exponents satisfy $\rho - 1 < \delta + \rho + \eta - \gamma/2 = -\varepsilon^*(\gamma, \delta)$ and $\delta - 1 < \delta - \alpha = -\varepsilon^*(\gamma, \delta)$ (since $\alpha < 1$ and $\gamma/2 < 1$).

Setting $\delta = 0$ (fixed parameters independent of $W_{\mathrm{tot}}$) gives $\tilde{O}\bigl(W_{\mathrm{tot}} \cdot n^2 \ell / \lambda^{\varepsilon_0(\gamma)}\bigr)$ for every $W_{\mathrm{tot}} \ge 1$.
Finally, if the bad hitting-set event occurs (probability $\le (n\ell)^{-2}$), dovetailing with textbook $O(n^2 \ell)$ DP caps the worst-case runtime unconditionally at $O(n^2 \ell)$, and adds at most $(n\ell)^{-2} \cdot O(n^2 \ell) = O(1/\ell) \le O(1)$ to the expected runtime. This completes the proof of **Theorem 1**. $\blacksquare$

---

## 4. Proof of Theorem 2 (Strongly-Polynomial $(1 + \xi)$-Approximation & Additive Approximation)

### 4.1 Proof of Theorem 2(1): Strongly-Polynomial $(1 + \xi)$-Multiplicative Approximation

Let $A \in (\mathbb{R}_{\ge 0} \cup \{+\infty\})^{n \times n}$, $B \in (\mathbb{R}_{\ge 0} \cup \{+\infty\})^{n \times \sigma}$, $\pi_0 \in (\mathbb{R}_{\ge 0} \cup \{+\infty\})^n$, $S \in [\sigma]^\ell$, and $\xi \in (0, 1]$.
If $\xi < \lambda^{-\varepsilon_0}$, then $\frac{1}{\xi} \cdot \frac{n^2 \ell}{\lambda^{\varepsilon_0}} > n^2 \ell$, so we immediately run textbook exact $O(n^2 \ell)$ Viterbi DP and return an exact optimal path! Henceforth assume $\xi \ge \lambda^{-\varepsilon_0}$ (and $\lambda \ge 2$).

**Step 1 (Exact Bottleneck Weight via Binary Search):**
Define the bottleneck weight
$$M_{\mathrm{bot}} \;:=\; \min_{u_0, \dots, u_\ell \in [n]} \max\Bigl\{\pi_0(u_0),\; \max_{1 \le i \le \ell} A(u_{i-1}, u_i),\; \max_{1 \le i \le \ell} B(u_i, s_i)\Bigr\}.$$
Because every weight in $A, B, \pi_0$ is non-negative and every path sums $2\ell + 1$ terms ($\pi_0$, $\ell$ transitions, $\ell$ emissions), we have the sandwich inequality
$$M_{\mathrm{bot}} \;\le\; \mathrm{OPT} \;\le\; (2\ell + 1)\, M_{\mathrm{bot}}. \tag{2}$$
Collect all finite values appearing in $\pi_0$, $A$, and $\{B(\cdot, s_i)\}_{i=1}^\ell$ (at most $n + n^2 + n\ell$ values); if there are none, return $+\infty$ immediately. Otherwise sort them into distinct thresholds $\theta_1 < \dots < \theta_L$ in $O((n^2 + n\ell)\log(n\ell)) = \tilde{O}(n^2 \ell / \lambda)$ time. For any threshold $\theta$, testing whether $M_{\mathrm{bot}} \le \theta$ is equivalent to testing finite-cost reachability in the $W = 1$ instance $(A^{(\theta)}, B^{(\theta)}, \pi_0^{(\theta)})$ where every entry $\le \theta$ is replaced by $0$ and every entry $> \theta$ is replaced by $+\infty$. By binary search over $\{\theta_1, \dots, \theta_L\}$, we make at most $\lceil \log_2(L + 1) \rceil + 1 = O(\log(n\ell))$ calls to **Theorem 1** with $W = 1$, computing $M_{\mathrm{bot}}$ exactly (and a witnessing path $\pi_{\mathrm{bot}}$ if finite) in time
$$O(\log(n\ell)) \cdot \tilde{O}\!\left(\frac{n^2 \ell}{\lambda^{\varepsilon_0}}\right) \;=\; \tilde{O}\!\left(\frac{n^2 \ell}{\lambda^{\varepsilon_0}}\right)$$
with failure probability at most $O(\log(n\ell) \cdot (n\ell)^{-2})$. (As in Theorem 1, dovetailing the entire Theorem 2 procedure with textbook exact $O(n^2 \ell)$ Viterbi DP guarantees worst-case time $O(n^2 \ell)$ and zero approximation violation, adding at most $O(\frac{\log(n\ell)}{(n\ell)^2}) \cdot O(n^2 \ell) = O(\frac{\log(n\ell)}{\ell})$ to expected time.)
- If $M_{\mathrm{bot}} = +\infty$: no finite-cost path exists; return $+\infty$.
- If $M_{\mathrm{bot}} = 0$: $\pi_{\mathrm{bot}}$ has cost $0 = \mathrm{OPT}$; return $\pi_{\mathrm{bot}}$ (exact!).

**Step 2 (Geometric Rounding of $A$ Only — $B$ Untouched!):**
Now $0 < M_{\mathrm{bot}} < +\infty$. Set
$$U \;:=\; (2\ell + 1)\, M_{\mathrm{bot}}, \qquad \tau \;:=\; \frac{\xi}{2\ell}\, M_{\mathrm{bot}} \;>\; 0.$$
Generate the geometric grid $g_0, g_1, \dots, g_K$ by $g_0 := \tau$ and $g_{k+1} := (1 + \xi/2) g_k$, stopping at the smallest $K \ge 0$ with $g_K \ge U$.

*Bound on $K$:* Since $\ell \ge 1$ and $\xi \in (0, 1]$, we have $U / \tau = \frac{2\ell(2\ell+1)}{\xi} \ge 6 > 1$, so $K \ge 1$ and $g_{K-1} < U \le g_K$. The function $f(x) := 2^x - (1 + x)$ is convex on $[0, 1]$ with $f(0) = f(1) = 0$, so $1 + x \ge 2^x$ for all $x \in [0, 1]$. Applying this at $x = \xi/2 \in (0, 1/2]$ yields $\tau \cdot 2^{(K-1)\xi/2} \le g_{K-1} < U$, hence $K - 1 < \frac{2}{\xi} \log_2(U/\tau)$; since $K - 1 \in \mathbb{Z}$, we obtain
$$K \;\le\; \left\lceil \frac{2}{\xi} \log_2\!\left(\frac{2\ell(2\ell+1)}{\xi}\right) \right\rceil \;=\; O\!\left(\frac{\log(n\ell)}{\xi}\right),$$
where the final equality uses our assumption $\xi \ge \lambda^{-\varepsilon_0}$, giving $\log_2(2\ell(2\ell+1)/\xi) \le \log_2(6 \ell^2 \lambda^{\varepsilon_0}) = O(\log(n\ell))$!

Define the rounded transition matrix $\widehat{A} \in (\{g_0, \dots, g_K\} \cup \{+\infty\})^{n \times n}$ by binary search over $g_0 < \dots < g_K$ for each entry $(u, v) \in [n] \times [n]$ (costing $O(n^2 \log(K + 2)) = \tilde{O}(n^2 \ell / \lambda)$ time):
$$\widehat{A}(u, v) \;:=\; \begin{cases} +\infty & \text{if } A(u, v) = +\infty \text{ or } A(u, v) > U, \\ g_0 = \tau & \text{if } A(u, v) \le \tau, \\ \min\{g_k : g_k \ge A(u, v)\} & \text{if } \tau < A(u, v) \le U. \end{cases}$$
Leave $B$ and $\pi_0$ **completely untouched**! Run **Theorem 1** once on $(\widehat{A}, B, \pi_0, S)$ with $W = K + 1 = O\bigl(\frac{1}{\xi}\log(n\ell)\bigr)$ distinct finite transition values, obtaining an exact optimal path $\widehat{\pi}$ for $(\widehat{A}, B, \pi_0)$ in high-probability and expected time
$$\tilde{O}\!\left(W \cdot \frac{n^2 \ell}{\lambda^{\varepsilon_0}}\right) \;=\; \tilde{O}\!\left(\frac{1}{\xi} \cdot \frac{n^2 \ell}{\lambda^{\varepsilon_0}}\right).$$

**Approximation Guarantee:**
- For every $(u, v)$ with $A(u, v) \le U$: clearly $A(u, v) \le \widehat{A}(u, v)$. Moreover, if $A(u, v) \le \tau$ then $\widehat{A}(u, v) = \tau \le \tau + (1 + \xi/2) A(u, v)$, and if $g_{k-1} < A(u, v) \le g_k$ then $\widehat{A}(u, v) = g_k = (1 + \xi/2) g_{k-1} < (1 + \xi/2) A(u, v) \le \tau + (1 + \xi/2) A(u, v)$.
- Let $\pi^* = (u^*_0, \dots, u^*_\ell)$ be an exact optimal path for $(A, B, \pi_0)$. By non-negativity and (2), every edge of $\pi^*$ has $A(u^*_{i-1}, u^*_i) \le \mathrm{OPT} \le U$, so $\pi^*$ survives in $\widehat{A}$! Summing over $i = 1, \dots, \ell$ (with $B \ge 0$ and $\pi_0 \ge 0$ untouched!) gives
  $$\mathrm{cost}_{\widehat{A}, B, \pi_0}(\pi^*) \;\le\; \ell \tau + \left(1 + \frac{\xi}{2}\right)\mathrm{cost}_{A, B, \pi_0}(\pi^*) \;=\; \frac{\xi}{2} M_{\mathrm{bot}} + \left(1 + \frac{\xi}{2}\right)\mathrm{OPT} \;\le\; (1 + \xi)\,\mathrm{OPT}.$$
- Because $\widehat{A} \ge A$ pointwise and $\widehat{\pi}$ minimizes $\mathrm{cost}_{\widehat{A}, B, \pi_0}$:
  $$\mathrm{OPT} \;\le\; \mathrm{cost}_{A, B, \pi_0}(\widehat{\pi}) \;\le\; \mathrm{cost}_{\widehat{A}, B, \pi_0}(\widehat{\pi}) \;\le\; \mathrm{cost}_{\widehat{A}, B, \pi_0}(\pi^*) \;\le\; (1 + \xi)\,\mathrm{OPT}.$$
A union bound over the $O(\log(n\ell))$ binary-search calls and the single final call gives high-probability failure at most $O(\log(n\ell) \cdot (n\ell)^{-2})$ (with exact $O(n^2 \ell)$ worst-case fallback). This proves **Theorem 2(1)**.

### 4.2 Proof of Theorem 2(2): Additive $\xi M \ell$-Approximation

Given $A \in ([L, L + M] \cup \{+\infty\})^{n \times n}$, arbitrary real $B, \pi_0$, and $\xi \in (0, 1]$ (with $\xi \ge \lambda^{-\varepsilon_0}$, else exact $O(n^2 \ell)$ DP): set $W_{\mathrm{step}} := \lceil 1 / \xi \rceil$, $\Delta := M / W_{\mathrm{step}} \le \xi M$, precompute the sorted grid $L + k\Delta$ ($k = 0, \dots, W_{\mathrm{step}}$), and define (evaluating each entry in $O(\log(1/\xi))$ comparisons by binary search over the $W_{\mathrm{step}} + 1$ grid points, avoiding any real-RAM ceiling primitive)
$$\widehat{A}(u, v) \;:=\; \begin{cases} +\infty & \text{if } A(u, v) = +\infty, \\ \min\{L + k\Delta : 0 \le k \le W_{\mathrm{step}},\; L + k\Delta \ge A(u, v)\} & \text{otherwise.} \end{cases}$$
Then $\widehat{A}$ takes at most $W = W_{\mathrm{step}} + 1 = O(1/\xi)$ distinct finite real values, and $A(u, v) \le \widehat{A}(u, v) \le A(u, v) + \xi M$ on every finite edge. Running **Theorem 1** on $(\widehat{A}, B, \pi_0, S)$ leaves $B$ and $\pi_0$ untouched and returns an exact optimal path $\widehat{\pi}$ for $(\widehat{A}, B, \pi_0)$ in time $\tilde{O}(\frac{1}{\xi} \cdot n^2 \ell / \lambda^{\varepsilon_0})$, satisfying $\mathrm{OPT} \le \mathrm{cost}_{A, B, \pi_0}(\widehat{\pi}) \le \mathrm{cost}_{\widehat{A}, B, \pi_0}(\widehat{\pi}) \le \mathrm{cost}_{\widehat{A}, B, \pi_0}(\pi^*) \le \mathrm{OPT} + \xi M \ell$. $\blacksquare$

---

## 5. Proof of Theorem 3 (Dense All-$k$ Mismatch Graph Pattern Matching)

1. **Node-Labeled Directed Graphs:** Let $G = (V, E)$ ($V = [n]$), $\mathrm{lab} : [n] \to \Sigma$, and $P = (p_1, \dots, p_\ell) \in \Sigma^\ell$.
   - If $\ell = 1$, return $\min_{v \in [n]} \mathbf{1}[\mathrm{lab}(v) \ne p_1]$ in $O(n)$ time.
   - If $\ell \ge 2$, construct the $W = 1$ Viterbi instance on $\ell' := \ell - 1$ steps:
     - $A(u, v) := 0$ if $(u, v) \in E$, else $+\infty$ (**$W = 1$** distinct finite value!);
     - $\pi_0(v) := \mathbf{1}[\mathrm{lab}(v) \ne p_1]$ for all $v \in [n]$;
     - $B(v, p_i) := \mathbf{1}[\mathrm{lab}(v) \ne p_i]$ for $i = 2, \dots, \ell$ (computed directly on the fly in $O(n\ell)$ time without building a $|\Sigma|$-column table!).
     Every length-$\ell$ walk $(v_1, v_2, \dots, v_\ell)$ in $G$ corresponds bijectively to a finite-cost state sequence $(u_0, \dots, u_{\ell'})$ with $u_{i-1} = v_i$ and exact cost $\pi_0(v_1) + \sum_{i=2}^\ell B(v_i, p_i) = |\{i \in [\ell] : \mathrm{lab}(v_i) \ne p_i\}|$. Since $\min\{n, \ell - 1\} \ge \frac{1}{2}\min\{n, \ell\} = \lambda / 2$, **Theorem 1** ($W = 1$, single shared $A$) solves the instance in high-probability and expected time $\tilde{O}(n^2 \ell / \lambda^{\varepsilon_0})$ — with **zero $|\Sigma|$ factor**.
2. **Edge-Labeled & Multi-Labeled Graphs (NFA Hamming Distance):** Let $([n], \delta)$ with $\delta \subseteq [n] \times \Sigma \times [n]$ and $P = (p_1, \dots, p_\ell) \in \Sigma^\ell$. For each symbol $a \in \Sigma_{\mathrm{obs}} := \{p_1, \dots, p_\ell\}$, define the transition matrix $A^{(a)} \in \{0, 1, +\infty\}^{n \times n}$ ($W \le 2$ distinct finite values!) by:
   $$A^{(a)}(u, v) \;:=\; \begin{cases} 0 & \text{if } (u, a, v) \in \delta, \\ 1 & \text{if } (u, a, v) \notin \delta \text{ and } \exists b \in \Sigma \text{ with } (u, b, v) \in \delta, \\ +\infty & \text{if } \forall b \in \Sigma,\; (u, b, v) \notin \delta. \end{cases}$$
   Set $\pi_0(u) := 0$ for all $u \in [n]$ (or $\pi_0(s) = 0, \pi_0(u) = +\infty$ for a fixed start state $s$) and $B \equiv 0$. (Sorting $\Sigma_{\mathrm{obs}}$ in $O(\ell \log \ell)$ time and checking $b \in \Sigma_{\mathrm{obs}}$ for each $(u, b, v) \in \delta$ by binary search builds the underlying unlabelled adjacency matrix and $A^{(a)}$ for all $a \in \Sigma_{\mathrm{obs}}$ deterministically in $O(|\Sigma_{\mathrm{obs}}| n^2 + |\delta| \log \ell)$ time, or $O(|\Sigma_{\mathrm{obs}}| n^2 + |\delta|)$ via direct indexing when $|\Sigma| \le |\delta|$ or randomized hashing; note $|\Sigma_{\mathrm{obs}}| n^2 \le |\Sigma_{\mathrm{obs}}| n^2 \ell / \lambda$.) A length-$\ell$ walk $(u_0, u_1, \dots, u_\ell)$ in the underlying directed graph has cost $\sum_{i=1}^\ell A^{(p_i)}(u_{i-1}, u_i)$ equal to the minimum Hamming distance between $P$ and any label sequence along $(u_0, \dots, u_\ell)$. Applying **Theorem 1(3)** with $W \le 2$ gives high-probability and expected time $\tilde{O}(|\Sigma_{\mathrm{obs}}| \cdot n^2 \ell / \lambda^{\varepsilon_0}) + O(|\delta| \log \ell)$ (and worst-case time $O(n^2 \ell + |\delta| \log \ell)$ via dovetailing). $\blacksquare$

---

## 6. Scope Boundaries & Remaining Open Frontier

- **General exact Viterbi Path:** Remains $\Omega(n^2 \ell)^{1-o(1)}$-hard under APSP and Min-Weight $k$-Clique [BT17, Theorems 1–2] when $A$ has $\Omega(n^2)$ distinct arbitrary real weights.
- **Dense graph edit distance (unbounded $k$):** Allowing deletions/insertions induces weighted shortest-path transitive closure inside a single pattern layer, which is not covered by Theorem 3.
- **Quantitative exponent tightening:** Using rectangular matrix multiplication exponents $\omega(1, 1, \kappa)$ (e.g., [WXXZ24, Table 1]) or recent rectangular $(\min, \max)$-product bounds (e.g., Uznański `arXiv:2612.21213v1`) can further enlarge $\varepsilon_0$ in the balanced $\ell = n$ regime; our proofs purposefully rely solely on the peer-reviewed square bound (1) so every theorem is unconditional and self-contained.

---

## 7. Exact Computational Verification

The companion zero-float script [`verify.py`](verify.py) (AST-verified: `0` float literals, `0` true-division `/` operators, `0` `float()` calls; executed with `-W error`, exit `0`, printing `PASS`) independently verifies all algebraic exponent identities and executes the complete algorithms in exact arithmetic:
1. **Suite 1 (Exact `Fraction` Exponents):** Verifies all 10 normalized runtime terms and exact identity $\max = -\varepsilon^*(\gamma, \delta)$ for both [WXXZ24] ($\gamma = 6284/10000 \implies \varepsilon_0 = 2468041/65710000 > 0.03755$, $\delta = 426/10000 \implies \varepsilon^* = 1709/32855000 > 0$) and [Str69] ($\gamma = 19/100$ verified via $7^{100} < 2^{281} \implies \varepsilon_0 = 361/87600 > 0.00412$).
2. **Suite 2 (Boolean-by-Real Bucket Product):** 60/60 exact matches against brute force on irrational $\mathbb{Z}[\sqrt{2}]$ matrices (with negative entries, ties, and $+\infty$) and multiplicative $[0, 1]$ rational probability matrices.
3. **Suite 3 (Theorem 1 End-to-End):** 80/80 exact cost + optimal path matches on completely arbitrary irrational $\mathbb{Z}[\sqrt{2}]$ emissions $B(v, s)$ (including negative weights, arbitrary $\pi_0$, both $n > \ell$ and $\ell > n$, unreachable layers, and constant-emission heavy tie-runs directly exercising Lemma 2.3), asserting $m_i \le 2 Q_2 - 1$, small-slice bound $\le \lceil n/Q_2 \rceil$, and injective strict-improver charging (`total_phase_B1_scans = 5087 <= total_strict_impr = 6451`) on every single layer; plus 40/40 exact multiplicative $(\max, \times)$ HMMs with zero logarithms.
4. **Suite 4 (Theorem 2 End-to-End):** 30/30 strongly-polynomial $(1 + \xi)$-approximations on non-negative weights spanning aspect ratio $> 10^{15}$ (verifying $M_{\mathrm{bot}} \le \mathrm{OPT} \le (2\ell+1)M_{\mathrm{bot}}$, grid bound $K \le \lceil \frac{2}{\xi} \log_2(\frac{2\ell(2\ell+1)}{\xi}) \rceil$, and $\mathrm{OPT} \le \mathrm{cost}(\widehat{\pi}) \le (1+\xi)\,\mathrm{OPT}$) plus 25/25 additive $\xi M \ell$-approximations with negative $L$ and unbounded arbitrary $B$.
5. **Suite 5 (Theorem 3 End-to-End):** 40/40 node-labeled dense all-$k$ mismatch instances (even $|\Sigma| = n$, zero $|\Sigma|$ factor) and 40/40 multi-labeled / NFA dense all-$k$ mismatch instances against exact DP.

*(Note: This is a written mathematical proof with exact zero-float verification of its exponent identities and algorithmic subroutines on finite test instances; it has not undergone external peer review or Lean formalization.)*

---

## References

- [ALL00] A. Amir, M. Lewenstein, and N. Lewenstein, *Pattern Matching in Hypertext*, J. Algorithms 35(1):82–99 (2000), `doi:10.1006/jagm.1999.1063`.
- [BGKL24] K. Bringmann, A. Grønlund, M. Künnemann, and K. G. Larsen, *The NFA Acceptance Hypothesis: Non-Combinatorial and Dynamic Lower Bounds*, ITCS 2024 / TheoretiCS 3:22 (2024), `arXiv:2311.10204`.
- [BT17] A. Backurs and C. Tzamos, *Improving Viterbi is Hard: Better Runtimes Imply Faster Clique Algorithms*, ICML 2017 (PMLR 70:311–321), `arXiv:1607.04229v2`.
- [DP09] R. Duan and S. Pettie, *Fast Algorithms for $(\max, \min)$-Matrix Multiplication and Bottleneck Shortest Paths*, SODA 2009, pp. 384–391.
- [EMTG23] M. Equi, V. Mäkinen, A. I. Tomescu, and R. Grossi, *On the Complexity of String Matching for Graphs*, ACM Trans. Algorithms 19(3):21:1–21:25 (2023).
- [Jin26] C. Jin, *A Note on NFA Acceptance*, `arXiv:2612.28350` (Dec 2026).
- [Mat91] J. Matoušek, *Computing dominances in $E^n$*, Inf. Process. Lett. 38(5):277–278 (1991).
- [Nav00] G. Navarro, *Improved approximate pattern matching on hypertext*, Theor. Comput. Sci. 237(1–2):455–463 (2000).
- [Str69] V. Strassen, *Gaussian elimination is not optimal*, Numer. Math. 13(4):354–356 (1969).
- [Vit67] A. J. Viterbi, *Error Bounds for Convolutional Codes and an Asymptotically Optimum Decoding Algorithm*, IEEE Trans. Inf. Theory 13(2):260–269 (1967), `doi:10.1109/TIT.1967.1054010`.
- [WXXZ24] V. Vassilevska Williams, Y. Xu, Z. Xu, and R. Zhou, *New Bounds for Matrix Multiplication: from Alpha to Omega*, SODA 2024, `arXiv:2307.07970`.
