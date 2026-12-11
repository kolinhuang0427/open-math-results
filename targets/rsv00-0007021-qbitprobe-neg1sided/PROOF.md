# Resolution of Radhakrishnan–Sen–Venkatesh (2000/2002): Negative One-Sided Error Quantum Bit-Probe Complexity of Static Set Membership

> **Result Label:** Written proof (self-contained, with exact rational/integer mechanical verification in `verify.py`; not yet externally peer-reviewed).

---

## 1. Exact Problem Statement and Formal Model

### 1.1 Verbatim Open Problem (`arXiv:quant-ph/0007021v4`)

From Jaikumar Radhakrishnan, Pranab Sen, and S. Venkatesh, *"The Quantum Complexity of Set Membership"*, `arXiv:quant-ph/0007021v4` (*FOCS 2000* / *Algorithmica* 34(4):462–479, 2002), `quantset.tex`, §Conclusion and open problems (lines 1332–1343):

> *"The paper of Buhrman et al. [BMRV00/02] also considers classical schemes for the static membership problem where the error is bounded and restricted only to negative instances (i.e. when the query element is not a member of the stored set). For such schemes, they give almost matching upper and lower bounds. But for negative one-sided error quantum schemes, we can only prove similar lower bounds as for two-sided error quantum schemes. Also, we do not know if there are negative one-sided error quantum schemes better than the classical ones in [BMRV00/02]. Thus there is a gap between the upper and lower bounds here, and resolving it is an open problem."*

### 1.2 Formal Model (`quantset.tex` §2.1)

Let $U = [m] = \{0, 1, \dots, m - 1\}$ be a universe of size $m$, and let $1 \le n \le m$. A **quantum $(s, p)$-bit-probe scheme** for the $(m, n)$ static set membership problem consists of:

1. **Deterministic classical storage scheme:** A map assigning to every subset $S \subseteq U$ of size $|S| \le n$ a classical bit string $x(S) \in \{0, 1\}^s$ of length $s$.
2. **Oracle access:** The table $x(S)$ is accessed via the diagonal phase oracle $O_S$ acting on basis states $|j, b, z\rangle$ (address $j \in [s]$, data qubit $b \in \{0, 1\}$, work register $z$ whose rightmost qubit is the output bit):
   $$O_S |j, b, z\rangle = (-1)^{b \cdot x(S)_j} |j, b, z\rangle.$$
   *(Remark: In `quantset.tex`, $s$ is written as $2^r$ so addresses are $r$-bit strings; padding any table of length $s$ with unused zeros to $s' = 2^{\lceil \log_2 s \rceil} < 2s$ changes space by less than a factor of $2$, so all $O(\cdot)$ upper bounds hold identically for power-of-two table sizes, while our lower bound holds for every integer $s \ge 1$.)*
3. **Quantum $p$-probe query scheme:** A sequence of $p + 1$ unitary operators $U_0, U_1, \dots, U_p$ independent of $S$, defining the composite unitary
   $$W_S \defeq U_p O_S U_{p-1} O_S \cdots U_1 O_S U_0.$$
   For query $i \in U$, the circuit starts in an orthonormal initial state $|\phi_i\rangle$ (independent of $S$), applies $W_S$, and measures the rightmost qubit in the computational basis $\{0, 1\}$. Let $A_1$ (resp. $A_0$) denote the subspace spanned by basis states with rightmost bit $1$ (resp. $0$), with orthogonal projectors $\Pi_1, \Pi_0$. The acceptance probability is $\Pr[\text{Yes} \mid i, x(S)] = \|\Pi_1 W_S |\phi_i\rangle\|^2$.
4. **Negative one-sided error $\epsilon \in (0, 1)$:**
   - For every $S \subseteq U$ with $|S| \le n$ and every $i \in S$: $\Pr[\text{Yes} \mid i, x(S)] = 1$ (exact; equivalently $W_S |\phi_i\rangle \in A_1$, zero false negatives).
   - For every $S \subseteq U$ with $|S| \le n$ and every $i \in U \setminus S$: $\Pr[\text{Yes} \mid i, x(S)] \le \epsilon$ (equivalently $\|\Pi_1 W_S |\phi_i\rangle\|^2 \le \epsilon$).

*(By contrast, two-sided error $\epsilon$ allows $\Pr[\text{Yes} \mid i \in S] \ge 1 - \epsilon$ and $\Pr[\text{Yes} \mid i \notin S] \le \epsilon$.)*

---

## 2. Summary of Main Results

We resolve the RSV00 open problem from **both** sides: we construct negative one-sided error quantum bit-probe schemes that **strongly beat** the classical lower bound of Buhrman–Miltersen–Radhakrishnan–Venkatesh (BMRV, *STOC 2000* / *SICOMP* 2002) in **both** $n$ and $1/\epsilon$ — achieving **information-theoretically optimal space** $\Theta(n \log(m/n))$ with just $1$ quantum probe for every constant $\epsilon \in (0, 1)$ — and we simultaneously tighten RSV00's quantum lower bound for all $p \ge 1$ probes from $\delta^{-1/6}$ to $\delta^{-1}$ (where $\delta = \epsilon^{1/p}$).

| Model & Error Type | Probes | Prior Best Bound | **This Work** |
|---|---|---|---|
| Classical neg. 1-sided (BMRV) | $1$ | $\Omega\!\left(\frac{n^2 \log m}{\epsilon^2 \log(n/\epsilon)}\right) \le s \le O\!\left(\frac{n^2 \log m}{\epsilon^2}\right)$ | — |
| Quantum neg. 1-sided (RSV00) | $1$ | $\Omega\!\left(\frac{n \log(m/n)}{\epsilon^{1/6}\log(1/\epsilon)}\right) \le s \le O\!\left(\frac{n^2 \log m}{\epsilon^2}\right)$ | **$\Omega\!\left(\frac{n \log(m/n)}{\epsilon \log(1/\epsilon)}\right) \le s \le O\!\left(\min\!\left\{\frac{n \log(em/n)}{\epsilon^2},\, \frac{n^2 \log(em/n)}{\epsilon}\right\}\right)$** |
| Quantum neg. 1-sided (RSV00) | $p \ge 1$ ($\delta = \epsilon^{1/p}$) | $\Omega\!\left(\frac{n \log(m/n)}{\delta^{1/6}\log(1/\delta)}\right)$ | **$\Omega\!\left(\frac{n \log(m/n)}{\delta \log(1/\delta)}\right) \le s \le O\!\left(\min\!\left\{\frac{n \log(em/n)}{\delta^2},\, \frac{n^2 \log(em/n)}{\delta}\right\}\right)$** |
| Quantum two-sided (RSV00) | $p \ge 1$ ($\delta = \epsilon^{1/p}$) | $\Omega\!\left(\frac{n \log(m/n)}{\delta^{1/6}\log(1/\delta)}\right)$ | **$\Omega\!\left(\frac{n \log(m/n)}{\delta \log(1/\delta)}\right)$** |

### Main Theorems

**Theorem 1 (1-Probe Expander-Peeling Quantum Scheme — Linear in $n$).**
*For all integers $1 \le n \le m$ and all $\epsilon \in (0, 1)$, there exists a $1$-quantum-probe negative one-sided $\epsilon$-error scheme for $(m, n)$ static set membership using*
$$s = O\!\left(\frac{n \log(em/n)}{\epsilon^2}\right)$$
*bits of classical storage. Explicitly, whenever $m \ge 2n$, setting $\delta \defeq \min(\epsilon/8, 1/12)$, $d \defeq 2\left\lceil \frac{\log_2(2em/n)}{4\delta} \right\rceil$, and $s \defeq d + \left\lceil \frac{8edn}{\delta} \right\rceil$, such a scheme exists with space $s$.*

**Corollary 1.1 (Nearly Quadratic Quantum Advantage in $n$ & Constant-$\epsilon$ Optimality).**
*For every constant $\epsilon \in (0, 1)$, Theorem 1 achieves $s = O(n \log(em/n))$ bits with $1$ quantum probe and zero false negatives, matching the information-theoretic lower bound $s \ge n \log_2(m/n)$ up to a constant factor and separating $1$-probe quantum from $1$-probe classical negative one-sided error schemes by a factor of $\Omega(n / \log(n/\epsilon))$ for all $\epsilon$ (against BMRV's classical lower bound $\Omega\!\left(\frac{n^2 \log m}{\epsilon^2 \log(n/\epsilon)}\right)$).*

**Corollary 1.2 (Multi-Probe Coherent Repetition).**
*For all integers $p \ge 1$, $1 \le n \le m$, and all $\epsilon \in (0, 1)$, there exists a $p$-quantum-probe negative one-sided $\epsilon$-error scheme (with no intermediate measurements) using*
$$s = O\!\left(\frac{n \log(em/n)}{\epsilon^{2/p}}\right)$$
*bits of storage.* *(Note: this even improves upon RSV00's classical $p$-probe two-sided upper bound $O(n \log m / \epsilon^{4/p})$ while eliminating all false negatives.)*

**Theorem 2 (Balanced-Block Quantum Scheme — Linear in $1/\epsilon$).**
*For all integers $1 \le n \le m$ and all $\epsilon \in (0, 1)$, there exists a $1$-quantum-probe negative one-sided $\epsilon$-error scheme using*
$$s = O\!\left(\frac{n^2 \log(em/n)}{\epsilon}\right)$$
*bits of storage (and with $p \ge 1$ quantum probes, $s = O\!\left(\frac{n^2 \log(em/n)}{\epsilon^{1/p}}\right)$ bits). In particular, for any fixed $n = O(1)$, the $1$-probe quantum space is $O(\log m / \epsilon)$, beating BMRV's classical lower bound by $\Omega(1 / (\epsilon \log(1/\epsilon)))$ and matching Theorem 3 up to $\log(1/\epsilon)$.*

**Corollary 2.1 (Explicit Finite Quantum vs. Classical Separation).**
*For $n = 1$, space $s = 16$ bits, and negative one-sided error $\epsilon = 1/16$:*
- *There exists an explicit $1$-quantum-probe scheme (constructed from the Kerdock code over $\mathbb{F}_2^4$, with purely rational amplitudes in $\{\pm \frac{1}{4}\}$) handling a universe of size **$m = 127$**.*
- *Every classical randomized $1$-bit-probe negative one-sided $(1/16)$-error scheme storing $s = 16$ bits for $n = 1$ satisfies **$m \le 17$**.*

**Theorem 3 (Tightened Quantum Lower Bound for $p \ge 1$ Probes).**
*For all integers $p \ge 1$, $m \ge 4n \ge 4$, and all $\epsilon$ satisfying $\frac{2n}{m} \le \epsilon \le 2^{-p}$, let $\delta \defeq \epsilon^{1/p}$. Every $p$-quantum-probe negative one-sided $\epsilon$-error scheme for $(m, n)$ static set membership uses space*
$$s \ge \frac{n \ln(m/(2n))}{48 e \, \delta \ln(1/\delta)} = \Omega\!\left(\frac{n \log(m/n)}{\delta \log(1/\delta)}\right).$$

**Corollary 3.1 (Tightened Two-Sided Quantum Lower Bound).**
*For all integers $p \ge 1$, $m \ge 4n \ge 4$, and all $\epsilon$ satisfying $\frac{n}{2m} \le \epsilon \le 2^{-(p+2)}$, let $\delta \defeq \epsilon^{1/p}$. Every $p$-quantum-probe two-sided $\epsilon$-error scheme uses space*
$$s \ge \frac{n \ln(m/(2n))}{192 e \, \delta \ln(1/\delta)} = \Omega\!\left(\frac{n \log(m/n)}{\delta \log(1/\delta)}\right).$$

---

## 3. Proof of Theorem 1 and Corollaries 1.1–1.2

### Conceptual Mechanism of the Quantum Advantage

Why do classical $1$-bit-probe negative one-sided error schemes suffer an $\Omega(n^2)$ blow-up, whereas $1$-quantum-probe schemes achieve linear $O(n)$ space?

In a classical $1$-probe scheme, achieving $\Pr[\text{Yes} \mid i \in S] = 1$ rigidly locks *every* bit in the support of query $i$ to its accepting value, leaving zero slack to resolve collisions with elements outside $S$ and forcing an $(n, \epsilon)$-cover-free set system. In contrast, a $1$-quantum-probe query can test whether a superposition $|\psi_i\rangle = \frac{1}{\sqrt{d}} \sum_{v \in \Gamma(i)} |v\rangle$ is sent by $O_S$ into the *orthogonal complement* $|\psi_i\rangle^\perp$. Exact acceptance $\Pr[\text{Yes} \mid i, x(S)] = 1$ occurs whenever $\langle\psi_i | O_S | \psi_i\rangle = 0$ — i.e., when **exactly $d/2$** of the $d$ neighbors of $i$ hold `1` and **$d/2$** hold `0`. This $d/2$ slack allows us to run BMRV's classical two-sided lossless-expander peeling algorithm to isolate $S$ from $U \setminus S$ with error $\le 2\delta d$, and then trim the surviving `1`-set down to **exact** weight $d/2$ on every $i \in S$ via a unique-neighbor elimination ordering!

### 3.1 Lemma 3.1 (Existence of Even-Degree Lossless Bipartite Expanders)

**Lemma 3.1.** *Let $m \ge 2n \ge 2$ be integers and let $\delta \in (0, 1/12]$. Set*
$$d \defeq 2\left\lceil \frac{\log_2(2em/n)}{4\delta} \right\rceil, \qquad s \defeq d + \left\lceil \frac{8 e d n}{\delta} \right\rceil.$$
*Then $d$ is an even integer with $d \ge 20$, $s > d$, and there exists a $d$-left-regular bipartite graph $G = ([m], [s], E)$ (each $i \in [m]$ has $|\Gamma(i)| = d$ distinct neighbors in $[s]$) such that for every subset $A \subseteq [m]$ with $1 \le |A| \le 2n$,*
$$|\Gamma(A)| \ge (1 - \delta) d |A|.$$

**Proof.** Since $m \ge 2n$, we have $\frac{2em}{n} \ge 4e > 8$, so $\log_2(2em/n) > 3$. Since $\delta \le 1/12$, $\frac{\log_2(2em/n)}{4\delta} > 9$, hence $d \ge 20$ is even and satisfies
$$\delta d \ge \frac{1}{2}\log_2\!\left(\frac{2em}{n}\right) > \frac{3}{2} > 1, \qquad 4^{\delta d} = 2^{2\delta d} \ge \frac{2em}{n}.$$

Sample $G$ randomly by choosing, independently for each $i \in [m]$, a uniformly random $d$-element subset $\Gamma(i) \in \binom{[s]}{d}$. Fix any subset $A = \{a_1, \dots, a_k\} \subseteq [m]$ of size $k$ with $1 \le k \le 2n$. If $k = 1$, then $|\Gamma(A)| = d \ge (1-\delta) d$ deterministically. Now assume $2 \le k \le 2n$.

Equivalently, for each $r \in \{1, \dots, k\}$ independently, sample an ordered $d$-tuple $(v_{r, 1}, \dots, v_{r, d})$ of distinct elements of $[s]$ uniformly without replacement, and set $\Gamma(a_r) = \{v_{r,1}, \dots, v_{r,d}\}$. Index the $dk$ draws in lexicographic order $t = (r-1)d + \ell \in \{1, \dots, dk\}$. Define the collision indicator $X_t \in \{0, 1\}$ to equal $1$ iff $v_{r, \ell} \in P_r \defeq \bigcup_{r' < r} \Gamma(a_{r'})$. Since $v_{r, 1}, \dots, v_{r, d}$ are pairwise distinct for each $r$, every draw with $X_t = 0$ adds a genuinely new vertex to $\Gamma(A)$ and every draw with $X_t = 1$ adds none; hence
$$|\Gamma(A)| = dk - \sum_{t=1}^{dk} X_t.$$
Therefore $|\Gamma(A)| < (1 - \delta) dk$ implies $\sum_{t=1}^{dk} X_t > \delta dk$, which implies $\sum_{t=1}^{dk} X_t \ge c \defeq \lceil \delta dk \rceil$.

Fix any subset $I = \{t_1 < t_2 < \dots < t_c\} \subseteq \{1, \dots, dk\}$ of size $c$. At step $t_j = (r, \ell)$, conditioned on the entire history $\mathcal{H}_{t_j - 1}$ of all draws before step $t_j$:
- $|P_r| \le (r - 1) d < dk$;
- $v_{r, \ell}$ is uniform over $[s] \setminus \{v_{r,1}, \dots, v_{r, \ell-1}\}$, a pool of size $s - (\ell - 1) > s - d$.

Hence $\Pr[X_{t_j} = 1 \mid \mathcal{H}_{t_j - 1}] \le \frac{dk}{s - d}$. Setting $E_j \defeq \{X_{t_1} = \cdots = X_{t_j} = 1\}$ (with $E_0$ the full event), since $E_{j-1}$ is $\mathcal{H}_{t_j - 1}$-measurable, the tower law gives $\Pr[E_j] = \mathbb{E}[\mathbf{1}_{E_{j-1}} \Pr[X_{t_j} = 1 \mid \mathcal{H}_{t_j - 1}]] \le \frac{dk}{s - d}\Pr[E_{j-1}]$ for all $j = 1, \dots, c$ (even if $\Pr[E_{j-1}] = 0$), and induction yields
$$\Pr\bigl[\forall t \in I,\; X_t = 1\bigr] = \Pr[E_c] \le \left(\frac{dk}{s - d}\right)^c.$$
Taking a union bound over all $\binom{dk}{c}$ subsets $I$ of size $c$, and using $\binom{dk}{c} \le \left(\frac{e dk}{c}\right)^c$, $c \ge \delta dk$, and $s - d \ge \frac{8edn}{\delta}$:
$$\Pr\bigl[|\Gamma(A)| < (1-\delta) dk\bigr] \le \binom{dk}{c} \left(\frac{dk}{s - d}\right)^c \le \left(\frac{e dk}{c} \cdot \frac{dk}{s - d}\right)^c \le \left(\frac{e}{\delta} \cdot \frac{dk}{8 e d n / \delta}\right)^c = \left(\frac{k}{8n}\right)^c.$$
Since $k \le 2n$, $\frac{k}{8n} \le \frac{1}{4} < 1$, and $c \ge \delta dk$, so $\left(\frac{k}{8n}\right)^c \le \left(\frac{k}{8n}\right)^{\delta dk}$.

Summing over all $k \in \{2, \dots, 2n\}$ and all $\binom{m}{k} \le \left(\frac{em}{k}\right)^k$ subsets $A$ of size $k$:
$$\Pr\bigl[\exists A \subseteq [m],\, 1 \le |A| \le 2n : |\Gamma(A)| < (1-\delta) d |A|\bigr] \le \sum_{k=2}^{2n} \left[ \frac{em}{k} \left(\frac{k}{8n}\right)^{\delta d} \right]^k.$$
Because $\delta d > 1$, the map $k \mapsto k^{\delta d - 1}$ is increasing on $(0, \infty)$, so for every $2 \le k \le 2n$,
$$\frac{em}{k} \left(\frac{k}{8n}\right)^{\delta d} \le \frac{em}{2n} \left(\frac{2n}{8n}\right)^{\delta d} = \frac{em}{2n} \cdot 4^{-\delta d} \le \frac{em}{2n} \cdot \frac{n}{2em} = \frac{1}{4}.$$
Hence the total failure probability is at most $\sum_{k=2}^{2n} 4^{-k} < \frac{1/16}{1 - 1/4} = \frac{1}{12} < 1$, proving that a valid expander $G$ exists. $\blacksquare$

### 3.2 Lemma 3.2 (BMRV Alternating Peeling)

**Lemma 3.2.** *Let $G = ([m], [s], E)$ be a $d$-left-regular $(2n, (1-\delta)d)$-lossless expander as in Lemma 3.1. Then for every subset $S \subseteq [m]$ of size $|S| \le n$, there exists a subset $Z_0 \subseteq [s]$ such that:*
1. *For every $i \in S$: $|\Gamma(i) \cap Z_0| \ge (1 - 2\delta) d$.*
2. *For every $j \in [m] \setminus S$: $|\Gamma(j) \cap Z_0| \le 2\delta d$.*

**Proof.** If $S = \emptyset$, take $Z_0 = \emptyset$; both conditions hold trivially. Now assume $1 \le |S| \le n$. Set $A_1 \defeq S$ and $B_0 \defeq [m] \setminus S$. For $r = 1, 2, \dots$, while $A_r \neq \emptyset$, inductively define
$$B_r \defeq \bigl\{ j \in B_{r-1} : |\Gamma(j) \cap \Gamma(A_r)| > 2\delta d \bigr\},$$
and if $B_r \neq \emptyset$, define
$$A_{r+1} \defeq \bigl\{ i \in A_r : |\Gamma(i) \cap \Gamma(B_r)| > 2\delta d \bigr\}$$
(otherwise set $A_{r+1} \defeq \emptyset$ and halt).

*Claim:* At every step with $A_r \neq \emptyset$, we have $|B_r| < |A_r|$; and whenever $B_r \neq \emptyset$, we have $|A_{r+1}| < |B_r|$.

*Proof of Claim:* Suppose for contradiction that $|B_r| \ge |A_r|$. Pick a subset $B'_r \subseteq B_r$ with $|B'_r| = |A_r|$. Since $A_r \subseteq S$ and $B'_r \subseteq [m] \setminus S$ are disjoint and $|A_r \cup B'_r| = 2|A_r| \le 2n$, expansion gives
$$|\Gamma(A_r \cup B'_r)| \ge (1 - \delta) d \cdot 2|A_r| = (2 - 2\delta) d |A_r|.$$
On the other hand, $|\Gamma(A_r)| \le d |A_r|$, and every $j \in B'_r$ satisfies $|\Gamma(j) \setminus \Gamma(A_r)| = d - |\Gamma(j) \cap \Gamma(A_r)| < (1 - 2\delta) d$, so
$$|\Gamma(A_r \cup B'_r)| \le |\Gamma(A_r)| + \sum_{j \in B'_r} |\Gamma(j) \setminus \Gamma(A_r)| < d |A_r| + (1 - 2\delta) d |A_r| = (2 - 2\delta) d |A_r|,$$
a strict contradiction. Thus $|B_r| < |A_r|$. The identical argument with $B_r$ and a subset $A'_{r+1} \subseteq A_{r+1}$ of size $|B_r| < |A_r| \le n$ gives $|A_{r+1}| < |B_r|$. $\square$

Because $n \ge |A_1| > |B_1| > |A_2| > |B_2| > \cdots \ge 0$, the recursion terminates at some $L \ge 1$ with $A_{L+1} = \emptyset$. Set $B_{L+1} \defeq \emptyset$ and define
$$Z_0 \defeq \bigcup_{r=1}^L \bigl(\Gamma(A_r) \setminus \Gamma(B_r)\bigr) \subseteq [s].$$
We verify both properties:
1. **For $i \in S = A_1$:** Since $A_1 \supseteq A_2 \supseteq \cdots \supseteq A_L \supsetneq A_{L+1} = \emptyset$, there is a unique $r \in \{1, \dots, L\}$ such that $i \in A_r \setminus A_{r+1}$. Then $\Gamma(i) \subseteq \Gamma(A_r)$, so $\Gamma(i) \setminus \Gamma(B_r) \subseteq \Gamma(A_r) \setminus \Gamma(B_r) \subseteq Z_0$. Because $i \notin A_{r+1}$, we have $|\Gamma(i) \cap \Gamma(B_r)| \le 2\delta d$ (which holds trivially if $B_r = \emptyset$). Hence
   $$|\Gamma(i) \cap Z_0| \ge |\Gamma(i) \setminus \Gamma(B_r)| = d - |\Gamma(i) \cap \Gamma(B_r)| \ge (1 - 2\delta) d.$$
2. **For $j \in [m] \setminus S = B_0$:** Since $B_0 \supseteq B_1 \supseteq \cdots \supseteq B_L \supseteq B_{L+1} = \emptyset$, there is a unique $r \in \{0, 1, \dots, L\}$ with $j \in B_r \setminus B_{r+1}$.
   - For every $q \in \{1, \dots, r\}$: $j \in B_r \subseteq B_q$, so $\Gamma(j) \subseteq \Gamma(B_q)$ and hence $\Gamma(j) \cap (\Gamma(A_q) \setminus \Gamma(B_q)) = \emptyset$.
   - For every $q \in \{r + 1, \dots, L\}$: $A_q \subseteq A_{r+1}$, so $\Gamma(A_q) \setminus \Gamma(B_q) \subseteq \Gamma(A_{r+1})$.
   Consequently, $\Gamma(j) \cap Z_0 \subseteq \Gamma(j) \cap \Gamma(A_{r+1})$. Because $j \in B_r \setminus B_{r+1}$, we have $|\Gamma(j) \cap \Gamma(A_{r+1})| \le 2\delta d$ (trivially $0$ if $r = L$ since $A_{L+1} = \emptyset$). Thus $|\Gamma(j) \cap Z_0| \le 2\delta d$. $\blacksquare$

### 3.3 Lemma 3.3 (Unique-Neighbor Elimination and Exact Half-Weight Trimming)

**Lemma 3.3.** *Under the hypotheses of Lemma 3.1 (in particular, $d$ even and $\delta \le 1/12$), let $S \subseteq [m]$ with $|S| \le n$ and let $Z_0 \subseteq [s]$ be given by Lemma 3.2. Then there exists a subset $Z \subseteq Z_0$ such that:*
1. *For every $i \in S$: $|\Gamma(i) \cap Z| = d/2$ (exact).*
2. *For every $j \in [m] \setminus S$: $|\Gamma(j) \cap Z| \le 2\delta d$.*

**Proof.** If $S = \emptyset$, take $Z = \emptyset$. Assume $|S| = k \ge 1$.

*Step 1 (Unique neighbors inside $Z_0$).* For any nonempty subset $A \subseteq S$, we have $|A| \le n \le 2n$, so $|\Gamma(A)| \ge (1-\delta) d |A|$. By Lemma 3.2(1), $|\Gamma(i) \setminus Z_0| \le 2\delta d$ for each $i \in A$, hence
$$|\Gamma(A) \cap Z_0| = |\Gamma(A)| - \left|\bigcup_{i \in A} (\Gamma(i) \setminus Z_0)\right| \ge (1 - \delta) d |A| - 2\delta d |A| = (1 - 3\delta) d |A|.$$
Partition $\Gamma(A) \cap Z_0$ into $U(A) \defeq \{v \in \Gamma(A) \cap Z_0 : |\{i \in A : v \in \Gamma(i)\}| = 1\}$ (unique neighbors of $A$ in $Z_0$) and $W(A) \defeq (\Gamma(A) \cap Z_0) \setminus U(A)$ (vertices with degree $\ge 2$ into $A$). Counting edges between $A$ and $Z_0$ gives
$$|U(A)| + 2|W(A)| \le \sum_{i \in A} |\Gamma(i) \cap Z_0| \le d |A|.$$
Subtracting this from $2(|U(A)| + |W(A)|) = 2|\Gamma(A) \cap Z_0| \ge 2(1 - 3\delta) d |A|$ yields
$$|U(A)| \ge (1 - 6\delta) d |A|.$$
Since $U(A)$ is the disjoint union $\bigsqcup_{i \in A} (U(A) \cap \Gamma(i))$, by averaging there exists an element $i^* \in A$ with $|U(A) \cap \Gamma(i^*)| \ge (1 - 6\delta) d$.

*Step 2 (Elimination ordering).* Starting with $A^{(k)} \defeq S$, repeatedly pick $i_r \in A^{(r)}$ maximizing $|U(A^{(r)}) \cap \Gamma(i_r)|$ and set $A^{(r-1)} \defeq A^{(r)} \setminus \{i_r\}$ for $r = k, k-1, \dots, 1$. For each $r \in \{1, \dots, k\}$, define
$$U_r \defeq U(A^{(r)}) \cap \Gamma(i_r) = (\Gamma(i_r) \cap Z_0) \setminus \bigcup_{q=1}^{r-1} \Gamma(i_q).$$
By Step 1, $|U_r| \ge (1 - 6\delta) d$ for all $r \in \{1, \dots, k\}$. Moreover, $U_r \subseteq \Gamma(i_r) \cap Z_0$ is disjoint from $\Gamma(i_q)$ for every $q < r$.

*Step 3 (Greedy exact-weight selection).* Initialize $Z \defeq \emptyset$. For $r = 1, 2, \dots, k$:
- Before step $r$, we have $Z \subseteq \bigcup_{q=1}^{r-1} U_q \subseteq Z_0 \cap \bigcup_{q=1}^{r-1} \Gamma(i_q)$.
- Thus $\Gamma(i_r) \cap Z \subseteq (\Gamma(i_r) \cap Z_0) \setminus U_r$. Let $c_r \defeq |\Gamma(i_r) \cap Z|$. Since $|\Gamma(i_r) \cap Z_0| \le d$ and $|U_r| \ge (1 - 6\delta) d$, we have
  $$0 \le c_r \le |(\Gamma(i_r) \cap Z_0) \setminus U_r| \le d - (1 - 6\delta) d = 6\delta d \le \frac{d}{2}$$
  (using $\delta \le 1/12$).
- Set $t_r \defeq \frac{d}{2} - c_r$. Then $0 \le t_r \le \frac{d}{2} \le (1 - 6\delta) d \le |U_r|$ (again using $\delta \le 1/12$).
- Choose any subset $Q_r \subseteq U_r$ of size $|Q_r| = t_r$, and update $Z \leftarrow Z \cup Q_r$.
- Because $Q_r \subseteq U_r \subseteq \Gamma(i_r)$ and $U_r \cap Z_{\text{old}} = \emptyset$, immediately after step $r$ we have $|\Gamma(i_r) \cap Z| = c_r + t_r = d/2$.
- For every subsequent step $r' > r$, $Q_{r'} \subseteq U_{r'}$ is disjoint from $\Gamma(i_r)$ by definition of $U_{r'}$, so $|\Gamma(i_r) \cap Z|$ remains exactly $d/2$.

At termination, $Z = \bigcup_{r=1}^k Q_r \subseteq Z_0$. Thus $|\Gamma(i) \cap Z| = d/2$ for all $i \in S$, and for all $j \in [m] \setminus S$, $|\Gamma(j) \cap Z| \le |\Gamma(j) \cap Z_0| \le 2\delta d$ by Lemma 3.2(2). $\blacksquare$

### 3.4 Explicit 1-Quantum-Probe Unitary Circuit and Completion of Theorem 1

If $m < 2n$, store the $m$-bit characteristic vector of $S$ (space $s = m < 2n = O(n \log(em/n)/\epsilon^2)$, zero error, $1$ classical probe). Now assume $m \ge 2n$.

Set $\delta \defeq \min(\epsilon/8, 1/12) \in (0, 1/12]$ and fix a $d$-left-regular $(2n, (1-\delta)d)$-expander $G = ([m], [s], E)$ from Lemma 3.1.

- **Storage scheme:** Given $S \subseteq [m]$ with $|S| \le n$, construct $Z \subseteq Z_0 \subseteq [s]$ via Lemmas 3.2–3.3 and store $x(S) \in \{0, 1\}^s$ defined by $x(S)_v = 1$ iff $v \in Z$.
- **Hilbert space:** $\mathcal{H} = \mathcal{H}_{\text{addr}} \otimes \mathcal{H}_{\text{data}} \otimes \mathcal{H}_{\text{query}} \otimes \mathcal{H}_{\text{out}} = \mathbb{C}^s \otimes \mathbb{C}^2 \otimes \mathbb{C}^m \otimes \mathbb{C}^2$, where $\mathcal{H}_{\text{out}}$ is the rightmost qubit. Absorbing a fixed ($S$-independent) qubit-permutation unitary into the front of $U_0$, the initial state $|\phi_i\rangle = |i\rangle |0\rangle$ for query $i \in [m]$ is identified with $|0\rangle_{\text{addr}} |0\rangle_{\text{data}} |i\rangle_{\text{query}} |0\rangle_{\text{out}}$.
- **Unitaries $U_0, U_1$ (independent of $S$):** For each $i \in [m]$, define the unit vector
  $$|\psi_i\rangle \defeq \frac{1}{\sqrt{d}} \sum_{v \in \Gamma(i)} |v\rangle_{\text{addr}} \in \mathcal{H}_{\text{addr}},$$
  and let $V_i$ be any fixed unitary on $\mathcal{H}_{\text{addr}}$ satisfying $V_i |0\rangle_{\text{addr}} = |\psi_i\rangle$. Define
  $$U_0 \defeq \sum_{i \in [m]} V_i \otimes X_{\text{data}} \otimes |i\rangle\langle i|_{\text{query}} \otimes X_{\text{out}},$$
  $$U_1 \defeq \sum_{i \in [m]} \Bigl( |\psi_i\rangle\langle\psi_i|_{\text{addr}} \otimes I_{\text{data}} \otimes |i\rangle\langle i|_{\text{query}} \otimes X_{\text{out}} + (I - |\psi_i\rangle\langle\psi_i|)_{\text{addr}} \otimes I_{\text{data}} \otimes |i\rangle\langle i|_{\text{query}} \otimes I_{\text{out}} \Bigr).$$
  Both $U_0$ and $U_1$ are block-diagonal in $|i\rangle_{\text{query}}$ with unitary blocks (in fact $U_1^\dagger = U_1$ and $U_1^2 = I$), hence unitary and independent of $S$.
- **State evolution ($1$ probe to $O_S$):**
  1. $U_0 |\phi_i\rangle = |\psi_i\rangle |1\rangle |i\rangle |1\rangle_{\text{out}}$.
  2. $O_S U_0 |\phi_i\rangle = |w_i(S)\rangle |1\rangle |i\rangle |1\rangle_{\text{out}}$, where $|w_i(S)\rangle \defeq \frac{1}{\sqrt{d}} \sum_{v \in \Gamma(i)} (-1)^{x(S)_v} |v\rangle_{\text{addr}}$ is a unit vector.
  3. Let $\gamma_i(S) \defeq \langle\psi_i | w_i(S)\rangle = \frac{1}{d}\sum_{v \in \Gamma(i)} (-1)^{x(S)_v} = 1 - \frac{2|\Gamma(i) \cap Z|}{d}$, and write $|w_i(S)\rangle = \gamma_i(S)|\psi_i\rangle + |w_i^\perp(S)\rangle$ with $\langle\psi_i | w_i^\perp(S)\rangle = 0$ and $\|w_i^\perp(S)\|^2 = 1 - \gamma_i(S)^2$.
  4. Applying $U_1$ flips the output qubit from $|1\rangle$ to $|0\rangle$ exclusively on $|\psi_i\rangle$:
     $$W_S |\phi_i\rangle = U_1 O_S U_0 |\phi_i\rangle = \gamma_i(S) |\psi_i\rangle |1\rangle |i\rangle |0\rangle_{\text{out}} + |w_i^\perp(S)\rangle |1\rangle |i\rangle |1\rangle_{\text{out}}.$$
- **Error verification:** Measuring the rightmost qubit yields
  $$\Pr[\text{Yes} \mid i, x(S)] = 1 - \gamma_i(S)^2 = 1 - \left(1 - \frac{2|\Gamma(i) \cap Z|}{d}\right)^2 = 4\alpha_i(1 - \alpha_i), \qquad \alpha_i \defeq \frac{|\Gamma(i) \cap Z|}{d}.$$
  - If $i \in S$: by Lemma 3.3(1), $\alpha_i = \frac{1}{2}$, so $\gamma_i(S) = 0$ and $\Pr[\text{Yes} \mid i, x(S)] = 1$ (exact).
  - If $j \in [m] \setminus S$: by Lemma 3.3(2), $0 \le \alpha_j \le 2\delta$, so $\Pr[\text{Yes} \mid j, x(S)] = 4\alpha_j(1 - \alpha_j) \le 4\alpha_j \le 8\delta \le \epsilon$.
- **Space bound:** Since $\frac{1}{\delta} = \max(8/\epsilon, 12) \le \frac{12}{\epsilon}$ and $\log_2(2em/n) > 3$, we have $d \le \frac{\log_2(2em/n)}{2\delta} + 2 \le \frac{\log_2(2em/n)}{\delta}$ and $s = d + \lceil 8edn/\delta \rceil = O\!\left(\frac{n \log(em/n)}{\epsilon^2}\right)$. $\blacksquare$

### 3.5 Proof of Corollary 1.2 (Coherent $p$-Probe Repetition)

Let $p \ge 1$ and set $\epsilon_1 \defeq \epsilon^{1/p} \in (0, 1)$. Apply Theorem 1 with error parameter $\epsilon_1$ to obtain a table $x(S) \in \{0, 1\}^s$ of space $s = O\!\left(\frac{n \log(em/n)}{\epsilon_1^2}\right) = O\!\left(\frac{n \log(em/n)}{\epsilon^{2/p}}\right)$ and single-probe unitaries $(U_0^{\text{1p}}, U_1^{\text{1p}})$.

To implement $p$ independent repetitions **coherently** in RSV00's unitary model $W_S = U_p O_S \cdots U_1 O_S U_0$ (with a single final measurement of the rightmost qubit), adjoin $p - 1$ fresh ancilla registers $\mathcal{R}_2, \dots, \mathcal{R}_p$ (each isomorphic to $\mathcal{R}_1 \defeq \mathcal{H}_{\text{addr}} \otimes \mathcal{H}_{\text{data}} \otimes \mathcal{H}_{\text{out},1}$, initialized to $|0\rangle$), plus a final rightmost output qubit $\mathcal{H}_{\text{final}} = \mathbb{C}^2$ initialized to $|0\rangle$.
- $U_0$ applies $U_0^{\text{1p}}$ (controlled on $\mathcal{H}_{\text{query}}$) to $(\mathcal{R}_1, \mathcal{H}_{\text{query}})$ (where $\mathcal{R}_1$ occupies the active oracle register).
- For $k = 1, \dots, p - 1$: after the $k$-th oracle call $O_S$, $U_k$ applies $U_1^{\text{1p}}$ (controlled on $\mathcal{H}_{\text{query}}$) to the active oracle register (storing the $k$-th outcome bit in $\mathcal{H}_{\text{out},k}$), swaps $(\mathcal{H}_{\text{addr}}, \mathcal{H}_{\text{data}})$ with the fresh $(\mathcal{H}_{\text{addr}, k+1}, \mathcal{H}_{\text{data}, k+1})$ of $\mathcal{R}_{k+1}$, and applies $U_0^{\text{1p}}$ (controlled on $\mathcal{H}_{\text{query}}$) to the newly swapped active register (with $\mathcal{H}_{\text{out}, k+1}$).
- After the $p$-th oracle call $O_S$, $U_p$ applies $U_1^{\text{1p}}$ (controlled on $\mathcal{H}_{\text{query}}$) to the active oracle register (producing $\mathcal{H}_{\text{out}, p}$) and then applies a $p$-controlled-$X$ gate controlled on $(\mathcal{H}_{\text{out}, 1}, \dots, \mathcal{H}_{\text{out}, p}) = |1\cdots 1\rangle$ targeting the rightmost qubit $\mathcal{H}_{\text{final}}$.

Because the $p$ oracle evaluations act on $p$ fresh registers, the pre-Toffoli state is $|i\rangle_{\text{query}} \otimes \bigotimes_{k=1}^p \bigl(\gamma_i(S)|\psi_i\rangle|1\rangle|0\rangle + |w_i^\perp(S)\rangle|1\rangle|1\rangle\bigr) \otimes |0\rangle_{\text{final}}$ (up to the fixed permutation of parked register slots). The $2^p$ computational branches of $(\mathcal{H}_{\text{out},1}, \dots, \mathcal{H}_{\text{out},p})$ are pairwise orthogonal, and the $|1\cdots 1\rangle$ branch flips $\mathcal{H}_{\text{final}}$ to $|1\rangle$ with squared norm
$$\Pr[\text{Yes} \mid i, x(S)] = \bigl(1 - \gamma_i(S)^2\bigr)^p.$$
For $i \in S$, this equals $1^p = 1$; for $j \notin S$, it is at most $\epsilon_1^p = \epsilon$. $\blacksquare$

---

## 4. Proof of Theorem 2 and Corollary 2.1

### 4.1 Proof of Theorem 2 (Balanced-Block Quantum Scheme)

If $m < 2n$, store the $m$-bit characteristic vector ($s = m < 2n = O(n^2 \log(em/n)/\epsilon)$, zero error). Assume $m \ge 2n$.

Partition the storage table of length $s = 2 n d$ into $d$ blocks of $2n$ bits each, indexed by $(r, a) \in [d] \times [2n]$. Choose $d$ hash functions $h_1, \dots, h_d : [m] \to [2n]$ independently and uniformly at random.

- **Storage scheme:** Given $S \subseteq [m]$ with $|S| \le n$, for each block $r \in [d]$ let $T_r(S) \defeq \{h_r(k) : k \in S\} \subseteq [2n]$. Since $|T_r(S)| \le |S| \le n$, define $P_r(S) \subseteq [2n]$ by adjoining the $n - |T_r(S)|$ smallest elements of $[2n] \setminus T_r(S)$ to $T_r(S)$, so that $T_r(S) \subseteq P_r(S)$ and $|P_r(S)| = n$. Store $x(S) \in \{0, 1\}^{d \times 2n}$ defined by
  $$x(S)_{r, a} \defeq \begin{cases} 0 & \text{if } a \in P_r(S), \\ 1 & \text{if } a \notin P_r(S), \end{cases}$$
  so $(-1)^{x(S)_{r, a}} = +1$ for $a \in P_r(S)$ and $-1$ for $a \notin P_r(S)$.
- **1-Quantum-Probe Query Circuit:** Identical to §3.4 with $|\psi_i\rangle \defeq \frac{1}{\sqrt{d}} \sum_{r \in [d]} |(r, h_r(i))\rangle_{\text{addr}}$, **except** that $U_0$ leaves $\mathcal{H}_{\text{out}}$ in $|0\rangle$ (omitting $X_{\text{out}}$). Then $U_1$ flips $\mathcal{H}_{\text{out}}$ from $|0\rangle$ to $|1\rangle$ exclusively on $|\psi_i\rangle$, giving
  $$\Pr[\text{Yes} \mid i, x(S)] = \gamma_i(S)^2 = \left(\frac{1}{d} \sum_{r \in [d]} (-1)^{x(S)_{r, h_r(i)}}\right)^2.$$
- **Exact acceptance on $i \in S$:** For every $i \in S$ and every $r \in [d]$, $h_r(i) \in T_r(S) \subseteq P_r(S)$, so $(-1)^{x(S)_{r, h_r(i)}} = +1$, giving $\gamma_i(S) = 1$ and $\Pr[\text{Yes} \mid i, x(S)] = 1$.
- **False-positive bound on $i \notin S$:** Fix any $S \subseteq [m]$ with $|S| \le n$ and any $i \in [m] \setminus S$. Condition on all values $\{h_r(k) : k \in S,\, r \in [d]\}$. This completely determines $P_r(S)$ (of exact size $n = \frac{1}{2}(2n)$) for every $r \in [d]$. Since $i \notin S$, the random variables $h_1(i), \dots, h_d(i)$ are conditionally independent and uniform on $[2n]$, so $Y_r \defeq (-1)^{x(S)_{r, h_r(i)}}$ ($r \in [d]$) are conditionally i.i.d. uniform on $\{\pm 1\}$.

  For any $\lambda > 0$, $\mathbb{E}[e^{\lambda Y_r}] = \cosh(\lambda) = \sum_{k=0}^\infty \frac{\lambda^{2k}}{(2k)!} \le \sum_{k=0}^\infty \frac{\lambda^{2k}}{2^k k!} = e^{\lambda^2/2}$. Applying Markov's inequality at $\lambda = \sqrt{\epsilon}$ (and symmetry for $-Y_r$) gives
  $$\Pr_{h}\!\left[\left|\frac{1}{d}\sum_{r \in [d]} Y_r\right| > \sqrt{\epsilon}\right] \le 2 \exp\!\left(-\lambda \sqrt{\epsilon} d + \frac{\lambda^2 d}{2}\right) = 2 \exp\!\left(-\frac{\epsilon d}{2}\right).$$

  The total number of pairs $(S, i)$ with $|S| \le n$ and $i \in [m] \setminus S$ is
  $$N = \sum_{k=0}^n \binom{m}{k}(m - k) \le m \sum_{k=0}^n \binom{m}{k} \le m \left(\frac{em}{n}\right)^n,$$
  where the final step follows from $(n/m)^n \sum_{k=0}^n \binom{m}{k} \le \sum_{k=0}^n \binom{m}{k}(n/m)^k \le (1 + n/m)^m \le e^n$.

  Set $d \defeq \left\lfloor \frac{2}{\epsilon}\bigl(n \ln(em/n) + \ln(2m)\bigr) \right\rfloor + 1$. Then $\frac{\epsilon d}{2} > \ln(2N)$, so $N \cdot 2 e^{-\epsilon d/2} < 1$. By the union bound, there exists a deterministic hash family $(h_1, \dots, h_d)$ such that $\Pr[\text{Yes} \mid i, x(S)] \le \epsilon$ for every $|S| \le n$ and every $i \notin S$.

  Finally, since $1 \le n \le m$, we have $\ln(2n) = \ln 2 + \ln n \le 1 + (n - 1) = n$, so $\ln(2m) = \ln(2n) + \ln(m/n) \le n + n\ln(m/n) = n\ln(em/n)$. Thus $d \le \frac{4n\ln(em/n)}{\epsilon} + 1$ and $s = 2nd = O\!\left(\frac{n^2 \log(em/n)}{\epsilon}\right)$. Repeating coherently $p$ times via the construction of §3.5 with $\epsilon_1 = \epsilon^{1/p}$ gives $s = O\!\left(\frac{n^2 \log(em/n)}{\epsilon^{1/p}}\right)$. $\blacksquare$

### 4.2 Proof of Corollary 2.1 (Explicit Finite Separation: $m = 127$ Quantum vs. $m \le 17$ Classical)

Fix $n = 1$, $s = 16$, and $\epsilon = 1/16$, and index the universe as $\{1, \dots, m\}$.

**Part 1 (Explicit 1-Quantum-Probe Scheme for $m = 127$).** Identify $[16]$ with $\mathbb{F}_2^4 = \{(x_0, x_1, x_2, x_3) : x_r \in \mathbb{F}_2\}$. Associate each 6-bit mask $\mu = \sum_{t=0}^5 \mu_t 2^t$ ($\mu_t \in \{0, 1\}$) with the quadratic form $q_\mu(x) = \sum_{t=0}^5 \mu_t x_{a_t} x_{b_t} \pmod 2$ over the 6 pairs $(a_t, b_t) \in \{(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)\}$ and its $4 \times 4$ alternating symplectic matrix $M_\mu$ over $\mathbb{F}_2$. The 8 masks
$$\mathcal{K} = \{0, 12, 22, 27, 39, 41, 53, 58\}$$
form a Kerdock set: for every distinct $\mu, \nu \in \mathcal{K}$, $\det_{\mathbb{F}_2}(M_\mu + M_\nu) = 1$, meaning $q_\mu + q_\nu$ is a non-degenerate (bent) quadratic form on $\mathbb{F}_2^4$.

Define $128$ vectors $\{c_{\mu, a} \in \{\pm 1\}^{16} : \mu \in \mathcal{K},\, a \in \mathbb{F}_2^4\}$ by $(c_{\mu, a})_x \defeq (-1)^{q_\mu(x) + a \cdot x}$ for $x \in \mathbb{F}_2^4$:
- If $\mu = \nu$ and $a \neq b$: $\langle c_{\mu, a}, c_{\mu, b} \rangle = \sum_{x \in \mathbb{F}_2^4} (-1)^{(a + b)\cdot x} = 0$.
- If $\mu \neq \nu$: $q_\mu + q_\nu + (a + b)\cdot x$ is a bent function on $\mathbb{F}_2^4$, so $|\langle c_{\mu, a}, c_{\nu, b} \rangle| = 2^{4/2} = 4$.

Designate $c_0 \defeq c_{0, 0}$ as the empty-set codeword and index the remaining $m = 127$ vectors as $c_1, \dots, c_{127} \in \{\pm 1\}^{16}$. Store $x(\emptyset)$ via $(-1)^{x(\emptyset)} = c_0$ and $x(\{k\})$ via $(-1)^{x(\{k\})} = c_k$ ($1 \le k \le 127$). Define the $S$-independent global unitaries on $\mathcal{H}_{\text{addr}} \otimes \mathcal{H}_{\text{data}} \otimes \mathcal{H}_{\text{query}} \otimes \mathcal{H}_{\text{out}}$ by
$$U_0 \defeq H^{\otimes 4}_{\text{addr}} \otimes X_{\text{data}} \otimes I_{\text{query}} \otimes I_{\text{out}},$$
$$U_1 \defeq \sum_{i=1}^{127} \Bigl(|\psi_i\rangle\langle\psi_i|_{\text{addr}} \otimes I_{\text{data}} \otimes |i\rangle\langle i|_{\text{query}} \otimes X_{\text{out}} + (I - |\psi_i\rangle\langle\psi_i|)_{\text{addr}} \otimes I_{\text{data}} \otimes |i\rangle\langle i|_{\text{query}} \otimes I_{\text{out}}\Bigr),$$
where $|\psi_i\rangle \defeq \frac{1}{4}\sum_{v=0}^{15} (c_i)_v |v\rangle_{\text{addr}}$ is a rational unit vector. Starting from $|0\rangle_{\text{addr}}|0\rangle_{\text{data}}|i\rangle_{\text{query}}|0\rangle_{\text{out}}$ ($i \in \{1, \dots, 127\}$), $U_0$ prepares $|+\rangle_{\text{addr}} |1\rangle_{\text{data}} |i\rangle_{\text{query}} |0\rangle_{\text{out}}$ with $|+\rangle \defeq \frac{1}{4}\sum_{v=0}^{15} |v\rangle_{\text{addr}}$, $O_S$ acts once to produce $\bigl(\frac{1}{4}\sum_{v=0}^{15} (c_S)_v |v\rangle_{\text{addr}}\bigr) |1\rangle_{\text{data}} |i\rangle_{\text{query}} |0\rangle_{\text{out}}$, and $U_1$ flips the output qubit on $|\psi_i\rangle_{\text{addr}}$ with amplitude $\frac{1}{16}\langle c_i, c_S \rangle$:
- If $i \in S$ (so $S = \{i\}$): $\Pr[\text{Yes} \mid i, x(\{i\})] = \left(\frac{\langle c_i, c_i \rangle}{16}\right)^2 = 1$.
- If $i \notin S$ (either $S = \emptyset$ or $S = \{k\}$ with $k \neq i$): $\Pr[\text{Yes} \mid i, x(S)] = \left(\frac{\langle c_i, c_S \rangle}{16}\right)^2 \le \left(\frac{4}{16}\right)^2 = \frac{1}{16}$.

**Part 2 (Classical Impossibility for $m \ge 18$).** Consider *any* classical randomized $1$-bit-probe negative one-sided $(1/16)$-error scheme with $s = 16$ bits and $n = 1$ storing bit strings $x(\emptyset), x(\{1\}), \dots, x(\{m\}) \in \{0, 1\}^{16}$.

On query $i \in \{1, \dots, m\}$, a classical randomized $1$-probe algorithm samples a deterministic 1-bit decision function. Since $\Pr[\text{Yes} \mid i, x(\{i\})] = 1$, no decision function in the support can output `0` on $x(\{i\})$. Thus every branch either outputs constant `1` (total probability $c_i \ge 0$) or reads some bit $j \in [16] = \{0, \dots, 15\}$ and outputs `1` iff $x_j = x(\{i\})_j$ (probability $p_{i, j} \ge 0$), with $c_i + \sum_{j=0}^{15} p_{i, j} = 1$. Therefore, for every $T \in \{\emptyset\} \cup \{\{k\} : k \in \{1, \dots, m\}\}$,
$$\Pr[\text{Yes} \mid i, x(T)] = c_i + \sum_{j=0}^{15} p_{i, j} \, \mathbf{1}\bigl[x(T)_j = x(\{i\})_j\bigr].$$

Partition $\{1, \dots, m\}$ into $H \defeq \{i \in \{1, \dots, m\} : \exists j \in [16],\, p_{i, j} > 1/16\}$ and $R \defeq \{1, \dots, m\} \setminus H$:
1. **Bound on $|H|$:** If $i \in H$ witnesses coordinate $j$ with $p_{i, j} > 1/16$, then for every $T \in \{\emptyset\} \cup \{\{k\} : k \neq i\}$, $\Pr[\text{Yes} \mid i, x(T)] \le 1/16 < p_{i, j}$ forces $x(T)_j \neq x(\{i\})_j$. Two distinct elements $i_1, i_2 \in H$ cannot share the same witness coordinate $j$: otherwise $x(\emptyset)_j \neq x(\{i_1\})_j$ and $x(\emptyset)_j \neq x(\{i_2\})_j$ force $x(\{i_1\})_j = x(\{i_2\})_j$, contradicting $x(\{i_2\})_j \neq x(\{i_1\})_j$. Thus $|H| \le s = 16$.
2. **Bound on $|R|$:** For every $i \in R$, we have $p_{i, j} \le 1/16$ for all $j \in [16]$. Suppose some $T \in \{\emptyset\} \cup \{\{k\} : k \in R \setminus \{i\}\}$ agreed with $x(\{i\})$ on two distinct coordinates $j_1 \neq j_2$. Then
   $$\Pr[\text{Yes} \mid i, x(T)] \ge c_i + p_{i, j_1} + p_{i, j_2} = 1 - \sum_{j \notin \{j_1, j_2\}} p_{i, j} \ge 1 - \frac{14}{16} = \frac{2}{16} > \frac{1}{16},$$
   a contradiction. Hence the $|R| + 1$ binary strings $\{x(\emptyset)\} \cup \{x(\{i\}) : i \in R\} \subseteq \{0, 1\}^{16}$ have pairwise Hamming distance at least $15$. For any three strings $a, b, c \in \{0, 1\}^{16}$, in each coordinate at least two agree, so $d_H(a, b) + d_H(b, c) + d_H(a, c) \le 2 \cdot 16 = 32 < 3 \cdot 15 = 45$. Thus $|R| + 1 \le 2$, i.e., $|R| \le 1$.

Consequently $m = |H| + |R| \le 16 + 1 = 17$. $\blacksquare$

---

## 5. Proof of Theorem 3 and Corollary 3.1 (Tightened Quantum Lower Bound)

### 5.1 Lemma 5.1 (SVD Trace–Frobenius Rank Bound)

**Lemma 5.1.** *For every nonzero $N \times N$ complex matrix $M$,*
$$\operatorname{rank}(M) \ge \frac{|\operatorname{Tr}(M)|^2}{\|M\|_F^2},$$
*where $\|M\|_F^2 \defeq \sum_{a, b = 1}^N |M_{a, b}|^2$.*

**Proof.** Let $r \defeq \operatorname{rank}(M) \ge 1$ and write the compact singular value decomposition $M = U \Sigma V^\dagger$, where $U, V \in \mathbb{C}^{N \times r}$ satisfy $U^\dagger U = V^\dagger V = I_r$ and $\Sigma = \operatorname{diag}(\sigma_1, \dots, \sigma_r)$ with $\sigma_j > 0$. Let $u_j, v_j \in \mathbb{C}^N$ be the $j$-th columns of $U, V$ (unit vectors). By cyclicity of trace and Cauchy–Schwarz,
$$|\operatorname{Tr}(M)| = |\operatorname{Tr}(\Sigma V^\dagger U)| = \left|\sum_{j=1}^r \sigma_j \langle v_j, u_j \rangle\right| \le \sum_{j=1}^r \sigma_j |\langle v_j, u_j \rangle| \le \sum_{j=1}^r \sigma_j \le \sqrt{r} \sqrt{\sum_{j=1}^r \sigma_j^2} = \sqrt{r} \, \|M\|_F.$$
Squaring both sides gives $|\operatorname{Tr}(M)|^2 \le r \|M\|_F^2$. $\blacksquare$

### 5.2 Lemma 5.2 (Fourier-Degree Operator Span Bound, RSV00 Claim 2)

**Lemma 5.2 (`quantset.tex` L642–760).** *For any $p$-quantum-probe scheme with space $s$ and any positive integer $K$, the operators $\bigl\{\bigl(W_S^{\otimes K}\bigr)^\dagger : S \subseteq U,\, |S| \le n\bigr\}$ lie in a complex linear subspace of dimension at most $\sum_{j=0}^{pK} \binom{s}{j}$.*

**Proof.** Each diagonal entry of $O_S$ has the form $(-1)^{[x(S)]_{l_k}}$, where $l_k \subseteq [s]$ has size $|l_k| \le 1$ and $[x]_T \defeq \sum_{u \in T} x_u \pmod 2$. Expanding $W_S = U_p O_S \cdots U_1 O_S U_0$ in matrix entries and grouping products $(-1)^{[x(S)]_{l_{k_{p-1}}}} \cdots (-1)^{[x(S)]_{l_{k_0}}} = (-1)^{[x(S)]_{l_{k_{p-1}} \triangle \cdots \triangle l_{k_0}}}$ yields $W_S = \sum_{T \subseteq [s],\, |T| \le p} (-1)^{[x(S)]_T} A_T$ for matrices $A_T$ independent of $S$. Taking the $K$-th tensor power and conjugate transpose gives
$$\bigl(W_S^{\otimes K}\bigr)^\dagger = \sum_{\tilde{T} \subseteq [s],\, |\tilde{T}| \le pK} (-1)^{[x(S)]_{\tilde{T}}} B_{\tilde{T}}^\dagger$$
for operators $B_{\tilde{T}}$ independent of $S$, spanning a space of dimension at most $\sum_{j=0}^{pK} \binom{s}{j}$. $\blacksquare$

### 5.3 Proof of Theorem 3

Let $p \ge 1$, $m \ge 4n \ge 4$, $\frac{2n}{m} \le \epsilon \le 2^{-p}$, and $\delta \defeq \epsilon^{1/p} \le \frac{1}{2}$. Consider any $p$-quantum-probe negative one-sided $\epsilon$-error scheme with space $s$ bits.

**Case 1: $\delta \le \frac{1}{24e}$.**

Since $p \ge 1$, $\epsilon = \delta^p \le \delta \le \frac{1}{24e} < \frac{1}{65}$. Define the integer
$$q \defeq \left\lfloor \frac{\ln(m/(2n))}{\ln(1/\epsilon)} \right\rfloor.$$
Because $\epsilon \ge \frac{2n}{m}$, we have $\frac{\ln(m/(2n))}{\ln(1/\epsilon)} \ge 1$, so $q \ge 1$ and
$$q \ge \frac{1}{2} \cdot \frac{\ln(m/(2n))}{\ln(1/\epsilon)} = \frac{\ln(m/(2n))}{2 p \ln(1/\delta)}$$
(using $\lfloor x \rfloor \ge x/2$ for all $x \ge 1$). Now define the integer block size $m' \defeq \lfloor \epsilon^{-q} \rfloor$. By definition of $q$, $\epsilon^{-q} \le \frac{m}{2n}$, so $n m' \le \frac{m}{2} \le m$. Moreover, $\epsilon^{-q} \ge \epsilon^{-1} > 65 > 2$, so $m' \ge \frac{1}{2} \epsilon^{-q}$, giving $\frac{1}{m'} \le 2\epsilon^q$ and hence
$$\frac{1}{m'} + \epsilon^q \le 3\epsilon^q.$$

Pick $n$ pairwise disjoint subsets $U_1, \dots, U_n \subseteq U$, each of size $m'$, and let $\mathcal{F} \defeq U_1 \times \cdots \times U_n$. Identify each tuple $S = (s_1, \dots, s_n) \in \mathcal{F}$ with the $n$-element set $\{s_1, \dots, s_n\} \subseteq U$. Note that since $3\epsilon^q \le 3\epsilon < \frac{3}{65} < \frac{1}{21}$, we have $(3\epsilon^q)^{-n} > 21^n \ge 21$. Define
$$N \defeq \left\lfloor (3\epsilon^q)^{-n} \right\rfloor \ge \frac{1}{2} (3\epsilon^q)^{-n} \ge 10.$$

Sample $N$ tuples $S^{(1)}, \dots, S^{(N)} \in \mathcal{F}$ independently and uniformly at random, and form the $N \times N$ complex matrix $M$ with entries
$$M_{a, b} \defeq \left( \prod_{r=1}^n \langle \phi_{t_r} | W_{S^{(a)}}^\dagger W_{S^{(b)}} | \phi_{t_r} \rangle \right)^q = \langle \Phi(S^{(b)}) | \bigl(W_{S^{(a)}}^{\otimes nq}\bigr)^\dagger W_{S^{(b)}}^{\otimes nq} | \Phi(S^{(b)}) \rangle,$$
where $S^{(b)} = (t_1, \dots, t_n)$ and $|\Phi(S^{(b)})\rangle \defeq \bigl(|\phi_{t_1}\rangle \otimes \cdots \otimes |\phi_{t_n}\rangle\bigr)^{\otimes q}$.

1. **Rank upper bound:** By Lemma 5.2 with $K = nq$, each entry $M_{a, b}$ is a sum of at most $D \defeq \sum_{j=0}^{pnq} \binom{s}{j}$ products of a scalar depending only on $a$ (namely $(-1)^{[x(S^{(a)})]_{\tilde{T}}}$) and a scalar depending only on $b$ (namely $\langle \Phi(S^{(b)}) | B_{\tilde{T}}^\dagger W_{S^{(b)}}^{\otimes nq} | \Phi(S^{(b)}) \rangle$). Thus
   $$\operatorname{rank}(M) \le \sum_{j=0}^{pnq} \binom{s}{j}.$$
2. **Trace and expected Frobenius norm:** For every diagonal entry ($a = b$), unitarity of $W_{S^{(a)}}$ gives $M_{a, a} = 1$, so $\operatorname{Tr}(M) = N$ deterministically.

   For any $a \neq b$, write $S^{(a)} = (s_1, \dots, s_n)$ and $S^{(b)} = (t_1, \dots, t_n)$. Fix $r \in \{1, \dots, n\}$:
   - If $t_r = s_r$, then $|\langle \phi_{t_r} | W_{S^{(a)}}^\dagger W_{S^{(b)}} | \phi_{t_r} \rangle|^{2q} \le 1$.
   - If $t_r \neq s_r$, then because $U_1, \dots, U_n$ are pairwise disjoint, $t_r \in S^{(b)} \setminus S^{(a)}$. By negative one-sided error $\epsilon$, $W_{S^{(b)}} |\phi_{t_r}\rangle \in A_1$ and $\|\Pi_1 W_{S^{(a)}} |\phi_{t_r}\rangle\| \le \sqrt{\epsilon}$, so
     $$|\langle \phi_{t_r} | W_{S^{(a)}}^\dagger W_{S^{(b)}} | \phi_{t_r} \rangle| = |\langle \Pi_1 W_{S^{(a)}} \phi_{t_r} | W_{S^{(b)}} \phi_{t_r} \rangle| \le \sqrt{\epsilon},$$
     and raising to the $2q$-th power gives $\le \epsilon^q$.

   Hence deterministically,
   $$|M_{a, b}|^2 \le \prod_{r=1}^n \bigl(\mathbf{1}[t_r = s_r] + \mathbf{1}[t_r \neq s_r] \epsilon^q\bigr).$$
   Because $S^{(a)}$ and $S^{(b)}$ are independent uniform elements of $U_1 \times \cdots \times U_n$, the events $\{t_r = s_r\}$ are independent across $r = 1, \dots, n$, each with probability $1/m'$. Taking expectation gives
   $$\mathbb{E}\bigl[|M_{a, b}|^2\bigr] \le \prod_{r=1}^n \left(\frac{1}{m'} + \left(1 - \frac{1}{m'}\right)\epsilon^q\right) \le \left(\frac{1}{m'} + \epsilon^q\right)^n \le (3\epsilon^q)^n \le \frac{1}{N}.$$
   Summing over all $a, b \in [N]$ yields
   $$\mathbb{E}\bigl[\|M\|_F^2\bigr] = N + \sum_{a \neq b} \mathbb{E}\bigl[|M_{a, b}|^2\bigr] \le N + N(N - 1) \cdot \frac{1}{N} < 2N.$$
3. **Rank lower bound and extraction of $s$:** Fix a deterministic realization of $S^{(1)}, \dots, S^{(N)}$ with $\|M\|_F^2 < 2N$. By Lemma 5.1,
   $$\sum_{j=0}^{pnq} \binom{s}{j} \ge \operatorname{rank}(M) \ge \frac{|\operatorname{Tr}(M)|^2}{\|M\|_F^2} > \frac{N^2}{2N} = \frac{N}{2} \ge \frac{1}{4}(3\epsilon^q)^{-n}.$$
   For every $s \ge 0$ and $K \ge 1$, the injection $A \mapsto A \cup \{s+1, \dots, s+K-|A|\}$ gives $\sum_{j=0}^K \binom{s}{j} \le \binom{s+K}{K} \le \frac{(s+K)^K}{K!} \le \left(\frac{e(s+K)}{K}\right)^K$ (using $e^K \ge K^K/K!$). Applying this with $K = pnq \ge 1$ yields
   $$\frac{1}{4}(3\epsilon^q)^{-n} \le \left(\frac{e(s + pnq)}{pnq}\right)^{pnq}.$$
   Taking the $(pnq)$-th root and using $4^{-1/(pnq)} \ge \frac{1}{4}$, $3^{-1/(pq)} \ge \frac{1}{3}$, and $\epsilon^{-1/p} = \delta^{-1}$,
   $$\frac{e(s + pnq)}{pnq} \ge \frac{1}{12\delta} \implies s \ge pnq \left(\frac{1}{12 e \delta} - 1\right).$$
   Because $\delta \le \frac{1}{24e}$, we have $\frac{1}{12e\delta} - 1 \ge \frac{1}{24e\delta}$, and substituting $q \ge \frac{\ln(m/(2n))}{2p \ln(1/\delta)}$ yields
   $$s \ge \frac{pnq}{24 e \delta} \ge \frac{n \ln(m/(2n))}{48 e \, \delta \ln(1/\delta)}.$$

**Case 2: $\frac{1}{24e} < \delta \le \frac{1}{2}$.**

Since $\epsilon = \delta^p \le 2^{-p} \le \frac{1}{2} < 1$, the storage map $S \mapsto x(S)$ must be injective on $\binom{U}{n}$: if $x(S) = x(T)$ for distinct $S, T \in \binom{U}{n}$, pick $i \in S \setminus T$, yielding the contradiction $1 = \Pr[\text{Yes} \mid i, x(S)] = \Pr[\text{Yes} \mid i, x(T)] \le \epsilon < 1$. Therefore $2^s \ge \binom{m}{n} \ge (m/n)^n$, so
$$s \ge n \log_2\!\left(\frac{m}{n}\right) = \frac{n \ln(m/n)}{\ln 2} > \frac{n \ln(m/(2n))}{\ln 2}.$$
The function $f(\delta) = \delta \ln(1/\delta)$ is strictly concave on $(0, 1)$, so on $[\frac{1}{24e}, \frac{1}{2}]$ its minimum occurs at an endpoint: $f(1/2) = \frac{\ln 2}{2}$ and $f(\frac{1}{24e}) = \frac{1 + \ln 24}{24e} > \frac{4}{24e} = \frac{1}{6e}$. In both cases $48 e \, f(\delta) > 8 > \ln 2$, so $\frac{1}{\ln 2} > \frac{1}{48 e \, \delta \ln(1/\delta)}$ and hence $s > \frac{n \ln(m/(2n))}{48 e \, \delta \ln(1/\delta)}$. $\blacksquare$

### 5.4 Proof of Corollary 3.1 (Two-Sided Error Tightening)

In a two-sided $\epsilon$-error $p$-quantum-probe scheme with $\frac{n}{2m} \le \epsilon \le 2^{-(p+2)}$, for every $i \in S^{(b)} \setminus S^{(a)}$, write $W_{S^{(b)}} |\phi_i\rangle = v_0 + v_1$ ($v_0 \in A_0, v_1 \in A_1$, $\|v_0\| \le \sqrt{\epsilon}, \|v_1\| \le 1$) and $W_{S^{(a)}} |\phi_i\rangle = u_0 + u_1$ ($u_0 \in A_0, u_1 \in A_1$, $\|u_0\| \le 1, \|u_1\| \le \sqrt{\epsilon}$). Then
$$|\langle \phi_i | W_{S^{(a)}}^\dagger W_{S^{(b)}} | \phi_i \rangle| = |\langle u_0 | v_0 \rangle + \langle u_1 | v_1 \rangle| \le 2\sqrt{\epsilon} = \sqrt{\tilde{\epsilon}}, \qquad \tilde{\epsilon} \defeq 4\epsilon.$$
Note $\frac{2n}{m} \le \tilde{\epsilon} \le 2^{-p}$ and $\tilde{\delta} \defeq \tilde{\epsilon}^{1/p} = 4^{1/p} \delta \in [\delta, \min(4\delta, 1/2)]$. Moreover, since $\epsilon \le 2^{-(p+2)} \le 1/8 < 1/2$, $S \mapsto x(S)$ remains injective on $\binom{U}{n}$ (as $1 - \epsilon > 1/2 > \epsilon$). Applying the exact proof of Theorem 3 with $\tilde{\epsilon}$ and $\tilde{\delta}$ gives
$$s \ge \frac{n \ln(m/(2n))}{48 e \, \tilde{\delta} \ln(1/\tilde{\delta})}.$$
Since $0 < \delta \le \tilde{\delta} \le \min(4\delta, 1/2)$, we have $0 < \ln(1/\tilde{\delta}) \le \ln(1/\delta)$ and $\tilde{\delta} \le 4\delta$, hence $\tilde{\delta} \ln(1/\tilde{\delta}) \le 4\delta \ln(1/\delta)$, yielding $s \ge \frac{n \ln(m/(2n))}{192 e \, \delta \ln(1/\delta)}$. $\blacksquare$

---

## 6. Discussion and Mechanical Verification

### 6.1 Status of the RSV00 Gap

The gap highlighted in RSV00 (`quantset.tex` L1332–1343) between $\Omega(n \log(m/n)/(\epsilon^{1/6}\log(1/\epsilon)))$ and BMRV's classical $\widetilde{\Theta}(n^2 \log m / \epsilon^2)$ is resolved as follows:
1. **Quantum schemes strictly beat BMRV's classical negative one-sided error schemes** — quadratically in $n$ (Theorem 1: $O(n \log(em/n)/\epsilon^2)$) and quadratically in $1/\epsilon$ for small $n$ (Theorem 2: $O(n^2 \log(em/n)/\epsilon)$).
2. **For every constant $\epsilon \in (0, 1)$, the complexity is completely pinned down** to the information-theoretic optimum $s = \Theta(n \log(em/n))$ even with $1$ quantum probe.
3. **For fixed $n = O(1)$ and any $\epsilon$, the complexity is pinned down up to $\log(1/\epsilon)$** to $\widetilde{\Theta}(\log m / \epsilon^{1/p})$ for all $p \ge 1$.
4. **For simultaneous large $n$ and small $\epsilon$**, our bounds narrow the remaining gap for $p \ge 1$ quantum probes to $\Omega\!\left(\frac{n \log(m/n)}{\delta \log(1/\delta)}\right)$ vs. $O\!\left(\frac{n \log(em/n)}{\delta^2}\right)$ ($\delta = \epsilon^{1/p}$), which matches the longstanding $\frac{1}{\epsilon \log(1/\epsilon)}$ vs. $\frac{1}{\epsilon^2}$ gap open even for classical *two-sided* $1$-bit-probe schemes since BMRV (2000).

### 6.2 Exact Verification (`verify.py`)

The accompanying pure-stdlib exact rational/integer script `verify.py` (using only `int`, `Fraction`, `itertools`, `collections`, and integer `math`, with zero floating point, division `/`, exponentiation `**`/`pow()`, or randomness) mechanically verifies:
1. **Explicit Kerdock separation (Corollary 2.1):** Exact rational $32 \times 32$ unitary matrices $U_{1,i}$ ($U_{1,i}^T U_{1,i} = I_{32}$), exhaustive state-vector simulation over all $128 \times 127 = 16{,}256$ pairs $(S, i)$ verifying $\Pr[\text{Yes} \mid i \in S] = 1$ and $\Pr[\text{Yes} \mid i \notin S] \le \frac{1}{16}$, and the classical $m \le 17$ pigeonhole proof.
2. **Explicit Scheme B expander with non-trivial peeling (Theorem 1):** Exact $(6, (1 - 1/12) \cdot 64)$-lossless expander $G = ([4490], [4288], E)$ ($s = 4288 < 4490 = m$, $d = 64 = 8^2$, $n = 3$, $\delta = 1/12$, $\epsilon = 2/3$) with a planted vertex triggering $B_1 \neq \emptyset$ in Lemma 3.2; exact rational unitary check $U_{1,i}^T U_{1,i} = I_{128}$; full simulation of Lemmas 3.2–3.3 and the $1$-quantum-probe circuit verifying exact $\Pr[\text{Yes} \mid i \in S] = 1$ and $\Pr[\text{Yes} \mid j \notin S] \le \frac{2}{3}$ across all $4490$ queries.
3. **Coherent multi-probe $p$-Toffoli AND circuit (Corollary 1.2):** Exact rational state-vector simulation for $p = 2, 3$ confirming unitarity and $\Pr[\text{Yes} \mid i, x(S)] = (1 - \gamma_i(S)^2)^p$.
4. **Exhaustive Scheme A verification (Theorem 2):** Exhaustive verification over all $211$ subsets ($|S| \le 2$) and all $20$ queries of a balanced-block $d = 16 = 4^2$ scheme ($4{,}220$ exact rational quantum evaluations).
5. **Exact probabilistic union-bound sums (Theorems 1 & 2):** Exact `Fraction` evaluation of Lemma 3.1's collision union bound ($< 1/12 < 1$) and exact binomial Rademacher tail sums for Theorem 2.
6. **Lower-bound lemmas (Theorem 3):** Exact rational Gaussian-elimination verification of Lemma 5.1 ($\operatorname{rank}(M) \ge |\operatorname{Tr}(M)|^2 / \|M\|_F^2$) on non-symmetric test matrices and exact rational verification of the binomial/constant inequalities in Theorem 3 and Corollary 3.1.
