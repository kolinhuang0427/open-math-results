# Strict Constant-Ambiguity Hierarchy for Finite Automata, Communication Protocols, and Approximate Nonnegative Rank

## 1. Problem Statement, Scope, and Main Results

### 1.1 Primary Source and Exact Question

In **ECCC TR00-076** (Juraj Hromkovič, Juhani Karhumäki, Hartmut Klauck, Georg Schnitger, and Sebastian Seibert, *"Measures of Nondeterminism in Finite Automata"*, 2000; conference version ICALP 2000, `doi:10.1007/3-540-45022-x_17`; journal version *"Communication Complexity Method for Measuring Nondeterminism in Finite Automata"*, *Information and Computation* **172**(2):202–217, 2002, `doi:10.1006/inco.2001.3069`), §5 (*"Conclusions and Open Problems"*, p. 21) poses the constant-ambiguity fine-structure problem:

> *"In this context it would be also of interest to investigate the fine structure of languages with regard to constant ambiguity. At best one could show exponential differences between the number of states for ambiguity $k$ and the number of states for ambiguity $k+1$. Observe however, that such an increase in power is impossible provided that the size of unfa's does not increase substantially under complementation [K00]. Analogous questions apply to polynomial and exponential ambiguity."*

**Exact Automata Definitions** (`TR00-076`, §1 p. 3 and §2 pp. 5–6):
- A nondeterministic finite automaton (NFA, $\varepsilon$-free) is a tuple $\mathcal{A} = (Q, \Sigma, \delta, I, F)$ where $Q$ is a finite state set, $\Sigma$ is a finite alphabet, $\delta \subseteq Q \times \Sigma \times Q$ is the transition relation, $I \subseteq Q$ is the set of initial states (a single initial state $|I| = 1$ in the standard definition of `TR00-076`), and $F \subseteq Q$ is the set of accepting states. Its size is $\mathrm{size}_{\mathcal{A}} := |Q|$.
- The *ambiguity* of $\mathcal{A}$ on a word $w \in \Sigma^*$ is the number of distinct accepting runs of $\mathcal{A}$ on $w$. The function $\mathrm{ambig}_{\mathcal{A}}(n)$ denotes the maximum number of accepting runs over inputs of length at most $n$.
- For an integer $k \ge 1$, $\mathcal{A}$ is **$k$-ambiguous** if every word $w \in \Sigma^*$ has at most $k$ accepting runs ($\mathrm{ambig}_{\mathcal{A}}(n) \le k$ for all $n$). A $1$-ambiguous NFA is an *unambiguous finite automaton* (UFA / `unfa`).
- For a regular language $L \subseteq \Sigma^*$, $ns_k(L)$ denotes the minimum number of states of a $k$-ambiguous NFA recognizing $L$ (with $uns(L) := ns_1(L)$).

**Exact Communication and Nonnegative-Rank Definitions** (`TR00-076`, §3 Fact 7 pp. 14–15; Karchmer–Newman–Saks–Wigderson 1994; Göös–Kiefer–Yuan 2022):
- For a two-party Boolean function $F : \mathcal{X} \times \mathcal{Y} \to \{0, 1\}$ (identified with its Boolean communication matrix $M_F \in \{0, 1\}^{\mathcal{X} \times \mathcal{Y}}$), a *combinatorial rectangle* is a product set $R = A \times B \subseteq \mathcal{X} \times \mathcal{Y}$.
- For $k \ge 1$, the **$k$-ambiguous covering number** $\kappa_k(F)$ is the minimum size $m$ of a collection of $1$-monochromatic rectangles $R_1, \dots, R_m \subseteq F^{-1}(1)$ covering $F^{-1}(1)$ such that every $(x, y) \in F^{-1}(1)$ lies in at most $k$ of the rectangles (equivalently, $\sum_{j=1}^m \mathbf{1}_{R_j}(x, y) \in \{1, \dots, k\}$ for all $(x, y) \in F^{-1}(1)$ and $= 0$ for all $(x, y) \in F^{-1}(0)$). The **$k$-ambiguous communication complexity** is $\mathrm{U}_k(F) := \log_2 \kappa_k(F)$ (so $\mathrm{U}_1(F) = \log_2 \mathrm{Par}_1(F)$).
- For a nonnegative matrix $M \in \mathbb{R}_{\ge 0}^{\mathcal{X} \times \mathcal{Y}}$, its *nonnegative rank* $\mathrm{rk}^+(M)$ is the minimum $r$ such that $M = \sum_{j=1}^r u_j v_j^\top$ with $u_j \in \mathbb{R}_{\ge 0}^{\mathcal{X}}$ and $v_j \in \mathbb{R}_{\ge 0}^{\mathcal{Y}}$. For $\varepsilon > 0$, the *$\varepsilon$-approximate nonnegative rank* is $\mathrm{rk}^+_\varepsilon(M) := \min \{ \mathrm{rk}^+(N) : N \in \mathbb{R}_{\ge 0}^{\mathcal{X} \times \mathcal{Y}},\; \|M - N\|_\infty \le \varepsilon \}$.

### 1.2 Background, Main Theorems, and Honest Scope Statement

Prior to this work, the only superpolynomial separation between adjacent constant-ambiguity classes was the base case $k = 1$ vs $k = 2$, established by Göös, Kiefer, and Yuan (*ICALP 2022*, `arXiv:2109.09155`, hereafter **GKY22**, Theorem 2): there exist $M$-state UFAs $L_1, L_2$ (whose union is a $2$-ambiguous NFA of size $2M$) such that $uns(L_1 \cup L_2) = M^{\tilde{\Omega}(\log M)}$. For **every $k \ge 2$**, no superpolynomial separation was known between $k$-ambiguous and $(k+1)$-ambiguous NFAs, nor between $\mathrm{U}_k$ and $\mathrm{U}_{k+1}$ in communication complexity; moreover, for approximate nonnegative rank of total Boolean matrices, GKY22 Theorem 5 separated only $\mathrm{rk}^+_{1/4}$ from $\mathrm{rk}^+_{10^{-5}}$.

We resolve the constant-ambiguity fine-structure hierarchy unconditionally at the **superpolynomial (quasipolynomial) level for every fixed $k \ge 1$**, obtain a **tight-up-to-polylogarithmic-factors quadratic separation** in $k$-ambiguous communication complexity for every fixed $k \ge 1$, and establish an **infinite sharp threshold hierarchy** for approximate nonnegative rank of total Boolean matrices.

> **Theorem 1 (Strict Constant-Ambiguity Hierarchy for NFAs, All Fixed $k \ge 1$).**
> *There exists a universal constant $c > 0$ such that for every fixed integer $k \ge 1$ and every sufficiently large integer $M \ge M_0(k)$, there exists a binary regular language $L_{k, M} \subseteq \{0, 1\}^*$ satisfying:*
> 1. *(Upper bound)* $L_{k, M}$ *is recognized by a single-initial, $\varepsilon$-free $(k+1)$-ambiguous NFA (obtained by merging the start states of $k+1$ UFAs) having at most $M$ states, so $ns_{k+1}(L_{k, M}) \le M$.*
> 2. *(Lower bound)* *Every $k$-ambiguous NFA (even with multiple initial states) recognizing $L_{k, M}$ has at least*
> $$ns_k(L_{k, M}) \;\ge\; M^{\frac{c}{(k+1)^3} \cdot \frac{\log_2 M}{(\log_2 \log_2 M)^3}} \;=\; M^{\tilde{\Omega}_k(\log M)}$$
> *states.*
>
> *(Remark: Taking $L_{k,M} \cdot 0^*$ gives an infinite binary regular language with identical asymptotic bounds; moreover, the lower bound remains superpolynomial $M^{\omega(1)}$ even for slowly growing ambiguity $k = o\!\left((\log M)^{1/3}/\log\log M\right)$.)*

> **Theorem 2 (Near-Optimal Constant-Ambiguity Hierarchy in Communication Complexity).**
> *For every fixed integer $k \ge 1$ and every sufficiently large $m \in \mathbb{N}$, there exists a total two-party Boolean function $F_{k, m} : \{0, 1\}^L \times \{0, 1\}^L \to \{0, 1\}$ such that*
> $$\mathrm{U}_{k+1}(F_{k, m}) \;\le\; m \qquad \text{and} \qquad \mathrm{U}_k(F_{k, m}) \;=\; \Omega\!\left(\frac{m^2}{(k+1)^3 (\log_2 m)^3}\right) \;=\; \tilde{\Omega}_k(m^2).$$
> *This matches the upper bound $\mathrm{U}_k(F) \le \mathrm{D}(F) = O(k \cdot \mathrm{U}_{k+1}(F)^2)$ of Karchmer–Newman–Saks–Wigderson (1994) up to polylogarithmic factors.*

> **Theorem 3 (Infinite Sharp Threshold Hierarchy for Approximate Nonnegative Rank).**
> *For every fixed integer $k \ge 1$, every constant $\gamma \in \left(0, \frac{k}{2(k+1)}\right)$, and every sufficiently large $m \in \mathbb{N}$, there exists a total Boolean matrix $M_{k, m} \in \{0, 1\}^{D \times D}$ such that*
> $$\mathrm{rk}^+_{\frac{k}{2(k+1)}}(M_{k, m}) \;\le\; m \qquad \text{and} \qquad \mathrm{rk}^+_{\frac{k}{2(k+1)} - \gamma}(M_{k, m}) \;\ge\; m^{\Omega\!\left(\frac{\gamma^2 \log_2 m}{(k+1)^3 (\log_2 \log_2 m)^3}\right)}.$$
> *In particular, already at $k = 1$, this sharpens GKY22 Theorem 5 ($\frac{1}{4}$ vs $10^{-5}$) to the exact threshold $\frac{1}{4}$ vs $\frac{1}{4} - \gamma$ for every $\gamma > 0$, and generalizes it to the infinite sequence of sharp thresholds $\frac{1}{4}, \frac{1}{3}, \frac{3}{8}, \frac{2}{5}, \dots, \frac{k}{2(k+1)} \to \frac{1}{2}$.*

