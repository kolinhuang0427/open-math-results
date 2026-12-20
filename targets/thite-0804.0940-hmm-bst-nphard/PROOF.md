# Proof of Strong NP-Hardness of Optimum BSTs on the Hierarchical Memory Model ($h = \Omega(n)$)

- **Target:** `targets/thite-0804.0940-hmm-bst-nphard/`
- **Origin & Age:** Shripad Thite, *"Optimum Binary Search Trees on the Hierarchical Memory Model"*, M.S. Thesis, Department of Computer Science, University of Illinois at Urbana-Champaign, CSL Technical Report `UILU-ENG-00-2215 ACT-142` (November 2000); `arXiv:0804.0940v1` (`cs.DS`, 2008-04-07). **Age: 26.1 years** (from Nov 2000 thesis).
- **Verbatim Conjecture (`0804.0940.src`, `4openconclusion.tex` L117–121):**
  > **Conjecture.** *The problem of constructing a BST of minimum cost on the HMM with $h = \Omega(n)$ levels in the memory hierarchy is NP-hard.*
- **Verdict:** **TRUE (Proved — Strongly NP-hard; decision version is strongly NP-complete).**

---

## 1. Exact Problem Statement & Both Thesis Cost Conventions

We follow Thite's exact definitions in `3main.tex` L40–175 (`Problem \ref{problem_BST4HMM}`) and `4openconclusion.tex` L154–204.