**Honest Scope & Remaining Open Problem:** While Theorems 1–3 unconditionally resolve the fine-structure separation between ambiguity $k$ and ambiguity $k+1$ for **every fixed $k \ge 1$** at the quasipolynomial scale $M^{\tilde{\Omega}_k(\log M)}$ (strictly surpassing GKY22's $k=1$ vs $k=2$ result), `TR00-076` §5 notes that *"At best one could show exponential differences between the number of states for ambiguity $k$ and the number of states for ambiguity $k+1$."* Closing the gap between $M^{\tilde{\Omega}_k(\log M)}$ and $2^{\Omega(M)}$ for automata (even at $k=1$ vs $k=2$, or for UFA complementation) remains open. As explained in §5, `KNSW94` (`TR00-076` Theorem 1(c)) proves an inherent $M^{O(k \log M)}$ barrier for **all** single-cut two-party communication complexity lower bounds, so surpassing quasipolynomial bounds for automata will require genuinely multi-cut techniques.

---

## 2. Preliminaries and Single Cited Lifting Result

### 2.1 Conjunctions, Unambiguous DNFs, and Conical Juntas

Over Boolean variables $z = (z_1, \dots, z_N) \in \{0, 1\}^N$:
- A *conjunction* $C : \{0, 1\}^N \to \{0, 1\}$ is a product of literals $\bigwedge_{u \in P} z_u \wedge \bigwedge_{v \in Q} (1 - z_v)$ for subsets $P, Q \subseteq [N]$ (if $P \cap Q \neq \emptyset$, then $C \equiv 0$; if $P = Q = \emptyset$, then $C \equiv 1$). Its *width* is $w(C) := |P \cup Q|$.
- A DNF $D = \bigvee_{\alpha} C_\alpha$ is *unambiguous* if for every $z \in \{0, 1\}^N$, at most one term $C_\alpha(z) = 1$.
- A function $h : \{0, 1\}^N \to \mathbb{R}_{\ge 0}$ is a *conical $d$-junta* if it can be written as a nonnegative linear combination $h = \sum_{C} w_C C$ of conjunctions $C$ of width at most $d$, with $w_C \ge 0$. (Equivalently, a nonnegative linear combination of nonnegative $d$-juntas, since every nonnegative $d$-junta decomposes as a nonnegative combination of width-$d$ conjunctions.)
- For $\theta > 0$, $\deg^+_\theta(f)$ denotes the least integer $d \ge 0$ for which there exists a conical $d$-junta $h$ satisfying $|h(z) - f(z)| \le \theta$ for all $z \in \{0, 1\}^N$.

### 2.2 Inner-Product Gadget and the Junta Theorem (`GLMWZ16`)

Let $g : \{0, 1\}^b \times \{0, 1\}^b \to \{0, 1\}$ be the inner-product gadget $g(x, y) := \langle x, y \rangle \bmod 2 = \bigoplus_{q=1}^b (x_q \wedge y_q)$. For $N \ge 1$, define $g^N : (\{0, 1\}^b)^N \times (\{0, 1\}^b)^N \to \{0, 1\}^N$ by $g^N(X, Y) := (g(X_1, Y_1), \dots, g(X_N, Y_N))$. For any $z \in \{0, 1\}^N$, let $U_z$ denote the uniform probability distribution over the fiber $(g^N)^{-1}(z)$. For any combinatorial rectangle $R \subseteq (\{0, 1\}^b)^N \times (\{0, 1\}^b)^N$, define its fiber-acceptance function
$$\mathrm{acc}_R(z) \;:=\; \mathbb{E}_{(X, Y) \sim U_z}\!\left[\mathbf{1}_R(X, Y)\right] \;=\; \frac{|R \cap (g^N)^{-1}(z)|}{|(g^N)^{-1}(z)|}.$$

Our entire lifting pipeline (for Theorems 1, 2, and 3 alike) relies on **one single published theorem**, cited verbatim from Göös, Lovett, Meka, Watson, and Zuckerman, *"Rectangles Are Nonnegative Juntas"*, *SIAM J. Comput.* **45**(5):1835–1869 (2016) (STOC 2015), Theorem 1 (pp. 1837, 1842):

> **Theorem (`GLMWZ16`, Theorem 1 — Junta Theorem).** *Assume ($\dagger$): $g(x, y) = \langle x, y \rangle \bmod 2$ on $\{0, 1\}^b \times \{0, 1\}^b$ with block length $b = b(N) \ge 100 \log_2 N$. Then there exist universal constants $C_1 \ge 1$ and $c_1, c_2 > 0$ such that for any integer $d \ge 0$ and any rectangle $R \subseteq (\{0, 1\}^b)^N \times (\{0, 1\}^b)^N$, there exists a conical $d$-junta $h_R : \{0, 1\}^N \to \mathbb{R}_{\ge 0}$ satisfying, for all $z \in \{0, 1\}^N$,*
> $$(1 - \delta_1)\, h_R(z) - \delta_2 \;\le\; \mathrm{acc}_R(z) \;\le\; (1 + \delta_1)\, h_R(z) + \delta_2,$$
> *where $\delta_1 := C_1 \cdot 2^{-c_1 b}$ and $\delta_2 := 2^{-c_2 d b}$.*

*(Note: In `GLMWZ16` §2.3–2.4, pp. 1845–1848, the proof achieves $c_1 = 1/100$ and $c_2 = 1/20$, and we use only the symmetric two-sided form explicitly stated in Theorem 1 above.)*

---

## 3. Query-Complexity Lower Bounds via the $t$-Zero Mixture and $r$-Tensor Dual

### 3.1 Binary Encoding of `Tribes-List` ($\mathrm{TL}_s$)

Fix a power of two $s = 2^\ell$ ($\ell \ge 1$). Following Göös–Jayram–Pitassi–Watson (2018), define the Boolean function $\mathrm{TL}_s : \{0, 1\}^{N_0} \to \{0, 1\}$ on an $s \times s$ matrix of cells $(i, j) \in [s] \times [s]$, where each cell $M_{i, j}$ is encoded by $2 + (s - 1)\ell$ bits:
1. a **value bit** $m_{i, j} \in \{0, 1\}$,
2. a **flag bit** $f_{i, j} \in \{0, 1\}$, and
3. a **pointer list** $p_{i, j} \in \{0, 1\}^{(s - 1)\ell}$ encoding a map $\pi : [s] \setminus \{j\} \to [s]$ using the canonical bijection $\{0, 1\}^\ell \leftrightarrow [s]$ (since $s = 2^\ell$, every binary string of length $(s - 1)\ell$ encodes a valid map $\pi$).

The total input length is
$$N_0 \;=\; s^2 \big(2 + (s - 1)\ell\big) \;=\; \Theta(s^3 \log s).$$
For each triple $(j, i, \pi)$ with $j \in [s]$, $i \in [s]$, and $\pi : [s] \setminus \{j\} \to [s]$, define the bit-level conjunction $T_{j, i, \pi} : \{0, 1\}^{N_0} \to \{0, 1\}$ enforcing:
- $m_{i', j} = 1$ for all $i' \in [s]$ ($s$ bits);
- $f_{i', j} = 0$ for all $1 \le i' < i$ ($i - 1$ bits);
- $f_{i, j} = 1$ ($1$ bit);
- $p_{i, j} = \mathrm{enc}(\pi)$ ($(s - 1)\ell$ bits);
- $m_{\pi(j'), j'} = 0$ for all $j' \in [s] \setminus \{j\}$ ($s - 1$ bits).

Define $\mathrm{TL}_s := \bigvee_{j, i, \pi} T_{j, i, \pi}$.

> **Lemma 1 (Exact Unambiguous DNF for $\mathrm{TL}_s$).**
> *The DNF $\mathrm{TL}_s = \bigvee_{j, i, \pi} T_{j, i, \pi}$ is unambiguous, has exactly $s^{s + 1}$ terms, and every term $T_{j, i, \pi}$ queries pairwise distinct bits with exact width*
> $$w(T_{j, i, \pi}) \;=\; (2 + \ell) s + i - \ell - 1 \;\le\; (3 + \ell) s - \ell - 1.$$

*Proof.* The queried bit indices are pairwise distinct: value bits in column $j$, flag bits in column $j$, pointer bits in cell $(i, j)$, and value bits in distinct columns $j' \neq j$. Thus $w(T_{j, i, \pi}) = s + (i - 1) + 1 + (s - 1)\ell + (s - 1) = (2 + \ell)s + i - \ell - 1 \le (3 + \ell)s - \ell - 1$, and there are $s \cdot s \cdot s^{s - 1} = s^{s + 1}$ terms. For unambiguity, suppose an input $M \in \{0, 1\}^{N_0}$ satisfies both $T_{j_1, i_1, \pi_1}$ and $T_{j_2, i_2, \pi_2}$:
- If $j_1 \neq j_2$, then $T_{j_1, i_1, \pi_1}$ enforces $m_{\pi_1(j_2), j_2} = 0$, contradicting $m_{i', j_2} = 1$ for all $i' \in [s]$ enforced by $T_{j_2, i_2, \pi_2}$. Hence $j_1 = j_2 =: j$.
- If $i_1 \neq i_2$, assume without loss of generality $i_1 < i_2$. Then $T_{j, i_1, \pi_1}$ enforces $f_{i_1, j} = 1$ whereas $T_{j, i_2, \pi_2}$ enforces $f_{i_1, j} = 0$, a contradiction. Hence $i_1 = i_2 =: i$.
- Finally, both terms enforce $p_{i, j} = \mathrm{enc}(\pi_1) = \mathrm{enc}(\pi_2)$, so $\pi_1 = \pi_2$. $\square$

### 3.2 The $t$-Zero Distribution $Y_t$ and the Exact Mixture $W$

Define three special cell values in $\{0, 1\}^{2 + (s - 1)\ell}$:
$$\mathbf{0}_\perp := (0, 0, 0^{(s-1)\ell}), \qquad \mathbf{1}_\perp := (1, 0, 0^{(s-1)\ell}), \qquad \mathbf{1}_\pi := (1, 1, \mathrm{enc}(\pi)).$$
Fix any integer $t$ with $2 \le t \le s$. Define three probability distributions $X, Y_t, Z$ over $\{0, 1\}^{N_0}$:
- **$X$ (supported on $\mathrm{TL}_s^{-1}(0)$):** Independently for each column $j \in [s]$, choose a uniformly random row $r_j \in [s]$; set cell $(r_j, j) := \mathbf{0}_\perp$ and all other cells $(i, j)$ ($i \neq r_j$) to $\mathbf{1}_\perp$. Every column has a cell with $m_{r_j, j} = 0$, so no term $T_{j, i, \pi}$ is satisfied; thus $\mathrm{TL}_s(X) = 0$ always.
- **$Y_t$ (supported on $\mathrm{TL}_s^{-1}(0)$):** Choose a uniformly random column $j^* \in [s]$. In column $j^*$, choose a uniformly random $t$-element subset $A \subseteq [s]$ ($|A| = t$) and set cell $(i, j^*) := \mathbf{0}_\perp$ for $i \in A$ and $\mathbf{1}_\perp$ for $i \notin A$. Independently in each column $j \neq j^*$, choose a uniformly random row $r_j \in [s]$ and set $(r_j, j) := \mathbf{0}_\perp$ and $(i, j) := \mathbf{1}_\perp$ for $i \neq r_j$. Since $t \ge 1$, every column has at least one cell with $m_{i, j} = 0$, so $\mathrm{TL}_s(Y_t) = 0$ always.
- **$Z$ (supported on $\mathrm{TL}_s^{-1}(1)$):** Sample $X$ (with row vector $(r_1, \dots, r_s)$) and independently choose a uniformly random column $j^* \in [s]$; replace cell $(r_{j^*}, j^*)$ by $\mathbf{1}_\pi$, where $\pi(j') := r_{j'}$ for all $j' \in [s] \setminus \{j^*\}$. Then column $j^*$ has $m_{i, j^*} = 1$ for all $i \in [s]$, $f_{i, j^*} = 0$ for all $i < r_{j^*}$, $f_{r_{j^*}, j^*} = 1$, $p_{r_{j^*}, j^*} = \mathrm{enc}(\pi)$, and $m_{\pi(j'), j'} = m_{r_{j'}, j'} = 0$ for all $j' \neq j^*$; hence $T_{j^*, r_{j^*}, \pi}(Z) = 1$, so $\mathrm{TL}_s(Z) = 1$ always.

Define the convex-combination probability distribution
$$W \;:=\; \frac{1}{t}\, Y_t \;+\; \frac{t - 1}{t}\, Z.$$

> **Lemma 2 (Exact Bit-Level Conjunction Inequality).**
> *For every $2 \le t \le s$ and every bit-level conjunction $C : \{0, 1\}^{N_0} \to \{0, 1\}$ of width $w(C)$,*
> $$\Pr[C(W) = 1] \;\ge\; \left(1 - \frac{(t - 1)\, w(C)}{s(s - 1)}\right) \Pr[C(X) = 1].$$

*Proof.* If $C \equiv 0$ the inequality is trivial ($0 \ge 0$). Otherwise let $S(C) \subseteq [s] \times [s]$ be the set of cells from which $C$ reads at least one bit; clearly $|S(C)| \le w(C)$. For each $(i, j) \in S(C)$, let $C_{i, j}$ be the sub-conjunction of $C$ on the bits of cell $(i, j)$, and let $A_{i, j} := \{ v \in \{\mathbf{0}_\perp, \mathbf{1}_\perp\} : C_{i, j}(v) = 1 \}$. For every choice $\tau = (\tau_{i, j})_{(i, j) \in S(C)} \in \prod_{(i, j) \in S(C)} A_{i, j}$ (if $S(C) = \emptyset$, there is a single empty tuple $\tau$ giving $C_\tau \equiv 1$), define the *cell-level completion*
$$C_\tau(M) \;:=\; \prod_{(i, j) \in S(C)} \mathbf{1}\big[M_{i, j} = \tau_{i, j}\big].$$
Observe three immediate properties of the family $\{C_\tau\}$:
1. The functions $C_\tau$ are pairwise disjoint (if $\tau \neq \tau'$, they require distinct values $\mathbf{0}_\perp \neq \mathbf{1}_\perp$ at some cell).
2. For every $M \in \{0, 1\}^{N_0}$, $C_\tau(M) = 1 \implies C(M) = 1$ (since $\tau_{i, j} \in A_{i, j}$ satisfies $C_{i, j}$ for every $(i, j) \in S(C)$). Hence $C(M) \ge \sum_\tau C_\tau(M)$ for **every** $M \in \{0, 1\}^{N_0}$ (in particular on $\mathrm{supp}(Z)$).
3. On $\mathrm{supp}(X) \cup \mathrm{supp}(Y_t)$, every cell belongs to $\{\mathbf{0}_\perp, \mathbf{1}_\perp\}$, so $C(M) = \sum_\tau C_\tau(M)$ holds with **equality**.

Therefore it suffices to prove for every individual cell-level completion $C' = C_\tau$ that
$$\Pr[C'(W) = 1] \;\ge\; \left(1 - \frac{(t - 1)\, |S(C)|}{s(s - 1)}\right) \Pr[C'(X) = 1].$$
For each column $j \in [s]$, let $a_j := |\{ i : (i, j) \in S(C),\; \tau_{i, j} = \mathbf{0}_\perp \}|$ and $b_j := |\{ i : (i, j) \in S(C),\; \tau_{i, j} = \mathbf{1}_\perp \}|$, so $\sum_{j=1}^s (a_j + b_j) = |S(C)|$. Set $a := \sum_{j=1}^s a_j$ and $b := \sum_{j=1}^s b_j$.

If $a_j \ge 2$ or $b_j = s$ for any column $j$, then $\Pr[C'(X) = 1] = 0$ and the bound holds trivially ($\Pr[C'(W)=1] \ge 0$). Assume henceforth that $a_j \in \{0, 1\}$ and $0 \le b_j \le s - 1$ for every $j \in [s]$ (with $a_j + b_j \le s$). Then $\Pr[C'(X) = 1] = \prod_{j=1}^s p_j > 0$, where $p_j = \frac{1}{s}$ if $a_j = 1$ and $p_j = \frac{s - b_j}{s}$ if $a_j = 0$.

- **Exact evaluation on $Y_t$:** Condition on the column $j^* = j$ receiving $t$ entries of $\mathbf{0}_\perp$. Every column $j' \neq j$ has the exact same independent distribution as in $X$, contributing $\prod_{j' \neq j} p_{j'}$. In column $j$:
  - If $a_j = 1$, the $t$-subset $A \subseteq [s]$ must contain the unique $\mathbf{0}_\perp$-cell of $C'$ in column $j$ and avoid its $b_j$ disjoint $\mathbf{1}_\perp$-cells, leaving $s - 1 - b_j$ cells from which to pick the remaining $t - 1$ elements of $A$:
    $$\Pr[C'_j(Y_t) = 1 \mid j^* = j] \;=\; \frac{\binom{s - 1 - b_j}{t - 1}}{\binom{s}{t}} \;=\; \frac{t}{s} \cdot \frac{\binom{s - 1 - b_j}{t - 1}}{\binom{s - 1}{t - 1}} \;=\; p_j \cdot t \cdot \frac{\binom{s - 1 - b_j}{t - 1}}{\binom{s - 1}{t - 1}},$$
    using the convention $\binom{m}{q} = 0$ whenever $m < q$.
  - If $a_j = 0$, all $t$ elements of $A$ must avoid the $b_j$ specified $\mathbf{1}_\perp$-cells:
    $$\Pr[C'_j(Y_t) = 1 \mid j^* = j] \;=\; \frac{\binom{s - b_j}{t}}{\binom{s}{t}} \;=\; \frac{s - b_j}{s} \cdot \frac{\binom{s - 1 - b_j}{t - 1}}{\binom{s - 1}{t - 1}} \;=\; p_j \cdot 1 \cdot \frac{\binom{s - 1 - b_j}{t - 1}}{\binom{s - 1}{t - 1}}$$
    (note that when $s - b_j < t$, equivalently $s - 1 - b_j < t - 1$, both sides equal $0$; otherwise $t\binom{s-b_j}{t} = (s-b_j)\binom{s-1-b_j}{t-1}$ and $t\binom{s}{t} = s\binom{s-1}{t-1}$).

  Thus in both cases ($a_j \in \{0, 1\}$),
  $$\frac{\Pr[C'(Y_t) = 1 \mid j^* = j]}{\Pr[C'(X) = 1]} \;=\; \big(1 + (t - 1) a_j\big) \cdot \frac{\binom{s - 1 - b_j}{t - 1}}{\binom{s - 1}{t - 1}}.$$
  Interpreting $\frac{\binom{s - 1 - b_j}{t - 1}}{\binom{s - 1}{t - 1}}$ as the probability that a uniformly random $(t - 1)$-subset $T$ of an $(s - 1)$-element ground set avoids a fixed $b_j$-element subset $B_j$, a union bound over the $t - 1$ elements of $T$ (each marginally uniform on the $(s - 1)$-element ground set) yields, unconditionally for all $0 \le b_j \le s - 1$ and $2 \le t \le s$,
  $$\frac{\binom{s - 1 - b_j}{t - 1}}{\binom{s - 1}{t - 1}} \;=\; 1 - \Pr[T \cap B_j \neq \emptyset] \;\ge\; 1 - \frac{(t - 1)\, b_j}{s - 1}.$$
  Since $1 \le 1 + (t - 1)a_j \le t$, multiplying gives
  $$\frac{\Pr[C'(Y_t) = 1 \mid j^* = j]}{\Pr[C'(X) = 1]} \;\ge\; 1 + (t - 1) a_j - \frac{t(t - 1)\, b_j}{s - 1}.$$
  Averaging uniformly over $j \in [s]$ yields
  $$\frac{\Pr[C'(Y_t) = 1]}{\Pr[C'(X) = 1]} \;\ge\; 1 + (t - 1)\frac{a}{s} - \frac{t(t - 1)\, b}{s(s - 1)}.$$

- **Exact evaluation on $Z$:** Sample $X$ and $j^* \in [s]$ independently, and form $Z$ by replacing cell $(r_{j^*}, j^*)$ with $\mathbf{1}_\pi \notin \{\mathbf{0}_\perp, \mathbf{1}_\perp\}$. Since every cell test of $C'$ checks equality with $\mathbf{0}_\perp$ or $\mathbf{1}_\perp$, we have $C'(Z) = 1$ if and only if $C'(X) = 1$ AND $(r_{j^*}, j^*) \notin S(C)$. Conditioned on $C'(X) = 1$, for each column $j$:
  - if $a_j = 1$, then $(r_j, j)$ is precisely the $\mathbf{0}_\perp$-cell of $C'$ in column $j$, so $(r_j, j) \in S(C)$;
  - if $a_j = 0$, then $(r_j, j)$ is distinct from all $b_j$ cells of $S(C)$ in column $j$ (where $X$ equals $\mathbf{1}_\perp$), so $(r_j, j) \notin S(C)$.
  Since $j^*$ is independent of $X$ and uniform on $[s]$,
  $$\frac{\Pr[C'(Z) = 1]}{\Pr[C'(X) = 1]} \;=\; \Pr[a_{j^*} = 0] \;=\; 1 - \frac{a}{s}.$$

- **Exact cancellation in $W = \frac{1}{t} Y_t + \frac{t - 1}{t} Z$:**
  $$\frac{\Pr[C'(W) = 1]}{\Pr[C'(X) = 1]} \;\ge\; \frac{1}{t}\!\left(1 + (t - 1)\frac{a}{s} - \frac{t(t - 1)\, b}{s(s - 1)}\right) + \frac{t - 1}{t}\!\left(1 - \frac{a}{s}\right) \;=\; 1 - \frac{(t - 1)\, b}{s(s - 1)} \;\ge\; 1 - \frac{(t - 1)\, |S(C)|}{s(s - 1)}.$$
  Summing over all completions $C_\tau$ and using $|S(C)| \le w(C)$ gives
  $$\Pr[C(W) = 1] \;\ge\; \sum_\tau \Pr[C_\tau(W) = 1] \;\ge\; \left(1 - \frac{(t - 1)\, w(C)}{s(s - 1)}\right) \sum_\tau \Pr[C_\tau(X) = 1] \;=\; \left(1 - \frac{(t - 1)\, w(C)}{s(s - 1)}\right) \Pr[C(X) = 1]. \quad \square$$

### 3.3 The Multilinear Ring Identity and $r$-Tensor Dual Functional

> **Lemma 3 (Multilinear Ring Identity).**
> *For every integer $r \ge 2$ and all real numbers $\alpha_1, \dots, \alpha_r, \omega_1, \dots, \omega_r$,*
> $$\prod_{i=1}^r \omega_i \;-\; \sum_{i=1}^r \omega_i \prod_{j \neq i} \alpha_j \;+\; (r - 1) \prod_{i=1}^r \alpha_i \;=\; \sum_{\substack{S \subseteq [r] \\ |S| \ge 2}} \prod_{i \in S} (\omega_i - \alpha_i) \prod_{j \notin S} \alpha_j.$$
> *Consequently, whenever $0 \le \alpha_i \le \omega_i$ for all $i \in [r]$,*
> $$-(r - 1) \prod_{i=1}^r \alpha_i \;+\; \sum_{i=1}^r \omega_i \prod_{j \neq i} \alpha_j \;-\; \prod_{i=1}^r \omega_i \;\le\; 0.$$

*Proof.* Write $\omega_i = \alpha_i + (\omega_i - \alpha_i)$ and expand the product:
$$\prod_{i=1}^r \omega_i \;=\; \sum_{S \subseteq [r]} \prod_{i \in S} (\omega_i - \alpha_i) \prod_{j \notin S} \alpha_j.$$
Separating the $|S| = 0$ term ($\prod_{j=1}^r \alpha_j$) and the $|S| = 1$ terms ($\sum_{i=1}^r (\omega_i - \alpha_i)\prod_{j \neq i} \alpha_j = \sum_{i=1}^r \omega_i \prod_{j \neq i} \alpha_j - r \prod_{j=1}^r \alpha_j$), we obtain
$$\sum_{|S| \ge 2} \prod_{i \in S} (\omega_i - \alpha_i) \prod_{j \notin S} \alpha_j \;=\; \prod_{i=1}^r \omega_i - \prod_{j=1}^r \alpha_j - \left(\sum_{i=1}^r \omega_i \prod_{j \neq i} \alpha_j - r \prod_{j=1}^r \alpha_j\right) \;=\; \prod_{i=1}^r \omega_i - \sum_{i=1}^r \omega_i \prod_{j \neq i} \alpha_j + (r - 1)\prod_{i=1}^r \alpha_i.$$
When $0 \le \alpha_i \le \omega_i$ for all $i$, every factor $\omega_i - \alpha_i \ge 0$ and $\alpha_j \ge 0$, so the right-hand side is $\ge 0$; negating yields the inequality. $\square$

For any integer $r \ge 2$, define the $r$-fold OR function $\mathrm{TL}_s^{\vee r} : (\{0, 1\}^{N_0})^r \to \{0, 1\}$ by
$$\mathrm{TL}_s^{\vee r}\big(z^{(1)}, \dots, z^{(r)}\big) \;:=\; \bigvee_{p=1}^r \mathrm{TL}_s\big(z^{(p)}\big).$$
Let $c \in (0, 1)$ and $2 \le t \le s$ satisfy $1 - \frac{(t - 1) d}{s(s - 1)} \ge c$. Define the signed measure $\Psi_0$ on $(\{0, 1\}^{N_0})^r$ by
$$\Psi_0 \;:=\; -(r - 1) c^r\, X^{\otimes r} \;+\; c^{r - 1} \sum_{p=1}^r X^{\otimes(p-1)} \otimes W \otimes X^{\otimes(r-p)} \;-\; W^{\otimes r}.$$

> **Corollary 3.1 (Non-Positivity of $\Psi_0$ on Conical $d$-Juntas).**
> *If $2 \le t \le s$ and $c \in (0, 1)$ satisfy $1 - \frac{(t - 1) d}{s(s - 1)} \ge c$, then $\langle \Psi_0, h \rangle \le 0$ for every conical $d$-junta $h : (\{0, 1\}^{N_0})^r \to \mathbb{R}_{\ge 0}$.*

*Proof.* By linearity and nonnegativity of the weights $w_C \ge 0$ in $h = \sum_C w_C C$, it suffices to check $\langle \Psi_0, C \rangle \le 0$ for every conjunction $C$ of width $\le d$ over $(\{0, 1\}^{N_0})^r$. Factor $C(z^{(1)}, \dots, z^{(r)}) = \prod_{p=1}^r C_p(z^{(p)})$, where each $C_p$ is a conjunction on $\{0, 1\}^{N_0}$ of width $w(C_p) \le w(C) \le d$. Set $\alpha_p := c \cdot \Pr[C_p(X) = 1]$ and $\omega_p := \Pr[C_p(W) = 1]$. By Lemma 2 and the hypothesis on $c$, we have $0 \le \alpha_p \le \omega_p$ for every $p \in [r]$. Because the $r$ blocks are mutually independent in every product distribution of $\Psi_0$:
$$\langle \Psi_0, C \rangle \;=\; -(r - 1)\prod_{p=1}^r \alpha_p \;+\; \sum_{p=1}^r \omega_p \prod_{q \neq p} \alpha_q \;-\; \prod_{p=1}^r \omega_p \;\le\; 0$$
by Lemma 3. $\square$

### 3.4 Query Lower Bounds for $[1, k]$-Valued and Sharp-Threshold Conical Juntas

> **Theorem 4 (Query Lower Bound for $[1, k]$-Valued Conical Juntas).**
> *Let $k \ge 1$, $r := k + 1 \ge 2$, $t := 2r$, and let $s = 2^\ell \ge t$. Set*
> $$d \;:=\; \left\lfloor \frac{s(s - 1)}{8 r^3} \right\rfloor \qquad \text{and} \qquad \varepsilon \;:=\; \frac{1}{8 r} \;=\; \frac{1}{8(k + 1)}.$$
> *Then no conical $d$-junta $h : (\{0, 1\}^{N_0})^r \to \mathbb{R}_{\ge 0}$ satisfies both:*
> - $h(z) \in [0, \varepsilon]$ *for all $z \in (\mathrm{TL}_s^{\vee r})^{-1}(0)$, and*
> - $h(z) \in [1 - \varepsilon,\, k + \varepsilon]$ *for all $z \in (\mathrm{TL}_s^{\vee r})^{-1}(1)$.*

*Proof.* Set $c := 1 - \frac{1}{4 r^2} \in (0, 1)$. Since $t - 1 = 2r - 1 < 2r$, we have
$$\frac{(t - 1) d}{s(s - 1)} \;\le\; \frac{2r}{s(s - 1)} \cdot \frac{s(s - 1)}{8 r^3} \;=\; \frac{1}{4 r^2},$$
so $1 - \frac{(t - 1) d}{s(s - 1)} \ge c$. Suppose for contradiction that such a conical $d$-junta $h$ exists. By Corollary 3.1, $\langle \Psi_0, h \rangle \le 0$. We lower-bound each of the three terms of $\langle \Psi_0, h \rangle$:
1. Every sample from $X^{\otimes r}$ lies in $(\mathrm{TL}_s^{\vee r})^{-1}(0)$, so $\mathbb{E}[h(X^{\otimes r})] \le \varepsilon$, giving $-(r - 1) c^r\, \mathbb{E}[h(X^{\otimes r})] \ge -(r - 1) c^r \varepsilon$.
2. For each $p \in [r]$, expand $W = \frac{1}{t} Y_t + \frac{t - 1}{t} Z$. Since $h \ge 0$ everywhere and every sample from $X^{\otimes(p-1)} \otimes Z \otimes X^{\otimes(r-p)}$ lies in $(\mathrm{TL}_s^{\vee r})^{-1}(1)$ (where $h \ge 1 - \varepsilon$),
   $$\mathbb{E}\big[h(X^{\otimes(p-1)}, W, X^{\otimes(r-p)})\big] \;\ge\; \frac{t - 1}{t}(1 - \varepsilon).$$
3. On $W^{\otimes r} = (\frac{1}{t} Y_t + \frac{t - 1}{t} Z)^{\otimes r}$, every sample has $h(z) \le \max(\varepsilon, k + \varepsilon) = (r - 1) + \varepsilon$, so $-\mathbb{E}[h(W^{\otimes r})] \ge -(r - 1) - \varepsilon$.

Summing the three bounds yields
$$0 \;\ge\; \langle \Psi_0, h \rangle \;\ge\; r c^{r - 1} \frac{t - 1}{t}(1 - \varepsilon) - (r - 1) c^r \varepsilon - (r - 1) - \varepsilon.$$
By Bernoulli's inequality, $c^{r - 1} = \left(1 - \frac{1}{4 r^2}\right)^{r - 1} \ge 1 - \frac{r - 1}{4 r^2} > 1 - \frac{1}{4 r}$. Since $\frac{t - 1}{t} = 1 - \frac{1}{2 r}$,
$$r c^{r - 1} \frac{t - 1}{t} \;>\; r\!\left(1 - \frac{1}{4 r}\right)\!\left(1 - \frac{1}{2 r}\right) \;>\; r\!\left(1 - \frac{3}{4 r}\right) \;=\; r - \frac{3}{4}.$$
Moreover, the total coefficient multiplying $-\varepsilon$ is
$$(r - 1) c^r + r c^{r - 1} \frac{t - 1}{t} + 1 \;<\; (r - 1) + r + 1 \;=\; 2 r.$$
Therefore,
$$0 \;>\; \left(r - \frac{3}{4}\right) - (r - 1) - 2 r \varepsilon \;=\; \frac{1}{4} - 2 r \varepsilon \;=\; 0,$$
a contradiction. $\square$

> **Theorem 5 (Query Lower Bound for Sharp-Threshold Approximate Conical Juntas).**
> *Let $k \ge 1$, $r := k + 1 \ge 2$, and $\gamma' \in \left(0, \frac{k}{2(k + 1)}\right)$. Set $\theta := \frac{k}{2(k + 1)} - \gamma' = \frac{r - 1}{2 r} - \gamma' > 0$, $t := \left\lceil \frac{2 r}{\gamma'} \right\rceil$, and let $s = 2^\ell \ge t$. Setting*
> $$d \;:=\; \left\lfloor \frac{\gamma'\, s(s - 1)}{2 r^2 t} \right\rfloor,$$
> *we have $\deg^+_\theta(\mathrm{TL}_s^{\vee r}) > d$.*

*Proof.* Set $c := 1 - \frac{\gamma'}{2 r^2} \in (0, 1)$. Then $\frac{(t - 1) d}{s(s - 1)} \le \frac{t d}{s(s - 1)} \le \frac{\gamma'}{2 r^2}$ (strict when $d \ge 1$), so $1 - \frac{(t - 1) d}{s(s - 1)} \ge c$. Suppose for contradiction that a conical $d$-junta $h$ satisfies $|h(z) - \mathrm{TL}_s^{\vee r}(z)| \le \theta$ for all $z \in (\{0, 1\}^{N_0})^r$ (so $0 \le h(z) \le \theta$ on $0$-inputs and $1 - \theta \le h(z) \le 1 + \theta$ on $1$-inputs). By Corollary 3.1, $\langle \Psi_0, h \rangle \le 0$. Bounding the three terms using $c^r < 1$, $h \ge 0$, and $h(z) \le 1 + \theta$ everywhere:
1. $-(r - 1) c^r \mathbb{E}[h(X^{\otimes r})] \ge -(r - 1)\theta$;
2. $c^{r - 1} \sum_{p=1}^r \mathbb{E}[h(X^{\otimes(p-1)}, W, X^{\otimes(r-p)})] \ge r c^{r - 1} \frac{t - 1}{t}(1 - \theta)$;
3. $-\mathbb{E}[h(W^{\otimes r})] \ge -(1 + \theta)$.

By Bernoulli's inequality, $c^{r - 1} \ge 1 - \frac{(r - 1)\gamma'}{2 r^2} > 1 - \frac{\gamma'}{2 r}$, and by definition of $t$, $\frac{t - 1}{t} = 1 - \frac{1}{t} \ge 1 - \frac{\gamma'}{2 r}$. Hence
$$r c^{r - 1} \frac{t - 1}{t} \;>\; r\!\left(1 - \frac{\gamma'}{2 r}\right)^2 \;>\; r\!\left(1 - \frac{\gamma'}{r}\right) \;=\; r - \gamma'.$$
Substituting into $0 \ge \langle \Psi_0, h \rangle$ and using $r - 1 - 2 r \theta = 2 r \gamma'$ gives
$$0 \;>\; (r - \gamma')(1 - \theta) - (r - 1)\theta - (1 + \theta) \;=\; (r - 1 - 2 r \theta) - \gamma'(1 - \theta) \;=\; (2 r - 1 + \theta)\gamma' \;>\; 0,$$
a contradiction since $r \ge 2$ and $\theta > 0$. $\square$

---

## 4. Lifting to NFAs, Communication Complexity, and Approximate Nonnegative Rank

Fix $k \ge 1$ and $r := k + 1$. For $s = 2^\ell \ge 2r$, recall $N_0 = s^2(2 + (s - 1)\ell)$ and set
$$N \;:=\; r N_0, \qquad b \;:=\; 100 \lceil \log_2 N \rceil.$$
Let $g : \{0, 1\}^b \times \{0, 1\}^b \to \{0, 1\}$ be the inner-product gadget $g(x, y) = \langle x, y \rangle \bmod 2$, so condition ($\dagger$) of `GLMWZ16` Theorem 1 holds. Define $F_s := \mathrm{TL}_s \circ g^{N_0} : \{0, 1\}^{b N_0} \times \{0, 1\}^{b N_0} \to \{0, 1\}$, and define the $r$-fold lifted OR function
$$F_{k, s}^{\vee} \;:=\; \mathrm{TL}_s^{\vee r} \circ g^N : \{0, 1\}^{b N} \times \{0, 1\}^{b N} \to \{0, 1\}, \qquad F_{k, s}^{\vee}\!\big(x^{(1)}\cdots x^{(r)},\, y^{(1)}\cdots y^{(r)}\big) \;=\; \bigvee_{p=1}^r F_s\!\big(x^{(p)}, y^{(p)}\big).$$
Define the finite (hence regular) binary language $L_{k, s} \subseteq \{0, 1\}^{2 b N}$ by
$$L_{k, s} \;:=\; \Big\{ X Y \in \{0, 1\}^{2 b N} \;\Big|\; X, Y \in \{0, 1\}^{b N},\; F_{k, s}^{\vee}(X, Y) = 1 \Big\}.$$

### 4.1 Upper Bound: Explicit Single-Initial $(k+1)$-Ambiguous NFA for $L_{k, s}$

> **Lemma 6 (Explicit Single-Initial $(k+1)$-Ambiguous NFA and $(k+1)$-Ambiguous Protocol).**
> *Let $w_{\max} := (3 + \ell) s - \ell - 1$. Then:*
> 1. *There is an $\varepsilon$-free, single-initial $(k+1)$-ambiguous NFA $\mathcal{A}_{k, s}$ recognizing $L_{k, s}$ with state count*
>    $$|\mathcal{A}_{k, s}| \;\le\; M_{k, s} \;:=\; 1 + (k + 1) \cdot s^{s + 1} \cdot (3 b N) \cdot 2^{w_{\max} b}.$$
> 2. *The function $F_s$ satisfies $\mathrm{Par}_1(F_s) \le P_s := s^{s + 1} \cdot 2^{w_{\max} b}$, whence $\kappa_{k+1}(F_{k, s}^{\vee}) \le (k + 1) P_s$ and $\mathrm{U}_{k+1}(F_{k, s}^{\vee}) \le \log_2((k + 1) P_s)$.*

*Proof.*
For each block $p \in [r]$ and each DNF term $T_{j, i, \pi}$ of $\mathrm{TL}_s$ (Lemma 1), let $u_1 < u_2 < \dots < u_w \in [N_0]$ ($w \le w_{\max}$) be the distinct bit indices queried by $T_{j, i, \pi}$, with required Boolean values $c_1, \dots, c_w \in \{0, 1\}$.

**Part 2 (Unambiguous protocol for $F_s$):** For each term $(j, i, \pi)$ and each string $\sigma = (\sigma_1, \dots, \sigma_w) \in (\{0, 1\}^b)^w$, define the rectangle $R_{j, i, \pi, \sigma} := A_{j, i, \pi, \sigma} \times B_{j, i, \pi, \sigma} \subseteq \{0, 1\}^{b N_0} \times \{0, 1\}^{b N_0}$, where
- $A_{j, i, \pi, \sigma} := \{ x \in (\{0, 1\}^b)^{N_0} : x_{u_q} = \sigma_q \text{ for all } q \in [w] \}$,
- $B_{j, i, \pi, \sigma} := \{ y \in (\{0, 1\}^b)^{N_0} : \langle \sigma_q, y_{u_q} \rangle \equiv c_q \pmod 2 \text{ for all } q \in [w] \}$.

Clearly $\bigcup R_{j, i, \pi, \sigma} = F_s^{-1}(1)$. These rectangles are pairwise disjoint: if $(x, y) \in R_{j, i, \pi, \sigma} \cap R_{j', i', \pi', \sigma'}$, then $g^{N_0}(x, y)$ satisfies both $T_{j, i, \pi}$ and $T_{j', i', \pi'}$, so $(j, i, \pi) = (j', i', \pi')$ by Lemma 1, and hence $\sigma_q = x_{u_q} = \sigma'_q$ for all $q \in [w]$. The total number of rectangles is at most $s^{s + 1} \cdot 2^{w_{\max} b} = P_s$. Lifting each rectangle of $F_s$ to coordinate $p \in [r]$ yields $(k + 1) P_s$ rectangles covering $(F_{k, s}^{\vee})^{-1}(1)$ with multiplicity at most $k + 1$ on every $1$-input (at most $1$ per block $p$).

**Part 1 (Single-initial $(k+1)$-ambiguous NFA $\mathcal{A}_{k, s}$):** For each branch $\beta = (p, j, i, \pi)$ ($p \in [r]$ and $(j, i, \pi)$ a term of $\mathrm{TL}_s$), construct a layered deterministic finite automaton $\mathcal{D}_\beta$ recognizing
$$L_\beta \;:=\; \big\{ X Y \in \{0, 1\}^{2 b N} \;\big|\; T_{j, i, \pi}\!\big(g^{N_0}(x^{(p)}, y^{(p)})\big) = 1 \big\}$$
as follows:
- States are partitioned into layers $t \in \{0, 1, \dots, 2 b N\}$; every transition advances $t \to t + 1$, so no word of length $\neq 2 b N$ has an accepting run.
- For $t \in \{0, \dots, b N\}$ (scanning $X = x^{(1)} \cdots x^{(r)}$), let $q(t) \in \{0, \dots, w b\}$ be the number of bits among the $w b$ bits of $\{x^{(p)}_{u_1}, \dots, x^{(p)}_{u_w}\}$ located at positions $\le t$. States at layer $t$ have the form $(\beta, t, \sigma)$ with $\sigma \in \{0, 1\}^{q(t)}$ recording those $q(t)$ bits. On reading bit $a \in \{0, 1\}$ at position $t + 1$, $\mathcal{D}_\beta$ appends $a$ to $\sigma$ if position $t + 1$ belongs to a relevant block $x^{(p)}_{u_q}$, and keeps $\sigma$ unchanged otherwise. The unique layer-$0$ state is $(\beta, 0, \varepsilon)$ (which has no incoming transitions). The number of states in layers $1 \le t \le b N$ is $\sum_{t=1}^{b N} 2^{q(t)} \le b N \cdot 2^{w b}$.
- For $t \in \{b N + 1, \dots, 2 b N\}$ (scanning $Y = y^{(1)} \cdots y^{(r)}$), states have the form $(\beta, t, \sigma, \mathrm{acc})$ where $\sigma \in \{0, 1\}^{w b}$ retains all $w$ recorded blocks $x^{(p)}_{u_1}, \dots, x^{(p)}_{u_w}$ and $\mathrm{acc} \in \{0, 1\}$ tracks the running inner product $\bmod 2$ of the current relevant block $u_q$ (initialized with $\mathrm{acc} = 0$ when transitioning out of layer $t = b N$, and $0$ outside relevant blocks). At position $t + 1$ inside the $m$-th bit of $y^{(p)}_{u_q}$ ($1 \le m \le b$), reading bit $a$ updates $\mathrm{acc}' := \mathrm{acc} \oplus (\sigma_{q, m} \cdot a)$; if $m < b$ it transitions to $(\beta, t + 1, \sigma, \mathrm{acc}')$; if $m = b$, it transitions to $(\beta, t + 1, \sigma, 0)$ **only if** $\mathrm{acc}' = c_q$ (otherwise there is no transition). Outside relevant blocks of $y^{(p)}$, it transitions to $(\beta, t + 1, \sigma, 0)$. The accepting states of $\mathcal{D}_\beta$ are $(\beta, 2 b N, \sigma, 0)$. The number of states in layers $b N + 1 \le t \le 2 b N$ is at most $b N \cdot 2 \cdot 2^{w b} = 2 b N \cdot 2^{w b}$.

Now form $\mathcal{A}_{k, s}$ by taking the disjoint union of layers $1 \le t \le 2 b N$ over all $(k + 1) s^{s + 1}$ branches $\beta$, and adding a single non-accepting initial state $q_0$ with transition $(q_0, a, q')$ whenever branch $\beta$ had transition $((\beta, 0, \varepsilon), a, q')$. Because the layer-$1$ states of distinct branches are disjoint and each $\mathcal{D}_\beta$ is deterministic from layer $1$ onward, the accepting runs of $\mathcal{A}_{k, s}$ on any word $w \in \{0, 1\}^*$ are in bijection with the branches $\beta = (p, j, i, \pi)$ such that $w \in L_\beta$. In particular:
- If $|w| \neq 2 b N$, $\mathcal{A}_{k, s}$ has $0$ accepting runs on $w$.
- If $w = XY \in \{0, 1\}^{2 b N}$, then for each $p \in [k + 1]$, Lemma 1 guarantees at most one $(j, i, \pi)$ with $w \in L_{(p, j, i, \pi)}$ (and one exists iff $F_s(x^{(p)}, y^{(p)}) = 1$). Hence $L(\mathcal{A}_{k, s}) = L_{k, s}$ and $\mathcal{A}_{k, s}$ has at most $k + 1$ accepting runs on every word.
- The total number of states is $|\mathcal{A}_{k, s}| \le 1 + (k + 1) s^{s + 1} (3 b N) 2^{w_{\max} b} = M_{k, s}$. $\square$

### 4.2 Lower Bound: From $k$-Ambiguous NFAs and Protocols to Conical Juntas

> **Lemma 7 (Middle-State Rectangle Cover of a $k$-Ambiguous NFA).**
> *For any $k$-ambiguous NFA $\mathcal{B} = (Q, \{0, 1\}, \delta, I, F_{\mathrm{acc}})$ recognizing $L_{k, s}$ (with arbitrary nonempty initial set $I \subseteq Q$ and no $\varepsilon$-transitions), we have $\kappa_k(F_{k, s}^{\vee}) \le |Q|$. Hence $ns_k(L_{k, s}) \ge \kappa_k(F_{k, s}^{\vee})$.*

*Proof.* For each state $q \in Q$, define the rectangle $R_q := A_q \times B_q \subseteq \{0, 1\}^{b N} \times \{0, 1\}^{b N}$, where
$$A_q \;:=\; \{ X \in \{0, 1\}^{b N} : \exists\, q_0 \in I,\; q_0 \xrightarrow{X} q \}, \qquad B_q \;:=\; \{ Y \in \{0, 1\}^{b N} : \exists\, f \in F_{\mathrm{acc}},\; q \xrightarrow{Y} f \}.$$
- If $F_{k, s}^{\vee}(X, Y) = 0$, then $XY \notin L_{k, s} = L(\mathcal{B})$, so no state $q$ can satisfy $(X, Y) \in R_q$ (concatenating $q_0 \xrightarrow{X} q$ and $q \xrightarrow{Y} f$ would give an accepting run on $XY$). Thus every $R_q \subseteq (F_{k, s}^{\vee})^{-1}(1)$.
- If $F_{k, s}^{\vee}(X, Y) = 1$, then $XY \in L(\mathcal{B})$, so there is at least one accepting run on $XY$; if its state after reading $X$ is $q^*$, then $(X, Y) \in R_{q^*}$, so $\sum_{q \in Q} \mathbf{1}_{R_q}(X, Y) \ge 1$. Moreover, for every distinct $q \in Q$ with $(X, Y) \in R_q$, there exists an accepting run of $\mathcal{B}$ on $XY$ occupying state $q$ at step $b N$; runs occupying distinct states at step $b N$ are distinct runs. Since $\mathcal{B}$ is $k$-ambiguous, there are at most $k$ distinct accepting runs on $XY$, so $\sum_{q \in Q} \mathbf{1}_{R_q}(X, Y) \le k$.

Hence the indexed family $(R_q)_{q \in Q}$ is a $k$-ambiguous cover of $(F_{k, s}^{\vee})^{-1}(1)$ of size $|Q|$ (with distinct-set count $\le |Q|$), proving $\kappa_k(F_{k, s}^{\vee}) \le |Q|$. $\square$

> **Lemma 8 (Lifting $k$-Ambiguous Rectangle Covers via `GLMWZ16` Theorem 1).**
> *Let $k \ge 1$, $r = k + 1$, and let $C_1 \ge 1$ and $c_1, c_2 > 0$ be the universal constants from `GLMWZ16` Theorem 1. Let $s = 2^\ell \ge 2 r$ be large enough that $\delta_1 := C_1 \cdot 2^{-c_1 b} \le \frac{1}{32 r^2}$ (where $b = 100 \lceil \log_2(r N_0) \rceil$). Set $d := \left\lfloor \frac{s(s - 1)}{8 r^3} \right\rfloor$. Then*
> $$\kappa_k(F_{k, s}^{\vee}) \;>\; \frac{1}{32(k + 1)}\, 2^{c_2 d b}.$$

*Proof.* Suppose for contradiction that $(F_{k, s}^{\vee})^{-1}(1)$ admits a $k$-ambiguous rectangle cover $R_1, \dots, R_S$ with $S \le \frac{1}{32 r} 2^{c_2 d b}$. Set $\delta_2 := 2^{-c_2 d b}$, so $S \delta_2 \le \frac{1}{32 r}$. For each $z \in \{0, 1\}^N$, let
$$\mathrm{acc}(z) \;:=\; \sum_{j=1}^S \mathrm{acc}_{R_j}(z) \;=\; \mathbb{E}_{(X, Y) \sim U_z}\!\left[\sum_{j=1}^S \mathbf{1}_{R_j}(X, Y)\right].$$
By definition of a $k$-ambiguous cover, $\sum_{j=1}^S \mathbf{1}_{R_j}(X, Y) = 0$ on every $(X, Y) \in (F_{k, s}^{\vee})^{-1}(0)$ and lies in $\{1, \dots, k\}$ on every $(X, Y) \in (F_{k, s}^{\vee})^{-1}(1)$. Therefore:
- $\mathrm{acc}(z) = 0$ for all $z \in (\mathrm{TL}_s^{\vee r})^{-1}(0)$, and
- $1 \le \mathrm{acc}(z) \le k$ for all $z \in (\mathrm{TL}_s^{\vee r})^{-1}(1)$.

Apply `GLMWZ16` Theorem 1 (valid since $b = 100 \lceil \log_2 N \rceil \ge 100 \log_2 N$) to each rectangle $R_j$ ($j \in [S]$) with degree $d$, obtaining a conical $d$-junta $h_j : \{0, 1\}^N \to \mathbb{R}_{\ge 0}$ such that $(1 - \delta_1) h_j(z) - \delta_2 \le \mathrm{acc}_{R_j}(z) \le (1 + \delta_1) h_j(z) + \delta_2$ for all $z \in \{0, 1\}^N$. Summing over $j = 1, \dots, S$, the function $h := \sum_{j=1}^S h_j$ is a conical $d$-junta satisfying, for every $z \in \{0, 1\}^N$,
$$(1 - \delta_1) h(z) - S \delta_2 \;\le\; \mathrm{acc}(z) \;\le\; (1 + \delta_1) h(z) + S \delta_2.$$
Note that since $r \ge 2$, we have $\delta_1 \le \frac{1}{32 r^2} \le \frac{1}{128} < \frac{1}{2}$, so $\frac{1}{1 - \delta_1} \le 1 + 2\delta_1 < 2$ and $\frac{1}{1 + \delta_1} \ge 1 - \delta_1$. Checking both cases:
- For $z \in (\mathrm{TL}_s^{\vee r})^{-1}(0)$ ($\mathrm{acc}(z) = 0$):
  $$0 \;\le\; h(z) \;\le\; \frac{S \delta_2}{1 - \delta_1} \;<\; 2 \cdot \frac{1}{32 r} \;=\; \frac{1}{16 r} \;<\; \frac{1}{8 r}.$$
- For $z \in (\mathrm{TL}_s^{\vee r})^{-1}(1)$ ($1 \le \mathrm{acc}(z) \le k = r - 1$):
  $$h(z) \;\ge\; \frac{1 - S \delta_2}{1 + \delta_1} \;\ge\; \left(1 - \frac{1}{32 r}\right)\!\left(1 - \frac{1}{32 r^2}\right) \;>\; 1 - \frac{1}{32 r} - \frac{1}{32 r^2} \;>\; 1 - \frac{1}{16 r} \;>\; 1 - \frac{1}{8 r},$$
  $$h(z) \;\le\; \frac{k + S \delta_2}{1 - \delta_1} \;\le\; \left(k + \frac{1}{32 r}\right)(1 + 2\delta_1) \;=\; k + 2 k \delta_1 + \frac{1 + 2\delta_1}{32 r} \;<\; k + \frac{2 r}{32 r^2} + \frac{2}{32 r} \;=\; k + \frac{1}{8 r}.$$
This contradicts Theorem 4 (with $\varepsilon = \frac{1}{8 r}$). Hence $S > \frac{1}{32(k + 1)} 2^{c_2 d b}$. $\square$

### 4.3 Proofs of Theorems 1 and 2

**Proof of Theorem 1.** Fix $k \ge 1$ and $r = k + 1$. For $\ell \ge 1$ and $s = 2^\ell$, recall $N_\ell = r s^2(2 + (s - 1)\ell)$, $b_\ell = 100 \lceil \log_2 N_\ell \rceil$, $w_{\max} = (3 + \ell)s - \ell - 1$, and $M_{k, s} = 1 + r s^{s+1} (3 b_\ell N_\ell) 2^{w_{\max} b_\ell}$ from Lemma 6. As $\ell \to \infty$ (for fixed $k$):
$$\log_2 N_\ell \;=\; 3 \ell + \log_2 \ell + \log_2 r + o(1), \qquad b_\ell \;=\; 300 \ell\,(1 + o(1)),$$
$$\log_2 M_{k, 2^\ell} \;=\; w_{\max} b_\ell + (s + 1)\ell + O(\log(r b_\ell N_\ell)) \;=\; 300 \cdot 2^\ell \ell^2\,(1 + o(1)).$$
In particular, $\log_2 \log_2 M_{k, 2^\ell} = \ell + O(\log \ell) = \ell(1 + o(1))$, and $\frac{\log_2 M_{k, 2^{\ell+1}}}{\log_2 M_{k, 2^\ell}} \to 2$. Choose $\ell_1(k)$ sufficiently large that for all $\ell \ge \ell_1(k)$:
1. $s = 2^\ell \ge 2 r$ and $C_1 2^{-c_1 b_\ell} \le \frac{1}{32 r^2}$ (so Lemma 8 applies);
2. $\log_2 M_{k, 2^{\ell+1}} \le 3 \log_2 M_{k, 2^\ell}$;
3. $d_\ell = \left\lfloor \frac{s(s - 1)}{8 r^3} \right\rfloor \ge \frac{s^2}{9 r^3}$, $b_\ell \ge 250 \ell$, $\log_2 M_{k, 2^\ell} \le 350 s \ell^2$, and $\ell \le 2 \log_2 \log_2 M_{k, 2^\ell}$.

Set $M_0(k) := M_{k, 2^{\ell_1(k)}}$. Given any integer $M \ge M_0(k)$, let $\ell \ge \ell_1(k)$ be the unique index with $M_{k, 2^\ell} \le M < M_{k, 2^{\ell+1}}$, and set $L_{k, M} := L_{k, 2^\ell}$.
- **Upper bound:** By Lemma 6, $\mathcal{A}_{k, 2^\ell}$ is a single-initial, $\varepsilon$-free $(k+1)$-ambiguous NFA recognizing $L_{k, M}$ with $|\mathcal{A}_{k, 2^\ell}| \le M_{k, 2^\ell} \le M$ states (padding with unreachable states gives exact size $M$ if desired). Thus $ns_{k+1}(L_{k, M}) \le M$.
- **Lower bound:** By Lemma 7 and Lemma 8,
  $$\log_2 ns_k(L_{k, M}) \;\ge\; \log_2 \kappa_k(F_{k, 2^\ell}^{\vee}) \;>\; c_2 d_\ell b_\ell - \log_2(32 r).$$
  Substituting $s \ge \frac{\log_2 M_{k, 2^\ell}}{350 \ell^2}$, $\ell \le 2 \log_2 \log_2 M_{k, 2^\ell}$, and $\log_2 M_{k, 2^\ell} \ge \frac{1}{3} \log_2 M$ (with $\log_2 \log_2 M_{k, 2^\ell} \le \log_2 \log_2 M$):
  $$c_2 d_\ell b_\ell \;\ge\; \frac{250 c_2}{9 r^3} s^2 \ell \;\ge\; \frac{250 c_2}{9 \cdot 350^2 r^3} \cdot \frac{(\log_2 M_{k, 2^\ell})^2}{\ell^3} \;\ge\; \frac{250 c_2}{9 \cdot 350^2 \cdot 8 \cdot 9\, r^3} \cdot \frac{(\log_2 M)^2}{(\log_2 \log_2 M)^3}.$$
  For sufficiently large $M_0(k)$ the $-\log_2(32 r)$ term is absorbed by halving the universal constant $c > 0$, yielding
  $$ns_k(L_{k, M}) \;\ge\; 2^{\frac{c}{(k+1)^3} \cdot \frac{(\log_2 M)^2}{(\log_2 \log_2 M)^3}} \;=\; M^{\frac{c}{(k+1)^3} \cdot \frac{\log_2 M}{(\log_2 \log_2 M)^3}}.$$
  *(Remark on infinite languages and growing $k$: Replacing $L_{k, M}$ by $L_{k, M} \cdot 0^*$ is achieved by merging all layer-$2 b_\ell N_\ell$ accepting states of $\mathcal{A}_{k, 2^\ell}$ into a single accepting state $q_{\mathrm{acc}}$ equipped with a $0$-self-loop $(q_{\mathrm{acc}}, 0, q_{\mathrm{acc}})$. Since distinct runs of $\mathcal{A}_{k, 2^\ell}$ already diverge at layer $t = 1$, every word in $L_{k, M} \cdot 0^m$ ($m \ge 0$) has the exact same number of accepting runs as its length-$2 b_\ell N_\ell$ prefix in $\mathcal{A}_{k, 2^\ell}$ (at most $k + 1$), while for $X, Y \in \{0, 1\}^{b_\ell N_\ell}$ we have $XY \in L_{k, M} \cdot 0^* \iff XY \in L_{k, M}$, so Lemma 7 and Lemma 8 yield the identical lower bound. For growing $k$, setting $b_\ell := \lceil \max(100, 3/c_1) \log_2 N_\ell \rceil$ ensures $C_1 2^{-c_1 b_\ell} \le C_1 N_\ell^{-3} \le \frac{1}{32 r^2}$ uniformly for all $k \ge 1$ and large $s$, keeping the separation superpolynomial up to $k = o\!\left((\log M)^{1/3}/\log\log M\right)$.)* $\square$

**Proof of Theorem 2.** For fixed $k \ge 1$ and large $m \in \mathbb{N}$, choose the largest $\ell$ with $m_\ell := \lceil \log_2((k + 1) P_{2^\ell}) \rceil \le m$. Since $m_\ell = 300 \cdot 2^\ell \ell^2 (1 + o(1))$, we have $m_\ell \ge \frac{1}{3} m$ for large $m$. Setting $F_{k, m} := F_{k, 2^\ell}^{\vee}$:
- By Lemma 6(2), $\mathrm{U}_{k+1}(F_{k, m}) = \log_2 \kappa_{k+1}(F_{k, 2^\ell}^{\vee}) \le m_\ell \le m$.
- By Lemma 8, $\mathrm{U}_k(F_{k, m}) = \log_2 \kappa_k(F_{k, 2^\ell}^{\vee}) > c_2 d_\ell b_\ell - \log_2(32 r) = \Omega\!\left(\frac{m^2}{(k+1)^3 (\log_2 m)^3}\right)$. $\square$

### 4.4 Proof of Theorem 3 via Grid Quantization and `GLMWZ16` Theorem 1

> **Lemma 9 (Grid-Quantization Lifting of Approximate Nonnegative Rank via `GLMWZ16` Theorem 1).**
> *Let $k \ge 1$, $r = k + 1$, and $\gamma \in \left(0, \frac{k}{2(k + 1)}\right)$. Set $\varepsilon := \frac{k}{2(k + 1)} - \gamma > 0$, $\gamma' := \frac{\gamma}{2}$, $t := \left\lceil \frac{2 r}{\gamma'} \right\rceil$, and $d := \left\lfloor \frac{\gamma'\, s(s - 1)}{2 r^2 t} \right\rfloor$. Let $s = 2^\ell \ge t$ be large enough that $\delta_1 := C_1 2^{-c_1 b} \le \frac{\gamma}{32}$ (where $b = 100 \lceil \log_2(r N_0) \rceil$). Then*
> $$\mathrm{rk}^+_{\varepsilon}\!\left(F_{k, s}^{\vee}\right) \;>\; \frac{\gamma}{32}\, 2^{c_2 d b}.$$

*Proof.* Suppose for contradiction that there exists a nonnegative matrix $M = \sum_{j=1}^S u_j v_j^\top \in \mathbb{R}_{\ge 0}^{\mathcal{X} \times \mathcal{Y}}$ with $S \le \frac{\gamma}{32} 2^{c_2 d b}$ (so $2 S \delta_2 \le \frac{\gamma}{16}$ where $\delta_2 := 2^{-c_2 d b}$) and $\|M - F_{k, s}^{\vee}\|_\infty \le \varepsilon$.

Discard any zero term $u_j v_j^\top = 0$. Since every summand is entrywise nonnegative and $\|M\|_\infty \le 1 + \varepsilon < \frac{3}{2} < 2$, every remaining term satisfies $\|u_j\|_\infty \|v_j\|_\infty = \|u_j v_j^\top\|_\infty \le \|M\|_\infty < 2$. Rescaling $u_j$ and $v_j$ (preserving $u_j v_j^\top$) so that $\|u_j\|_\infty = \|v_j\|_\infty = \sqrt{\|u_j v_j^\top\|_\infty} < \sqrt{2}$, fix the integer grid size $L := \left\lceil \frac{16 S}{\gamma} \right\rceil \ge 1$ and step size $\Delta := \frac{\sqrt{2}}{L}$. Define the quantized vectors
$$\tilde{u}_j(X) \;:=\; \Delta \left\lfloor \frac{u_j(X)}{\Delta} \right\rfloor, \qquad \tilde{v}_j(Y) \;:=\; \Delta \left\lfloor \frac{v_j(Y)}{\Delta} \right\rfloor,$$
and $\widetilde{M} := \sum_{j=1}^S \tilde{u}_j \tilde{v}_j^\top \ge 0$. Because $0 \le \tilde{u}_j(X) \le u_j(X) < \sqrt{2} = L \Delta$, we have $\tilde{u}_j(X), \tilde{v}_j(Y) \in \{0, \Delta, \dots, (L - 1)\Delta\}$, with $0 \le u_j(X) - \tilde{u}_j(X) < \Delta$ and $0 \le v_j(Y) - \tilde{v}_j(Y) < \Delta$. Hence for every $(X, Y)$ and every $j \in [S]$,
$$0 \;\le\; u_j(X) v_j(Y) - \tilde{u}_j(X) \tilde{v}_j(Y) \;=\; \big(u_j(X) - \tilde{u}_j(X)\big) v_j(Y) + \tilde{u}_j(X) \big(v_j(Y) - \tilde{v}_j(Y)\big) \;<\; 2 \sqrt{2}\, \Delta \;=\; \frac{4}{L} \;\le\; \frac{\gamma}{4 S}.$$
Summing over $j = 1, \dots, S$ gives $0 \le M(X, Y) - \widetilde{M}(X, Y) \le \frac{\gamma}{4}$ for all $(X, Y)$.

Now expand each quantized vector as a sum of threshold indicators: $\tilde{u}_j(X) = \Delta \sum_{a=1}^{L - 1} \mathbf{1}[\tilde{u}_j(X) \ge a \Delta]$ and $\tilde{v}_j(Y) = \Delta \sum_{b=1}^{L - 1} \mathbf{1}[\tilde{v}_j(Y) \ge b \Delta]$. Letting $R_{j, a, b} := \{X : \tilde{u}_j(X) \ge a \Delta\} \times \{Y : \tilde{v}_j(Y) \ge b \Delta\}$, we obtain the exact rectangle decomposition
$$\widetilde{M}(X, Y) \;=\; \Delta^2 \sum_{j=1}^S \sum_{a=1}^{L - 1} \sum_{b=1}^{L - 1} \mathbf{1}_{R_{j, a, b}}(X, Y).$$
Notice that the sum of rectangle weights is independent of $L$:
$$W_{\mathrm{tot}} \;:=\; \Delta^2 \cdot S (L - 1)^2 \;=\; \frac{2}{L^2} \cdot S (L - 1)^2 \;<\; 2 S.$$
Apply `GLMWZ16` Theorem 1 to each rectangle $R_{j, a, b}$ with degree $d$, obtaining a conical $d$-junta $h_{j, a, b}$ with $(1 - \delta_1) h_{j, a, b}(z) - \delta_2 \le \mathrm{acc}_{R_{j, a, b}}(z) \le (1 + \delta_1) h_{j, a, b}(z) + \delta_2$. Multiplying by $\Delta^2$ and summing over all $(j, a, b)$ gives a conical $d$-junta $h := \Delta^2 \sum_{j, a, b} h_{j, a, b}$ such that, for $\mathrm{acc}_{\widetilde{M}}(z) := \mathbb{E}_{(X, Y) \sim U_z}[\widetilde{M}(X, Y)]$ and every $z \in \{0, 1\}^N$,
$$(1 - \delta_1) h(z) - 2 S \delta_2 \;\le\; \mathrm{acc}_{\widetilde{M}}(z) \;\le\; (1 + \delta_1) h(z) + 2 S \delta_2.$$
Since $\gamma < \frac{1}{2}$, we have $\delta_1 \le \frac{\gamma}{32} < \frac{1}{64}$, so $\frac{1}{1 - \delta_1} \le 1 + 2\delta_1 \le 1 + \frac{\gamma}{16}$ and $\frac{1}{1 + \delta_1} \ge 1 - \delta_1 \ge 1 - \frac{\gamma}{32}$. Let $\theta := \varepsilon + \frac{\gamma}{2} = \frac{k}{2(k + 1)} - \gamma'$. Checking both input classes:
- On $z \in (\mathrm{TL}_s^{\vee r})^{-1}(0)$: $0 \le \mathrm{acc}_{\widetilde{M}}(z) \le \mathrm{acc}_M(z) \le \varepsilon$, so
  $$0 \;\le\; h(z) \;\le\; \frac{\varepsilon + 2 S \delta_2}{1 - \delta_1} \;\le\; \left(\varepsilon + \frac{\gamma}{16}\right)\!\left(1 + \frac{\gamma}{16}\right) \;=\; \varepsilon + \frac{\gamma}{16}\!\left(1 + \varepsilon + \frac{\gamma}{16}\right) \;<\; \varepsilon + \frac{\gamma}{8} \;<\; \theta.$$
- On $z \in (\mathrm{TL}_s^{\vee r})^{-1}(1)$: $1 - \varepsilon - \frac{\gamma}{4} \le \mathrm{acc}_{\widetilde{M}}(z) \le 1 + \varepsilon$, so
  $$h(z) \;\ge\; \frac{1 - \varepsilon - \frac{\gamma}{4} - 2 S \delta_2}{1 + \delta_1} \;\ge\; \left(1 - \varepsilon - \frac{5 \gamma}{16}\right)\!\left(1 - \frac{\gamma}{32}\right) \;\ge\; 1 - \varepsilon - \frac{11 \gamma}{32} \;>\; 1 - \theta,$$
  $$h(z) \;\le\; \frac{1 + \varepsilon + 2 S \delta_2}{1 - \delta_1} \;\le\; \left(1 + \varepsilon + \frac{\gamma}{16}\right)\!\left(1 + \frac{\gamma}{16}\right) \;=\; 1 + \varepsilon + \frac{\gamma}{16}\!\left(2 + \varepsilon + \frac{\gamma}{16}\right) \;<\; 1 + \frac{3 \gamma}{16} + \varepsilon \;<\; 1 + \theta.$$
Thus $|h(z) - \mathrm{TL}_s^{\vee r}(z)| \le \theta$ for all $z \in \{0, 1\}^N$, contradicting Theorem 5. Therefore $\mathrm{rk}^+_\varepsilon(F_{k, s}^{\vee}) > \frac{\gamma}{32} 2^{c_2 d b}$. $\square$

**Proof of Theorem 3.** Fix $k \ge 1$ and $\gamma \in \left(0, \frac{k}{2(k+1)}\right)$. For $s = 2^\ell$, let $F_p(X, Y) := F_s(x^{(p)}, y^{(p)})$ ($p \in [k + 1]$) and let $J$ be the all-ones matrix. By Lemma 6(2), $\mathrm{rk}^+(F_p) \le \mathrm{Par}_1(F_s) \le P_s$. Consider the nonnegative matrix
$$N' \;:=\; \frac{k}{2(k + 1)}\, J \;+\; \frac{1}{k + 1} \sum_{p=1}^{k + 1} F_p.$$
By subadditivity, $\mathrm{rk}^+(N') \le 1 + (k + 1) P_s =: \widetilde{m}_\ell$. For any entry $(X, Y)$, let $a := \sum_{p=1}^{k + 1} F_p(X, Y) \in \{0, 1, \dots, k + 1\}$:
- If $a = 0$ (so $F_{k, s}^{\vee}(X, Y) = 0$): $N'(X, Y) = \frac{k}{2(k + 1)}$, so $|N'(X, Y) - 0| = \frac{k}{2(k + 1)}$.
- If $a \in \{1, \dots, k + 1\}$ (so $F_{k, s}^{\vee}(X, Y) = 1$):
  $$N'(X, Y) \;=\; \frac{k + 2 a}{2(k + 1)} \;\in\; \left[\frac{k + 2}{2(k + 1)},\; \frac{3 k + 2}{2(k + 1)}\right] \;=\; \left[1 - \frac{k}{2(k + 1)},\; 1 + \frac{k}{2(k + 1)}\right],$$
  so $|N'(X, Y) - 1| \le \frac{k}{2(k + 1)}$.

Hence $\mathrm{rk}^+_{\frac{k}{2(k+1)}}(F_{k, s}^{\vee}) \le \widetilde{m}_\ell = 2^{300 \cdot 2^\ell \ell^2 (1 + o(1))}$. For any sufficiently large $m \in \mathbb{N}$, pick the largest $\ell$ with $\widetilde{m}_\ell \le m$ (so $\log_2 \widetilde{m}_\ell \ge \frac{1}{3} \log_2 m$) and set $M_{k, m} := F_{k, 2^\ell}^{\vee}$. By Lemma 9, since $d = \left\lfloor \frac{\gamma s(s - 1)}{4 r^2 \lceil 4 r / \gamma \rceil} \right\rfloor = \Omega\!\left(\frac{\gamma^2 s^2}{r^3}\right)$ and $b = \Theta(\ell)$,
$$\log_2 \mathrm{rk}^+_{\frac{k}{2(k+1)} - \gamma}(M_{k, m}) \;>\; c_2 d b - \log_2(32 / \gamma) \;=\; \Omega\!\left(\frac{\gamma^2 (\log_2 m)^2}{(k + 1)^3 (\log_2 \log_2 m)^3}\right),$$
establishing Theorem 3. $\square$

---

## 5. Single-Cut Communication Barrier and Remaining Open Problem

We conclude by recording why Theorems 1 and 2 sit at the exact frontier of two-party communication complexity methods:

- **Single-Cut Barrier (`KNSW94` / `TR00-076` Theorem 1(c), pp. 14–15):** Suppose a language $L \subseteq \Sigma^*$ is recognized by an $M$-state $(k+1)$-ambiguous NFA. Then for **every** prefix–suffix bipartition (in particular, every cut of $M_L$), $\kappa_{k+1}(M_L) \le M$ by Lemma 7. By Karchmer–Newman–Saks–Wigderson (1994), the deterministic two-party communication complexity of $M_L$ satisfies
  $$\mathrm{D}(M_L) \;\le\; \log_2(M^{k+1} + 1) \cdot (k + 1) \cdot \log_2(M + 2) \;=\; O\!\big((k + 1)^2 \log_2^2 M\big).$$
  Consequently, $M_L$ admits an **unambiguous** rectangle partition of size $\mathrm{Par}_1(M_L) \le 2^{\mathrm{D}(M_L)} = M^{O(k^2 \log M)}$ (and even sharper: `KNSW94` / Grolmusz–Tardos gives $\mathrm{D}(M_L) = O(k \log^2 M)$, hence $\mathrm{Par}_1(M_L) \le M^{O(k \log M)}$).
- **Linear-Algebraic / Multi-Cut Hankel Barrier (`TR00-076` Theorem 1(b)):** If $A$ is an $M$-state $(k+1)$-ambiguous NFA with transition matrices $T_a \in \{0, 1\}^{M \times M}$, the Lagrange interpolating polynomial $P_{k+1}(x) := 1 - \prod_{j=1}^{k+1}\!\left(1 - \frac{x}{j}\right)$ maps $0 \mapsto 0$ and $\{1, \dots, k+1\} \mapsto 1$. Applying $P_{k+1}$ to the tensor powers of $A$ yields a rational weighted automaton of dimension $\sum_{j=1}^{k+1} M^j = O(M^{k+1})$ computing $\mathbf{1}_{w \in L}$ identically for all words $w \in \Sigma^*$. Thus even the exact multi-cut Hankel rank over $\mathbb{Q}$ (and over any field) is polynomial $O(M^{k+1})$.

Accordingly, while our Theorem 1 unconditionally settles the **superpolynomial** $k$ vs $k+1$ state-complexity separation for every fixed $k \ge 1$ and Theorem 2 is tight up to polylogarithmic factors for single-cut communication complexity, closing the remaining gap between $M^{\tilde{\Omega}_k(\log M)}$ and $2^{\Omega(M)}$ (or proving a $2^{o(M)}$ simulation for UFA complementation / $(k+1)$-to-$k$ ambiguity reduction) remains open and requires genuinely non-linear, multi-cut automata-theoretic lower-bound methods.

---

## References

- **[GLMWZ16]** M. Göös, S. Lovett, R. Meka, T. Watson, and D. Zuckerman, *"Rectangles Are Nonnegative Juntas"*, *SIAM J. Comput.* **45**(5):1835–1869 (2016), `doi:10.1137/15M103145X` (preliminary version in *STOC 2015*).
- **[GJW18]** M. Göös, T. S. Jayram, T. Pitassi, and T. Watson, *"Randomized Communication versus Partition Number"*, *ACM Trans. Comput. Theory* **10**(1):4:1–4:20 (2018), `doi:10.1145/3170711`.
- **[GKY22]** M. Göös, S. Kiefer, and W. Yuan, *"Lower Bounds for Unambiguous Automata via Communication Complexity"*, *ICALP 2022*, LIPIcs **229**:126:1–126:13 (2022), `doi:10.4230/LIPIcs.ICALP.2022.126` (`arXiv:2109.09155`).
- **[HKKSS00/02]** J. Hromkovič, J. Karhumäki, H. Klauck, G. Schnitger, and S. Seibert, *"Measures of Nondeterminism in Finite Automata"*, ECCC TR00-076 (2000); *ICALP 2000*, LNCS 1853:199–210 (`doi:10.1007/3-540-45022-x_17`); journal version *"Communication Complexity Method for Measuring Nondeterminism in Finite Automata"*, *Information and Computation* **172**(2):202–217 (2002), `doi:10.1006/inco.2001.3069`.
- **[KNSW94]** M. Karchmer, I. Newman, M. Saks, and A. Wigderson, *"Non-Deterministic Communication Complexity with Few Witnesses"*, *J. Comput. Syst. Sci.* **49**(2):247–257 (1994), `doi:10.1016/S0022-0000(05)80049-2`.