An instance consists of:
- $n$ ordered keys $x_1 < x_2 < \dots < x_n$,
- non-negative internal access frequencies $p_1, \dots, p_n \ge 0$ and external access frequencies $q_0, \dots, q_n \ge 0$ (as noted in `4openconclusion.tex` L163–165, scaling all frequencies by a positive constant—e.g. dividing by $\sum_i p_i + \sum_j q_j$ to obtain probabilities summing to $1$—multiplies every tree's cost by the same positive constant and leaves the optimum unchanged),
- a memory hierarchy of $h$ levels with sizes $m_1, \dots, m_h \ge 1$ and strictly increasing positive integer access costs $1 \le c_1 < c_2 < \dots < c_h$, equivalently a non-decreasing step function $\mu : \{1, \dots, N_{\mathrm{slot}}\} \to \mathbb{Z}_{>0}$ taking exactly $h$ distinct values.

For a binary search tree (BST) $T$ on $x_1, \dots, x_n$, let $V(T)$ be its $n$ internal nodes and $Z(T) = \{z_0, \dots, z_n\}$ be its $n+1$ external leaves. For each node $v$, let $w(T_v)$ denote the total frequency in the subtree $T_v$ rooted at $v$ (with $w(T_{z_j}) = q_j$). The thesis uses two slightly different slot-assignment conventions for external nodes:

- **Convention A (`3main.tex` L136–157):** $N_{\mathrm{slot}} = n$, a bijection $\phi : V(T) \to \{1, \dots, n\}$ assigns internal nodes to memory slots, and each external node $z_j$ inherits its parent's slot $\phi(z_j) := \phi(\pi(z_j))$:
  $$\mathrm{cost}_A(\langle T, \phi \rangle) = \sum_{i=1}^{n} w(T_{x_i})\,\mu(\phi(x_i)) + \sum_{j=0}^{n} q_j\,\mu(\phi(\pi(z_j))).$$
- **Convention B (`4openconclusion.tex` L167–200):** $N_{\mathrm{slot}} = 2n+1$, and a bijection $\phi : V(T) \cup Z(T) \to \{1, \dots, 2n+1\}$ assigns all $2n+1$ nodes to distinct memory slots:
  $$\mathrm{cost}_B(\langle T, \phi \rangle) = \sum_{v \in V(T) \cup Z(T)} w(T_v)\,\mu(\phi(v)).$$

**Common Core ($q_0 = \dots = q_n = 0$).** When $q_0 = \dots = q_n = 0$, every external node has weight $w(T_{z_j}) = 0$. In Convention B, any bijection mapping all $n+1$ zero-weight external nodes to slots $n+1, \dots, 2n+1$ achieves zero external cost, so **both Convention A and Convention B reduce identically** to:
$$\mathrm{cost}(T) := \min_{\phi : V(T) \xrightarrow{\sim} \{1,\dots,n\}} \sum_{v \in V(T)} w(T_v)\,\mu(\phi(v)) = \sum_{k=1}^{n} \mu(k)\,w_{(k)}(T),$$
where $w_{(1)}(T) \ge w_{(2)}(T) \ge \dots \ge w_{(n)}(T)$ are the $n$ internal subtree weights $w(T_v) = \sum_{x_i \in T_v} p_i$ sorted in non-increasing order. (The equality follows directly from the rearrangement inequality, and is also `Lemma \ref{lemma_heap}` / `Lemma \ref{lemma_greedyalg}` of `3main.tex` L208–277.)

**Monotonicity Observation.** Because $\mu(1) \le \dots \le \mu(n)$ are strictly positive, the functional $W \mapsto \sum_{k=1}^m \mu(k)\,w_{(k)}$ on $m$-element multisets of positive numbers is **strictly componentwise monotone**: if $a_{(k)} \le b_{(k)}$ for all $k$ with at least one strict inequality, then $\sum_{k=1}^m \mu(k) a_{(k)} < \sum_{k=1}^m \mu(k) b_{(k)}$. In particular, replacing any element $w_i$ by a strictly smaller value $w_i' < w_i$ while keeping all other elements fixed strictly decreases $\sum_{k=1}^m \mu(k) w_{(k)}$.

---

## 2. Main Results

**Theorem 1 (Strong NP-Hardness with $h = \Omega(n)$ Essential Levels).**
*The decision problem of determining whether there exists a BST $T$ on $n$ keys with positive integer internal frequencies $p_1, \dots, p_n \ge 1$ ($q_0 = \dots = q_n = 0$) and a memory hierarchy of $h > n/4$ distinct positive integer cost levels $1 \le \mu(1) \le \dots \le \mu(n)$ achieving $\mathrm{cost}(T) \le \tau$ is **strongly NP-complete** (all frequencies, costs, and $\tau$ are polynomially bounded in $n$). In particular, constructing a minimum-cost BST on the HMM with $h = \Omega(n)$ levels is strongly NP-hard under both Convention A and Convention B.*

**Corollary 1 (Strictly Distinct Memory Costs, $h = n$).**
*Strong NP-hardness holds even when every memory location has a strictly distinct cost: $1 \le \mu'(1) < \mu'(2) < \dots < \mu'(n)$ (i.e., $h = n$ and $m_1 = \dots = m_n = 1$).*

**Corollary 2 (Strictly Positive Internal & External Frequencies under Both Conventions).**
*Strong NP-hardness with strictly distinct memory costs ($h = n$ under Convention A, $h = 2n+1$ under Convention B) holds even when all internal and external frequencies are strictly positive integers $p_i, q_j \ge 1$ (equivalently, strictly positive probabilities summing to $1$), simultaneously under both Convention A (`3main.tex`) and Convention B (`4openconclusion.tex`).*

**Membership in NP.** Given $(p, q, \mu, \tau)$, a certificate is a pair $\langle T, \phi \rangle$ (a BST on $n$ keys and a bijection $\phi$), whose exact integer cost $\mathrm{cost}_A(\langle T, \phi \rangle)$ or $\mathrm{cost}_B(\langle T, \phi \rangle)$ can be evaluated in $O(n)$ arithmetic operations.

---

## 3. Step 1: Self-Contained Reduction from 3DM to Balanced Restricted-N3DM

We reduce directly from **3-Dimensional Matching (`3DM`)**, which is strongly NP-complete (Karp 1972; Garey & Johnson `[SP1]`): given $q \ge 1$ and a set $T = \{e_1, \dots, e_t\} \subseteq [q]^3$ of $t$ triples (where $[q] = \{1, \dots, q\}$), decide whether there is a subset $M \subseteq T$ of size $q$ such that every coordinate $i \in [q]$ appears once in the first coordinate, once in the second, and once in the third.

**Definition (Balanced Restricted-N3DM).** Given a list $P = \big((x_1, y_1), \dots, (x_r, y_r)\big)$ of $r$ pairs of positive integers ($r$ even, $k^* = r/2$) and three target multisets $X^*, Y^*, D^*$ of size $k^*$ with $X^*$ a submultiset of $\mathrm{mset}_P(x) := \{\!\{x_1, \dots, x_r\}\!\}$, decide whether there exists an index set $S \subseteq \{1, \dots, r\}$ of size $|S| = k^*$ such that:
$$\{\!\{x_j : j \in S\}\!\} = X^*, \qquad \{\!\{y_j : j \in S\}\!\} = Y^*, \qquad \{\!\{x_j + y_j : j \in S\}\!\} = D^*.$$

**Lemma 1 (3DM $\le_p$ Balanced Restricted-N3DM).**
*Given any `3DM` instance $(q, T)$ with $q \ge 1$ and $t = |T|$ triples in which every $i \in [q]$ appears in $d_A(i) \ge 1$ triples in coordinate 1, $d_B(j) \ge 1$ in coordinate 2, and $d_C(k) \ge 1$ in coordinate 3, one can construct in polynomial time a Balanced Restricted-N3DM instance $(P, X^*, Y^*, D^*)$ with:*
1. $r = 6t$ pairs, $k^* = 3t = r/2$;
2. all $3t$ values in $Y^*$ pairwise distinct, and all $3t$ values in $D^*$ pairwise distinct;
3. all integers bounded by $U \le 1000qt + 30q + 2$;
4. *$(P, X^*, Y^*, D^*)$ is a YES-instance if and only if $(q, T)$ has a 3-dimensional matching.*

*(If any coordinate element has degree $0$, then $(q, T)$ is trivially a NO-instance; our full reduction outputs a fixed constant-size NO-instance of HMM-BST on $n = 11$ keys, verified exhaustively in Section 7.)*

*Proof.* Define $6q$ strictly positive, pairwise distinct integers for the elements of $A, B, C$:
$$\begin{aligned}
A_{\mathrm{unsel}}(i) &:= 10i, & A_{\mathrm{sel}}(i) &:= 10i + 1 & (1 \le i \le q), \\
B_{\mathrm{unsel}}(j) &:= 10(q+j), & B_{\mathrm{sel}}(j) &:= 10(q+j) + 1 & (1 \le j \le q), \\
C_{\mathrm{sel}}(k) &:= 10(2q+k), & C_{\mathrm{unsel}}(k) &:= 10(2q+k) + 2 & (1 \le k \le q).
\end{aligned}$$
All $6q$ values lie in $[10, 30q+2]$ and are pairwise distinct since each pair lies in $[10u, 10u+2]$ for distinct $u \in [3q]$.

For each triple $e_s = (i_s, j_s, k_s) \in T$ ($s = 1, \dots, t$), set $Y_s := 1000qs$ and define three $y$-coordinates and three target sums:
$$y_{s,1} := Y_s, \quad y_{s,2} := Y_s + 1, \quad y_{s,3} := Y_s + 2,$$
$$d_{s,1} := Y_s + 10i_s + 1, \quad d_{s,2} := Y_s + 10(q+j_s) + 2, \quad d_{s,3} := Y_s + 10(2q+k_s) + 2.$$
Add the following $6$ pairs for triple $s$ to $P$:
- **Selected triple ($\mathrm{Sel}_s$):** $(A_{\mathrm{sel}}(i_s), y_{s,1})$, $(B_{\mathrm{sel}}(j_s), y_{s,2})$, $(C_{\mathrm{sel}}(k_s), y_{s,3})$, whose sums are $d_{s,1}, d_{s,2}, d_{s,3}$ respectively;
- **Unselected triple ($\mathrm{Unsel}_s$):** $(A_{\mathrm{unsel}}(i_s), y_{s,2})$, $(B_{\mathrm{unsel}}(j_s), y_{s,3})$, $(C_{\mathrm{unsel}}(k_s), y_{s,1})$, whose sums are:
  $$\begin{aligned}
  A_{\mathrm{unsel}}(i_s) + y_{s,2} &= 10i_s + (Y_s + 1) = d_{s,1}, \\
  B_{\mathrm{unsel}}(j_s) + y_{s,3} &= 10(q+j_s) + (Y_s + 2) = d_{s,2}, \\
  C_{\mathrm{unsel}}(k_s) + y_{s,1} &= (10(2q+k_s) + 2) + Y_s = d_{s,3}.
  \end{aligned}$$
Set $Y^* := \{y_{s,\alpha} : 1 \le s \le t,\, \alpha \in \{1,2,3\}\}$, $D^* := \{d_{s,\alpha} : 1 \le s \le t,\, \alpha \in \{1,2,3\}\}$, and define the target multiset $X^*$ (of size $\sum_i d_A(i) + \sum_j d_B(j) + \sum_k d_C(k) = 3t$) to contain:
- $1$ copy of $A_{\mathrm{sel}}(i)$ and $d_A(i) - 1$ copies of $A_{\mathrm{unsel}}(i)$ for each $i \in [q]$;
- $1$ copy of $B_{\mathrm{sel}}(j)$ and $d_B(j) - 1$ copies of $B_{\mathrm{unsel}}(j)$ for each $j \in [q]$;
- $1$ copy of $C_{\mathrm{sel}}(k)$ and $d_C(k) - 1$ copies of $C_{\mathrm{unsel}}(k)$ for each $k \in [q]$.

Because $d_A(i), d_B(j), d_C(k) \ge 1$ and each $A_{\mathrm{sel}}(i), A_{\mathrm{unsel}}(i)$ appears $d_A(i)$ times in $P$ (and similarly for $B, C$), $X^*$ is a valid submultiset of $\mathrm{mset}_P(x)$. Since $10i_s + 1 < 10(q+j_s) + 2 < 10(2q+k_s) + 2 \le 30q + 2 < 1000q$, all $3t$ values of $Y^*$ are pairwise distinct, all $3t$ values of $D^*$ are pairwise distinct, and the $6$ pairs of triple $s$ are the **only** pairs in $P$ whose $y$-coordinate lies in $\{y_{s,1}, y_{s,2}, y_{s,3}\}$ or whose sum lies in $\{d_{s,1}, d_{s,2}, d_{s,3}\}$.

Now check the equivalence:
- **($\Rightarrow$)** Given a matching $M \subseteq T$ of size $q$, let $S$ contain $\mathrm{Sel}_s$ for $e_s \in M$ and $\mathrm{Unsel}_s$ for $e_s \notin M$. Then $|S| = 3t$, each $y_{s,\alpha}$ and $d_{s,\alpha}$ is covered once, and each $i \in [q]$ contributes $1$ copy of $A_{\mathrm{sel}}(i)$ and $d_A(i) - 1$ copies of $A_{\mathrm{unsel}}(i)$ (and likewise for $B, C$), so $\{\!\{x_j : j \in S\}\!\} = X^*$.
- **($\Leftarrow$)** Suppose $S \subseteq \{1, \dots, 6t\}$ satisfies the three multiset constraints. For each triple $s$, the three values $d_{s,1}, d_{s,2}, d_{s,3}$ must each be hit once by $S$, and $y_{s,1}, y_{s,2}, y_{s,3}$ must each be used once by $S$. The two pairs in $P$ summing to $d_{s,1}$ use $y_{s,1}$ (in $\mathrm{Sel}_s$) or $y_{s,2}$ (in $\mathrm{Unsel}_s$); those summing to $d_{s,2}$ use $y_{s,2}$ or $y_{s,3}$; those summing to $d_{s,3}$ use $y_{s,3}$ or $y_{s,1}$. This bipartite matching on a 6-cycle has exactly two perfect matchings: $\mathrm{Sel}_s$ or $\mathrm{Unsel}_s$. Let $M := \{e_s \in T : S \text{ picks } \mathrm{Sel}_s\}$. Matching $X^*$ forces every $A_{\mathrm{sel}}(i), B_{\mathrm{sel}}(j), C_{\mathrm{sel}}(k)$ to occur exactly once across $s \in M$, so $M$ is an exact 3-dimensional matching of $(q, T)$. $\square$

---

## 4. Step 2: Reduction from Balanced Restricted-N3DM to HMM-BST

Given any instance $(P, X^*, Y^*, D^*)$ of Balanced Restricted-N3DM with $r \ge 2$ pairs $P = ((x_1, y_1), \dots, (x_r, y_r))$, target size $k^* \in \{1, \dots, r-1\}$ (for Lemma 1, $r = 6t$ and $k^* = 3t$), and $X^* \subseteq \mathrm{mset}_P(x)$, define the complementary unchosen target multiset $\bar{V}^* := \mathrm{mset}_P(x) \setminus X^*$ of size $r - k^*$. Sort the three target multisets in non-increasing order:
$$d^*_{(1)} \ge \dots \ge d^*_{(k^*)}, \qquad \bar{v}^*_{(1)} \ge \dots \ge \bar{v}^*_{(r-k^*)}, \qquad h^*_{(1)} \ge \dots \ge h^*_{(k^*)}.$$
Let $U := \max\big(\{x_j, y_j, x_j + y_j : 1 \le j \le r\} \cup Y^* \cup D^*\big) \ge 2$, and set $d_j := x_j + y_j$ for each $j \in \{1, \dots, r\}$.

### 4.1 Explicit Polynomial-Size Integer Parameters

Define positive integers:
$$\begin{aligned}
C_1 &:= r^2 + 2, & R &:= 10\,(U + C_1), \\
C_2 &:= 1000\,R, & C_{3A} &:= 2000\,R, \qquad C_{3B} := 4000\,R, \qquad C_4 := 5000\,R.
\end{aligned}$$
For each $j \in \{1, \dots, r\}$, define the raw bias and shifted positive integer bias:
$$r_j := C_2 d_j - C_{3B} x_j + C_4 y_j - (d_j^2 - x_j^2 + y_j^2), \qquad L_0 := \max\!\big(1,\; 1 - \min_{1 \le j \le r} r_j\big), \qquad \tilde{\ell}_j := L_0 + r_j \ge 1.$$
Define the micro-offset upper bound and band separation scale:
$$\Lambda := \max\!\Big(\max_{1 \le j \le r} \tilde{\ell}_j,\;\; C_{3A}\,U\Big), \qquad \tilde{M} := (r + 10)\,\Lambda + 1.$$

### 4.2 Ordered Keys, Frequencies, and Memory Hierarchy

We construct $n := 4r - 1$ ordered keys partitioned into $r$ disjoint **3-key blocks** $B_1, \dots, B_r$ separated by $r - 1$ heavy **separator keys** $S_1, \dots, S_{r-1}$:
$$\underbrace{a_1, b_1, c_1}_{B_1},\;\; S_1,\;\; \underbrace{a_2, b_2, c_2}_{B_2},\;\; S_2,\;\; \dots,\;\; S_{r-1},\;\; \underbrace{a_r, b_r, c_r}_{B_r}.$$
The internal access frequencies ($q_0 = \dots = q_n = 0$) are:
- For each block $B_j = (a_j, b_j, c_j)$ ($1 \le j \le r$):
  $$p(a_j) := 120\,\tilde{M} + \tilde{\ell}_j, \qquad p(b_j) := 80\,\tilde{M} + C_{3A}\,y_j, \qquad p(c_j) := 100\,\tilde{M} + C_{3A}\,x_j.$$
  Let $W(B_j) := p(a_j) + p(b_j) + p(c_j) = 300\,\tilde{M} + \tilde{\ell}_j + C_{3A}(x_j + y_j)$.
- For each separator $S_i$ ($1 \le i \le r-1$):
  $$p(S_i) := H := (r + 3 C_4)\sum_{j=1}^{r} W(B_j) + 1.$$

The memory cost vector $\mu = (\mu(1), \dots, \mu(4r-1))$ is the concatenation of six segments:
1. **Separator slots ($r - 1$ slots):** $\mu(1) = \dots = \mu(r-1) = 1$.
2. **Block-root slots ($r$ slots):** $\mu(r) = \dots = \mu(2r-1) = C_1$.
3. **Non-root slots ($2r$ slots, indexed $c^{\mathrm{nr}}_1, \dots, c^{\mathrm{nr}}_{2r}$):**
   - **Band 2 ($k^*$ slots):** $C_2 - 2 d^*_{(t)}$ for $t = 1, \dots, k^*$;
   - **Band 3A ($r - k^*$ slots):** $C_{3A}$ (repeated $r - k^*$ times);
   - **Band 3B ($r - k^*$ slots):** $C_{3B} - 2 \bar{v}^*_{(t)}$ for $t = 1, \dots, r - k^*$;
   - **Band 4 ($k^*$ slots):** $C_4 - 2 h^*_{(t)}$ for $t = 1, \dots, k^*$.

**Monotonicity & Level Count Check.** Since $2U \le \frac{1}{5} R$ and $C_1 < \frac{1}{10} R$:
$$1 < C_1 < C_2 - 2U \le C_2 - 2d^*_{(1)} \le \dots \le C_2 - 2d^*_{(k^*)} < C_{3A} < C_{3B} - 2U \le C_{3B} - 2\bar{v}^*_{(1)} \le \dots \le C_{3B} - 2\bar{v}^*_{(r-k^*)} < C_4 - 2U \le C_4 - 2h^*_{(1)} \le \dots \le C_4 - 2h^*_{(k^*)}.$$
Thus $1 \le \mu(1) \le \dots \le \mu(n)$ is a valid non-decreasing positive integer memory cost function. When coming from Lemma 1 ($r = 6t, k^* = 3t, n = 24t - 1$), the $3t$ costs in Band 2 and $3t$ costs in Band 4 are all pairwise distinct, plus at least $4$ additional distinct levels ($1, C_1, C_{3A}$, and at least one level in Band 3B), giving:
$$h \;\ge\; 6t + 4 \;>\; \frac{n}{4} \;=\; \Omega(n).$$

### 4.3 Exact Polynomial-Time Threshold $\tau$

Let $\mathrm{OPT}_{\mathrm{sep}}$ be the exact minimum of $\sum_{i=1}^{r-1} w(T_{S_i})$ over all BSTs $T_{\mathrm{sep}}$ on the $r - 1$ keys $S_1, \dots, S_{r-1}$ (each of weight $H$) with $r$ external leaf weights $W(B_1), \dots, W(B_r)$. This is a standard uniform-cost optimum BST problem computable in $O(r^3)$ integer operations by dynamic programming (Knuth 1971).

Define the macro-constant and exact integer threshold $\tau$:
$$A_{\mathrm{macro}} := \tilde{M}\Bigg(180\sum_{t=1}^{k^*} (C_2 - 2d^*_{(t)}) + 120(r-k^*)C_{3A} + 100\sum_{t=1}^{r-k^*}(C_{3B} - 2\bar{v}^*_{(t)}) + 80\sum_{t=1}^{k^*}(C_4 - 2h^*_{(t)})\Bigg),$$
$$\tau_{\mathrm{nr}} := A_{\mathrm{macro}} + C_{3A}\Bigg(\sum_{j=1}^r \tilde{\ell}_j - k^* L_0 + C_{3B}\sum_{j=1}^r x_j - \sum_{j=1}^r x_j^2 - \sum_{t=1}^{k^*} (d^*_{(t)})^2 - \sum_{t=1}^{r-k^*} (\bar{v}^*_{(t)})^2 - \sum_{t=1}^{k^*} (h^*_{(t)})^2\Bigg),$$
$$\tau := \mathrm{OPT}_{\mathrm{sep}} + C_1 \sum_{j=1}^{r} W(B_j) + \tau_{\mathrm{nr}}.$$

---

## 5. Complete Proof of Correctness

We prove that $\min_{T \in \mathrm{BST}(n)} \mathrm{cost}(T) \le \tau$ if and only if $(P, X^*, Y^*, D^*)$ is a YES-instance, and moreover every NO-instance satisfies $\min_{T \in \mathrm{BST}(n)} \mathrm{cost}(T) \ge \tau + C_{3A}$.

### Lemma 2 (Separator Decoupling)
Call a BST $T \in \mathrm{BST}(n)$ **separator-clean** if no block key $v \in \bigcup_{j=1}^r B_j$ is an ancestor of any separator $S_i$.
1. Every BST $T$ that is **not** separator-clean has $\mathrm{cost}(T) \ge C_1 H > \tau_{\mathrm{upper}}$, where $\tau_{\mathrm{upper}}$ is the maximum cost of any separator-clean tree whose top separator tree is optimal; in particular $\mathrm{cost}(T) > \tau + C_{3A}$.
2. Every separator-clean BST $T$ decomposes into an upper prefix BST $T_{\mathrm{sep}}$ on $\{S_1, \dots, S_{r-1}\}$ and $r$ independent 3-key BSTs $T_1, \dots, T_r$ on $B_1, \dots, B_r$, and its exact cost is
   $$\mathrm{cost}(T) = \mathrm{cost}_{\mathrm{RAM}}(T_{\mathrm{sep}}) + C_1 \sum_{j=1}^{r} W(B_j) + \sum_{k=1}^{2r} c^{\mathrm{nr}}_k\,w_{(k)}^{\mathrm{nr}}(T_1, \dots, T_r),$$
   where $\mathrm{cost}_{\mathrm{RAM}}(T_{\mathrm{sep}}) \ge \mathrm{OPT}_{\mathrm{sep}}$ depends only on $T_{\mathrm{sep}}$ (not on $T_1, \dots, T_r$), and $w_{(1)}^{\mathrm{nr}} \ge \dots \ge w_{(2r)}^{\mathrm{nr}}$ are the sorted $2r$ non-root subtree weights pooled across $T_1, \dots, T_r$.

*Proof.*
1. If $T$ is not separator-clean, some block key $v$ has at least one separator in its subtree, so $w(T_v) \ge H$. Together with all $r - 1$ separators $S_1, \dots, S_{r-1}$ (each having $w(T_{S_i}) \ge H$), at least $r$ distinct nodes of $T$ have subtree weight $\ge H$, whence $w_{(r)}(T) \ge H$ and $\mathrm{cost}(T) \ge \mu(r)\,w_{(r)}(T) \ge C_1 H = (r^2 + 2) H$.
   On the other hand, in any BST $T_{\mathrm{sep}}$ on $r - 1$ separators (each having at most $r - 1$ ancestors, and each external block having at most $r - 1$ separator ancestors), we have $\mathrm{OPT}_{\mathrm{sep}} \le (r-1)^2 H + (r-1)\sum_{j=1}^r W(B_j)$. Meanwhile, for any choice $S_0 \subseteq [r]$ of size $k^*$, Lemma 5 gives $\tau_{\mathrm{nr}} \le \mathrm{cost}_{\mathrm{nr}}(S_0) \le 2r C_4 \cdot 181\tilde{M} = 362 r C_4 \tilde{M} < 2 C_4 \sum_{j=1}^r W(B_j)$ (since $W(B_j) > 300\tilde{M}$), and $C_1 < C_4$, so $C_1 \sum_{j=1}^r W(B_j) + \tau_{\mathrm{nr}} < 3 C_4 \sum_{j=1}^r W(B_j)$. Since $H = (r + 3C_4)\sum_{j=1}^r W(B_j) + 1 > C_{3A}$, we obtain:
   $$\tau + C_{3A} \;<\; (r - 1)^2 H + (r + 3C_4)\sum_{j=1}^r W(B_j) + H \;<\; \big((r-1)^2 + 2\big) H \;<\; (r^2 + 2) H \;=\; C_1 H$$
   for every $r \ge 2$! (And likewise every optimal-separator clean tree on any 3-key block trees $T_1, \dots, T_r$ has total cost at most $(r-1)^2 H + (r + 3C_4)\sum_{j=1}^r W(B_j) < C_1 H$.)
2. In any separator-clean tree $T$, every separator $S_i$ has $w(T_{S_i}) \ge H > \sum_{j=1}^r W(B_j) \ge w(T_v)$ for all block nodes $v$, so the $r - 1$ separators strictly occupy slots $1, \dots, r-1$ (all cost $1$). Moreover, since each block $B_j$ is an entire subtree below $T_{\mathrm{sep}}$, the subtree weights $w(T_{S_i})$ depend only on $T_{\mathrm{sep}}$ and the fixed totals $W(B_1), \dots, W(B_r)$. Finally, every block root has weight $W(B_j) \in (300\tilde{M}, 302\tilde{M})$, whereas every non-root node in any 3-key BST on $B_j$ has weight at most $\max(p(a_j)+p(b_j), p(b_j)+p(c_j)) \le 200\tilde{M} + 2\Lambda < 201\tilde{M} < 300\tilde{M}$ (using $\tilde{M} > 2\Lambda$). Hence the $r$ block roots strictly occupy slots $r, \dots, 2r-1$ (all flat cost $C_1$), contributing the constant $C_1 \sum_{j=1}^r W(B_j)$, and the $2r$ non-root weights occupy slots $2r, \dots, 4r-1$ with costs $c^{\mathrm{nr}}_1, \dots, c^{\mathrm{nr}}_{2r}$. $\square$

### Lemma 3 (Exact Block Dominance among All 5 BST Shapes)
For each 3-key block $B_j = (a_j, b_j, c_j)$, the $C_3 = 5$ possible BSTs have the following sorted pairs of non-root subtree weights:
1. **`BAL`** (root $b_j$): $\big(120\tilde{M} + \tilde{\ell}_j,\;\; 100\tilde{M} + C_{3A} x_j\big)$;
2. **`ZIG-R`** (root $a_j$, right child $c_j$): $\big(180\tilde{M} + C_{3A}(x_j + y_j),\;\; 80\tilde{M} + C_{3A} y_j\big)$;
3. **`T3`** (root $a_j$, right child $b_j$): $\big(180\tilde{M} + C_{3A}(x_j + y_j),\;\; 100\tilde{M} + C_{3A} x_j\big)$;
4. **`T4`** (root $c_j$, left child $a_j$): $\big(200\tilde{M} + \tilde{\ell}_j + C_{3A} y_j,\;\; 80\tilde{M} + C_{3A} y_j\big)$;
5. **`T5`** (root $c_j$, left child $b_j$): $\big(200\tilde{M} + \tilde{\ell}_j + C_{3A} y_j,\;\; 120\tilde{M} + \tilde{\ell}_j\big)$.

Since $0 < \tilde{\ell}_j, C_{3A} x_j, C_{3A} y_j \le \Lambda$ and $\tilde{M} > 2\Lambda$, we have $80\tilde{M} + C_{3A}y_j < 100\tilde{M} + C_{3A}x_j < 120\tilde{M} + \tilde{\ell}_j$ and $180\tilde{M} + C_{3A}(x_j+y_j) < 200\tilde{M} + \tilde{\ell}_j + C_{3A}y_j$. Thus `T3`, `T4`, and `T5` are each **strictly componentwise greater** than `ZIG-R`! By the Monotonicity Observation in Section 1, replacing any occurrence of `T3`, `T4`, or `T5` with `ZIG-R` strictly decreases $\mathrm{cost}(T)$. Consequently, every optimal BST chooses exclusively `BAL` ($j \notin S$) or `ZIG-R` ($j \in S$) in every block $B_j$. $\square$

### Lemma 4 (Exact Cardinality Enforcement $|S| = k^*$)
For any choice $S \subseteq \{1, \dots, r\}$ of `ZIG-R` blocks (all other blocks choosing `BAL`), let $k := |S|$ and let $\mathrm{cost}_{\mathrm{nr}}(S) := \sum_{i=1}^{2r} c^{\mathrm{nr}}_i w_{(i)}^{\mathrm{nr}}(S)$. If $k \neq k^*$, then $\mathrm{cost}_{\mathrm{nr}}(S) > \tau_{\mathrm{nr}} + C_{3A}$.

*Proof.* Since $0 < \tilde{\ell}_j, C_{3A}x_j, C_{3A}y_j \le \Lambda$ and $\tilde{M} > 2\Lambda$, the $2r$ non-root weights fall into four strictly separated bands:
- $k$ weights in $(180\tilde{M},\, 180\tilde{M} + 2\Lambda]$ (`ZIG-R` large),
- $r - k$ weights in $(120\tilde{M},\, 120\tilde{M} + \Lambda]$ (`BAL` large),
- $r - k$ weights in $(100\tilde{M},\, 100\tilde{M} + \Lambda]$ (`BAL` small),
- $k$ weights in $(80\tilde{M},\, 80\tilde{M} + \Lambda]$ (`ZIG-R` small).

Write $w_{(i)}^{\mathrm{nr}}(S) = \alpha_i(k)\,\tilde{M} + \varepsilon_i(S)$ where $\alpha_i(k) \in \{180, 120, 100, 80\}$ depends only on $k$ and $0 < \varepsilon_i(S) \le 2\Lambda$. Let $M(k) := \sum_{i=1}^{2r} c^{\mathrm{nr}}_i\,\alpha_i(k)\,\tilde{M}$ (so $M(k^*) = A_{\mathrm{macro}}$).

- **Case 1: $k = k^* + \delta$ with $1 \le \delta \le r - k^*$.** Comparing $\alpha(k)$ to $\alpha(k^*)$ slot-by-slot: $\alpha_i$ increases from $120$ to $180$ ($\Delta = +60$) on $\delta$ slots of Band 3A (each of cost $C_{3A}$), decreases from $100$ to $80$ ($\Delta = -20$) on $\delta$ slots of Band 3B (each of cost $C_{3B} - 2\bar{v}^*_{(t)} \le C_{3B}$), and is unchanged on all other slots. Hence:
  $$M(k^* + \delta) - M(k^*) \;\ge\; (60 C_{3A} - 20 C_{3B})\,\delta\,\tilde{M} \;=\; (120000 - 80000)\,R\,\delta\,\tilde{M} \;=\; 40000\,R\,\delta\,\tilde{M}.$$
- **Case 2: $k = k^* - \delta$ with $1 \le \delta \le k^*$.** Comparing $\alpha(k)$ to $\alpha(k^*)$: $\alpha_i$ decreases from $180$ to $120$ ($\Delta = -60$) on $\delta$ slots of Band 2 (each of cost $\le C_2$), increases from $80$ to $100$ ($\Delta = +20$) on $\delta$ slots of Band 4 (each of cost $C_4 - 2h^*_{(t)} \ge C_4 - 2U$), and is unchanged elsewhere. Since $2U \le \frac{1}{5} R$:
  $$M(k^* - \delta) - M(k^*) \;\ge\; \big(-60 C_2 + 20(C_4 - 2U)\big)\,\delta\,\tilde{M} \;=\; (40000 R - 40 U)\,\delta\,\tilde{M} \;\ge\; 39996\,R\,\delta\,\tilde{M}.$$

In both cases, $M(k) - A_{\mathrm{macro}} \ge 39996\,R\,\tilde{M}$. Next, compare the remaining terms:
- For any $S$, $\sum_{i=1}^{2r} c^{\mathrm{nr}}_i \varepsilon_i(S) > 0$.
- For $\tau_{\mathrm{nr}} - A_{\mathrm{macro}}$, let $S_0$ be any arbitrary subset of size $k^*$. By Lemma 5 below, $\tau_{\mathrm{nr}} \le \mathrm{cost}_{\mathrm{nr}}(S_0) = A_{\mathrm{macro}} + \sum_{i=1}^{2r} c^{\mathrm{nr}}_i \varepsilon_i(S_0) \le A_{\mathrm{macro}} + 2r \cdot C_4 \cdot (2\Lambda) = A_{\mathrm{macro}} + 20000\,r\,R\,\Lambda$.

Therefore, using $\tilde{M} = (r + 10)\Lambda + 1$:
$$\begin{aligned}
\mathrm{cost}_{\mathrm{nr}}(S) - \tau_{\mathrm{nr}}
&> \big(M(k) - A_{\mathrm{macro}}\big) - 20000\,r\,R\,\Lambda \\
&\ge 39996\,R\big((r + 10)\Lambda + 1\big) - 20000\,r\,R\,\Lambda \\
&> 399960\,R\,\Lambda \;>\; 2000\,R \;=\; C_{3A}. \quad \square
\end{aligned}$$

### Lemma 5 (Completed-Squares Matching Identity)
For every subset $S \subseteq \{1, \dots, r\}$ of size $|S| = k^*$, let $d_{(1)} \ge \dots \ge d_{(k^*)}$ be the sorted values of $\{x_j + y_j : j \in S\}$, let $\bar{x}_{(1)} \ge \dots \ge \bar{x}_{(r-k^*)}$ be the sorted values of $\{x_j : j \notin S\}$, and let $y_{(1)} \ge \dots \ge y_{(k^*)}$ be the sorted values of $\{y_j : j \in S\}$. Then:
$$\mathrm{cost}_{\mathrm{nr}}(S) \;=\; \tau_{\mathrm{nr}} \;+\; C_{3A}\Bigg[\sum_{t=1}^{k^*} \big(d_{(t)} - d^*_{(t)}\big)^2 + \sum_{t=1}^{r-k^*} \big(\bar{x}_{(t)} - \bar{v}^*_{(t)}\big)^2 + \sum_{t=1}^{k^*} \big(y_{(t)} - h^*_{(t)}\big)^2\Bigg].$$

*Proof.* Since $|S| = k^*$ and the four bands are strictly separated, the sorted non-root weights land in their exact designated bands:
- Band 2 ($k^*$ slots): $\sum_{t=1}^{k^*} (C_2 - 2d^*_{(t)})(180\tilde{M} + C_{3A} d_{(t)})$;
- Band 3A ($r - k^*$ slots, flat cost $C_{3A}$): $C_{3A}\big(120(r-k^*)\tilde{M} + \sum_{j=1}^r \tilde{\ell}_j - \sum_{j \in S} \tilde{\ell}_j\big)$;
- Band 3B ($r - k^*$ slots): $\sum_{t=1}^{r-k^*} (C_{3B} - 2\bar{v}^*_{(t)})(100\tilde{M} + C_{3A}\bar{x}_{(t)})$;
- Band 4 ($k^*$ slots): $\sum_{t=1}^{k^*} (C_4 - 2h^*_{(t)})(80\tilde{M} + C_{3A} y_{(t)})$.

Summing the $\tilde{M}$-terms gives exactly $A_{\mathrm{macro}}$. Factoring out $C_{3A}$ from all remaining terms and using $\sum_{j \notin S} x_j = \sum_{j=1}^r x_j - \sum_{j \in S} x_j$:
$$\begin{aligned}
\frac{\mathrm{cost}_{\mathrm{nr}}(S) - A_{\mathrm{macro}}}{C_{3A}}
&= C_2 \sum_{j \in S} d_j - 2\sum_{t=1}^{k^*} d^*_{(t)} d_{(t)} + \sum_{j=1}^r \tilde{\ell}_j - \sum_{j \in S} \tilde{\ell}_j \\
&\quad + C_{3B}\sum_{j=1}^r x_j - C_{3B}\sum_{j \in S} x_j - 2\sum_{t=1}^{r-k^*} \bar{v}^*_{(t)}\bar{x}_{(t)} + C_4 \sum_{j \in S} y_j - 2\sum_{t=1}^{k^*} h^*_{(t)} y_{(t)}.
\end{aligned}$$
Substituting $\tilde{\ell}_j = L_0 + C_2 d_j - C_{3B} x_j + C_4 y_j - (d_j^2 - x_j^2 + y_j^2)$, the linear terms $C_2 \sum_{j \in S} d_j$, $-C_{3B}\sum_{j \in S} x_j$, and $C_4 \sum_{j \in S} y_j$ cancel identically, while $-\sum_{j \in S} (-(d_j^2 - x_j^2 + y_j^2)) = \sum_{j \in S} d_j^2 - \sum_{j=1}^r x_j^2 + \sum_{j \notin S} x_j^2 + \sum_{j \in S} y_j^2$. Regrouping via $\sum_{j \in S} d_j^2 = \sum_{t=1}^{k^*} d_{(t)}^2$, $\sum_{j \notin S} x_j^2 = \sum_{t=1}^{r-k^*} \bar{x}_{(t)}^2$, and $\sum_{j \in S} y_j^2 = \sum_{t=1}^{k^*} y_{(t)}^2$, and completing all three squares yields:
$$\begin{aligned}
\frac{\mathrm{cost}_{\mathrm{nr}}(S) - A_{\mathrm{macro}}}{C_{3A}}
&= \Bigg(\sum_{j=1}^r \tilde{\ell}_j - k^* L_0 + C_{3B}\sum_{j=1}^r x_j - \sum_{j=1}^r x_j^2 - \sum_{t=1}^{k^*}(d^*_{(t)})^2 - \sum_{t=1}^{r-k^*}(\bar{v}^*_{(t)})^2 - \sum_{t=1}^{k^*}(h^*_{(t)})^2\Bigg) \\
&\quad + \sum_{t=1}^{k^*} \big(d_{(t)} - d^*_{(t)}\big)^2 + \sum_{t=1}^{r-k^*} \big(\bar{x}_{(t)} - \bar{v}^*_{(t)}\big)^2 + \sum_{t=1}^{k^*} \big(y_{(t)} - h^*_{(t)}\big)^2,
\end{aligned}$$
which equals $\frac{\tau_{\mathrm{nr}} - A_{\mathrm{macro}}}{C_{3A}}$ plus the three sums of squares. $\square$

### Proof of Theorem 1
Combine Lemmas 1–5:
- **YES $\Rightarrow$ $\min_T \mathrm{cost}(T) = \tau$:** If $(q, T)$ has a 3-dimensional matching, Lemma 1 produces $S \subseteq \{1, \dots, r\}$ of size $k^*$ with $\{\!\{x_j : j \in S\}\!\} = X^*$ (equivalently $\{\!\{x_j : j \notin S\}\!\} = \bar{V}^*$), $\{\!\{y_j : j \in S\}\!\} = Y^*$, and $\{\!\{d_j : j \in S\}\!\} = D^*$. Taking the optimal top separator tree $T_{\mathrm{sep}}^*$, `ZIG-R` on blocks $j \in S$, and `BAL` on blocks $j \notin S$, all three sums of squares in Lemma 5 vanish, giving $\mathrm{cost}(T) = \tau$.
- **NO $\Rightarrow$ $\min_T \mathrm{cost}(T) \ge \tau + C_{3A}$:** Let $T^*$ be any optimal BST. By Lemma 2, $T^*$ is separator-clean with $\mathrm{cost}_{\mathrm{RAM}}(T_{\mathrm{sep}}) \ge \mathrm{OPT}_{\mathrm{sep}}$. By Lemma 3, every block uses `BAL` or `ZIG-R`, defining $S \subseteq \{1, \dots, r\}$. By Lemma 4, $|S| = k^*$ (else $\mathrm{cost}(T^*) > \tau + C_{3A}$). By Lemma 1, since $(q, T)$ is a NO-instance, at least one of the three sorted integer vectors $(d_{(t)}), (\bar{x}_{(t)}), (y_{(t)})$ differs from $(d^*_{(t)}), (\bar{v}^*_{(t)}), (h^*_{(t)})$ in at least one entry, so the integer sum of squares in Lemma 5 is at least $1$, giving $\mathrm{cost}(T^*) \ge \tau + C_{3A}$.
- **Strong Polynomiality & Level Count:** Starting from `3DM` on $(q, T)$ ($t = |T| \le q^3$): $r = 6t$, $n = 24t - 1$, $U = O(qt)$, $C_1 = O(t^2)$, $R = O(t^2 + qt)$, all costs $\mu(k) \le C_4 = O(R) = O(t^2 + qt)$, $\Lambda = O(R U + U^2) = O(q t^3 + q^2 t^2)$, $\tilde{M} = O(t \Lambda)$, all block frequencies $p_i = O(t \Lambda) = O(q t^4 + q^2 t^3)$, and $H = O(t R \cdot t \tilde{M}) = O(q t^8 + q^2 t^7)$. All numbers are bounded by a fixed polynomial in $n$ (encoding length $O(\log n)$ bits), and $h \ge 6t + 4 > n/4 = \Omega(n)$. The entire construction (including Knuth's $O(r^3)$ DP for $\mathrm{OPT}_{\mathrm{sep}}$) runs in $O(t^3) = O(n^3)$ time. $\square$

---

## 6. Bulletproofing Corollaries (Strict $h = n$ and Strictly Positive $p_i, q_j \ge 1$)

### Proof of Corollary 1 ($h = n$ Strictly Increasing Costs)
Start from the Theorem 1 instance $(p, \mu, \tau)$ with $q_j = 0$ and YES/NO gap $\ge C_{3A} \ge 1$. Let $W_{\mathrm{tot}} := \sum_{i=1}^n p_i$, set
$$Q := \frac{n(n+1)}{2}\,W_{\mathrm{tot}} + 1, \qquad \mu'(k) := Q\,\mu(k) + k \quad (1 \le k \le n), \qquad \tau' := Q(\tau + 1) - 1.$$
Because $\mu(1) \le \dots \le \mu(n)$, we have $1 \le \mu'(1) < \mu'(2) < \dots < \mu'(n)$ (exactly $h = n$ distinct positive integer levels). For every BST $T \in \mathrm{BST}(n)$, every subtree weight satisfies $0 < w_{(k)}(T) \le W_{\mathrm{tot}}$, so
$$0 \;<\; \sum_{k=1}^{n} k\,w_{(k)}(T) \;\le\; \frac{n(n+1)}{2}\,W_{\mathrm{tot}} \;=\; Q - 1.$$
Hence $Q\,\mathrm{cost}_\mu(T) < \mathrm{cost}_{\mu'}(T) \le Q\,\mathrm{cost}_\mu(T) + Q - 1$ for every $T \in \mathrm{BST}(n)$.
- If YES ($\mathrm{OPT}_\mu \le \tau$): $\mathrm{OPT}_{\mu'} \le Q\tau + Q - 1 = \tau'$.
- If NO ($\mathrm{OPT}_\mu \ge \tau + 1$): $\mathrm{OPT}_{\mu'} > Q(\tau + 1) > \tau'$.

All costs $\mu'(k) \le Q \mu(n) + n$ remain polynomially bounded in $n$. $\square$

### Proof of Corollary 2 (Strictly Positive $p_i, q_j \ge 1$ under Both Conventions)
Start from the Corollary 1 instance $(p, \mu', \tau')$ with YES $\le \tau'$ and NO $\ge \tau' + 1$ (and $1 \le \mu'(1) < \dots < \mu'(n)$). For Convention B, extend $\mu'$ to $2n+1$ strictly increasing costs by setting $\mu'(n + j) := \mu'(n) + j$ for $j = 1, \dots, n+1$ (giving $h = 2n+1$ distinct levels). Set:
$$K_q := (n+1)^2\,\mu'(2n+1) + 1, \qquad p'_i := K_q\,p_i \ge K_q \;\;(1 \le i \le n), \qquad q'_j := 1 \;\;(0 \le j \le n), \qquad \tau'' := K_q(\tau' + 1) - 1.$$

1. **Under Convention A (`3main.tex` L136–157):** For **every** BST $T$ and **every** bijection $\phi : V(T) \to \{1, \dots, n\}$, adding $q'_j = 1$ increases each internal subtree weight $w(T_{x_i})$ by the number of external leaves in $T_{x_i}$ (at most $n+1$) and adds $\sum_{j=0}^n 1 \cdot \mu'(\phi(\pi(z_j))) \le (n+1)\mu'(n)$. Thus pointwise:
   $$K_q\,\mathrm{cost}_{\mu'}(\langle T, \phi \rangle) \;\le\; \mathrm{cost}_A(\langle T, \phi \rangle) \;\le\; K_q\,\mathrm{cost}_{\mu'}(\langle T, \phi \rangle) + n(n+1)\mu'(n) + (n+1)\mu'(n) \;\le\; K_q\,\mathrm{cost}_{\mu'}(\langle T, \phi \rangle) + K_q - 1.$$
   Taking the minimum over all $\langle T, \phi \rangle$ gives $K_q\,\mathrm{OPT}_{\mu'} \le \mathrm{OPT}_A \le K_q\,\mathrm{OPT}_{\mu'} + K_q - 1$, separating YES ($\le \tau''$) from NO ($\ge \tau'' + 1$).

2. **Under Convention B (`4openconclusion.tex` L167–200):** Every internal node $x_i$ has $w(T_{x_i}) \ge K_q > 1 = q'_j = w(T_{z_j})$. By exchange, in any optimal bijection $\phi^* : V(T) \cup Z(T) \to \{1, \dots, 2n+1\}$, the $n$ internal nodes occupy slots $1, \dots, n$ and the $n+1$ external nodes occupy slots $n+1, \dots, 2n+1$. The external contribution is $\sum_{k=n+1}^{2n+1} \mu'(k) \le (n+1)\mu'(2n+1)$, and the extra internal contribution from $q'_j = 1$ is at most $n(n+1)\mu'(n) \le n(n+1)\mu'(2n+1)$, for a total excess in $[0,\; (n+1)^2\mu'(2n+1)] = [0, K_q - 1]$. Hence for every $T$,
   $$K_q\,\mathrm{cost}_{\mu'}(T) \;\le\; \min_\phi \mathrm{cost}_B(\langle T, \phi \rangle) \;\le\; K_q\,\mathrm{cost}_{\mu'}(T) + K_q - 1,$$
   again separating YES ($\le \tau''$) from NO ($\ge \tau'' + 1$).

All integers $p'_i, q'_j, \mu'(k), \tau''$ remain polynomially bounded in $n$, and dividing all frequencies by $\sum_i p'_i + \sum_j q'_j$ yields strictly positive probabilities summing to $1$. $\square$

---

## 7. Exact Computational Verification

The standalone zero-float stdlib script [verify.py](file:///Users/kolin/Documents/open-math/targets/thite-0804.0940-hmm-bst-nphard/verify.py) independently verifies:
1. Thite's worked $n=3$ thesis example (`4openconclusion.tex` L159–200: `16,730` vs `16,752`, RAM `983` vs `990`).
2. **Exhaustive enumeration of ALL $C_{11} = 58,786$ unconstrained BSTs** on $n = 11$ ($r = 3$) YES and NO instances under all four regimes: Theorem 1 ($q=0$), Corollary 1 ($h=n$ strictly increasing), Corollary 2A (`3main.tex`, $p_i, q_j \ge 1$), and Corollary 2B (`4openconclusion.tex`, $p_i, q_j \ge 1, h=2n+1$), explicitly certifying Lemma 2 on all non-separator-clean trees.
3. **Exhaustive enumeration of ALL $5^r$ block BST configurations** (`BAL`, `ZIG-R`, `T3`, `T4`, `T5`) up to $r = 6$ ($15,625$ configs), confirming Lemmas 3, 4, and 5 verbatim.
4. **Full end-to-end `3DM -> Balanced Restricted-N3DM -> HMM-BST`** on concrete YES and NO `3DM` instances ($q = 1..3$, $t = 1..4$, up to $n = 95$, $h = 42 > n/4$), confirming exact integer equality $\mathrm{OPT} = \tau$ on YES instances and exact gap $\ge C_{3A}$ on NO instances (including a tricky NO instance where all three 2D projections admit perfect matchings yet no 3DM exists).
