# Disproof of Tightness for Lemma 3.1's Union Horizontal-State Bound (`arXiv:1008.1657v1`, Open problem 1)

## 1. Statement and Answer

In *Operational State Complexity of Deterministic Unranked Tree Automata* (`arXiv:1008.1657v1`, *DCFS 2010*, EPTCS 31:149–158, `doi:10.4204/EPTCS.31.17`), §3.2 Lemma 3.1 gives, for any two weakly deterministic unranked tree automata (WDTAs) $A_1 = (Q_1, \Sigma, \delta_1, F_1)$ and $A_2 = (Q_2, \Sigma, \delta_2, F_2)$ with horizontal DFAs $D^{A_i}_{x,\sigma} = (C^i_{x,\sigma}, Q_i \cup \Sigma, \gamma^i_{x,\sigma}, c^i_{x,\sigma,0}, E^i_{x,\sigma})$ of sizes $d^i_{x,\sigma} := |C^i_{x,\sigma}|$, the union upper bound
$$\mathrm{size}(B_\cup) \le \big[\,(|Q_1|+1)(|Q_2|+1)-1 \,;\, U_\cup\,\big],$$
where, for each symbol $\sigma \in \Sigma$,
$$U_{\cup,\sigma}(d^1, d^2) := \sum_{q\in Q_1,\, p\in Q_2} d^1_{q,\sigma} d^2_{p,\sigma} + \sum_{q\in Q_1} d^1_{q,\sigma} \prod_{p\in Q_2} d^2_{p,\sigma} + \sum_{p\in Q_2} d^2_{p,\sigma} \prod_{q\in Q_1} d^1_{q,\sigma},$$
and Lemma 3.1 writes the horizontal bound as $|\Sigma| \times (\cdots_\sigma)$ (meaning $\sum_{\sigma\in\Sigma} U_{\cup,\sigma}(d^1, d^2)$, matching Theorem 3.1; our strict inequality below holds individually for **every** $\sigma \in \Sigma$, so it refutes both $\sum_{\sigma\in\Sigma} U_{\cup,\sigma}$ and $|\Sigma| \cdot \max_{\sigma\in\Sigma} U_{\cup,\sigma}$).

**Open problem 1** asks: *"Are the upper bounds for the numbers of horizontal states given in Lemma 3.1 tight?"*

**Answer: NO.** Under complete DFAs (the standard state-complexity convention required for Lemma 3.1 itself to hold; see §4), the union horizontal-state bound $U_{\cup,\sigma}$ is **never** tight for any $m = |Q_1| \ge 3$, $n = |Q_2| \ge 3$, and any integers $d^1_{q,\sigma}, d^2_{p,\sigma} \ge 2$: it is strictly beaten for **every** such pair $(A_1, A_2)$ — and beaten **exponentially** as $m, n \to \infty$ for any fixed $d \ge 2$.

---

## 2. Combinatorial Lemma (Disjoint Complete DFAs)

For any non-empty finite tuple of positive integers $\mathbf{d} = (d_1, \dots, d_r)$, define
$$\Phi(d_1, \dots, d_r) := \prod_{i=1}^r (d_i - 1) + \sum_{i=1}^r \prod_{\substack{1 \le j \le r \\ j \ne i}} (d_j - 1).$$

**Lemma 1 (Exact identity and extremal bound).**
1. For all integers $r \ge 1$ and $d_1, \dots, d_r \ge 1$,
   $$\prod_{i=1}^r d_i - \Phi(d_1, \dots, d_r) = \sum_{\substack{S \subseteq \{1,\dots,r\} \\ |S| \ge 2}} \prod_{j \notin S} (d_j - 1).$$
   In particular, if $d_i \ge 2$ for all $i$, then
   $$\Phi(d_1, \dots, d_r) \le \prod_{i=1}^r d_i - (2^r - r - 1).$$
2. For any integers $e_i \ge 1$ and $r_i \ge 1$ with $e_i + r_i \le d_i$ ($1 \le i \le r$),
   $$f(\mathbf{e}, \mathbf{r}) := \prod_{i=1}^r r_i + \sum_{i=1}^r e_i \prod_{j \ne i} r_j \le \Phi(d_1, \dots, d_r).$$

*Proof.*
(1) Write $d_i = (d_i - 1) + 1$ and expand $\prod_{i=1}^r ((d_i - 1) + 1) = \sum_{S \subseteq [r]} \prod_{j \notin S} (d_j - 1)$. The terms with $|S| = 0$ and $|S| = 1$ equal $\prod_{j=1}^r (d_j - 1)$ and $\sum_{i=1}^r \prod_{j \ne i} (d_j - 1)$, i.e., $\Phi(d_1, \dots, d_r)$. When every $d_j \ge 2$, each remaining product $\prod_{j \notin S} (d_j - 1)$ is at least $1$, and there are $\sum_{k=2}^r \binom{r}{k} = 2^r - r - 1$ subsets $S$ with $|S| \ge 2$.

(2) First, $f(\mathbf{e}, \mathbf{r})$ is non-decreasing in each $r_k$ (since $e_i \ge 1$ and $r_j \ge 1$), so raising each $r_k$ to $d_k - e_k$ cannot decrease $f(\mathbf{e}, \mathbf{r})$. Now suppose some $e_k \ge 2$. Replacing $(e_k, r_k)$ by $(e_k - 1, r_k + 1)$ leaves $e_k + r_k = d_k$ invariant, keeps $e_k - 1 \ge 1$ and $r_k + 1 \ge 1$, and changes $f(\mathbf{e}, \mathbf{r})$ by
$$\prod_{j \ne k} r_j + \left( -\prod_{j \ne k} r_j + \sum_{j \ne k} e_j \prod_{i \notin \{k, j\}} r_i \right) = \sum_{j \ne k} e_j \prod_{i \notin \{k, j\}} r_i \ge 0.$$
Repeating until every $e_k = 1$ (hence $r_k = d_k - 1$) yields $f(\mathbf{e}, \mathbf{r}) \le \Phi(d_1, \dots, d_r)$. $\square$

*(Prior-art note on the pairwise-disjoint tuple count: Piao & Salomaa's companion DCFS 2010 paper `arXiv:1008.1658v1`, EPTCS 31:159–168, `doi:10.4204/EPTCS.31.18` [Queen's TR `2010-567` Lemma 5; *Fund. Inform.* 109(4):405–424, 2011], already proves the exact pairwise-disjoint reachable-tuple formula $f(\mathbf{e}, \mathbf{r}) = \prod_{q}(|S_{q,\sigma}| - |F_{q,\sigma}|) + \sum_{q}|F_{q,\sigma}|\prod_{p\ne q}(|S_{p,\sigma}| - |F_{p,\sigma}|)$ in `Lemma \ref{mcu}` [`transformTA.tex` L698–716, L1462–1527] for DTA(DFA)$\to$SDTA conversion [with `Proposition \ref{cltunion}` L1529–1533 noting union when $\lambda_\sigma$ is dropped, and a commented line `%Worst case is when F=1` at L729]. Likewise, Jirásková & Okhotin [*DCFS 2018* `doi:10.1007/978-3-319-94631-3_16`; *TCS* 798:52–64, 2019, `doi:10.1016/j.tcs.2019.04.008`] establish the exact binary [$r=2$] disjoint-union state complexity $mn - 1 = \Phi(m, n)$ for string DFAs. Neither work cross-applies this observation to `1008.1657` Lemma 3.1 / Open problem 1. What is new here is Lemma 1's general subset-expansion identity and proof of the extremal bound $f(\mathbf{e}, \mathbf{r}) \le \Phi(d_1, \dots, d_r)$, together with Theorem 1's complete WDTA union construction handling `(x, dead)`/`(dead, y)` sentinel states and all empty-language cases $r_i \in \{0, \dots, n\}$, establishing universal strict non-tightness [$\ge \frac{7}{3}mn$ savings per $\sigma$] and the exponential gap vs Lemma 3.1.)*

*(Remark: when $r = 1$, $\Phi(d_1) = d_1$; when $r = 2$, $\Phi(d_1, d_2) = d_1 d_2 - 1$.)*

---

## 3. Main Theorem: Universal Strict Improvement on Lemma 3.1

**Theorem 1.** Let $A_1 = (Q_1, \Sigma, \delta_1, F_1)$ and $A_2 = (Q_2, \Sigma, \delta_2, F_2)$ be any two WDTAs over a non-empty finite alphabet $\Sigma$ with $m := |Q_1| \ge 3$ and $n := |Q_2| \ge 3$, whose horizontal languages are given by complete DFAs $D^{A_1}_{q,\sigma}$ and $D^{A_2}_{p,\sigma}$ of sizes $d^1_{q,\sigma} \ge 2$ and $d^2_{p,\sigma} \ge 2$ (for all $q \in Q_1$, $p \in Q_2$, $\sigma \in \Sigma$; neither minimality nor accessibility is assumed).

Then there exists a complete WDTA $B_\cup$ recognizing $L(A_1) \cup L(A_2)$ with $|Q_{B_\cup}| = (m+1)(n+1) - 1$ vertical states such that, for **every** $\sigma \in \Sigma$, the sum $H_{\cup,\sigma}$ of the sizes of $B_\cup$'s horizontal DFAs for label $\sigma$ satisfies
$$H_{\cup,\sigma} \le U_{\cup,\sigma}(d^1, d^2) - \left[ (2^n - n - 2)\sum_{q\in Q_1} d^1_{q,\sigma} + (2^m - m - 2)\sum_{p\in Q_2} d^2_{p,\sigma} - (mn + m + n) \right]$$
$$\le U_{\cup,\sigma}(d^1, d^2) - \frac{7}{3} mn < U_{\cup,\sigma}(d^1, d^2).$$
In particular, summing over $\sigma \in \Sigma$, the horizontal state count of $B_\cup$ is strictly less than $\sum_{\sigma \in \Sigma} U_{\cup,\sigma}(d^1, d^2)$ (and $\max_\sigma H_{\cup,\sigma} < \max_\sigma U_{\cup,\sigma}(d^1, d^2)$).

*Proof.* Set $Q_i' := Q_i \cup \{\mathrm{dead}\}$, $Q_{B_\cup} := (Q_1' \times Q_2') \setminus \{(\mathrm{dead}, \mathrm{dead})\}$ (so $|Q_{B_\cup}| = (m+1)(n+1)-1$), and $F_{B_\cup} := \{(s_1, s_2) \in Q_{B_\cup} \mid s_1 \in F_1 \text{ or } s_2 \in F_2\}$. Let $\Gamma_\cup := Q_{B_\cup} \cup \Sigma$, and define projections (as monoid homomorphisms) $\pi_i : \Gamma_\cup^* \to (Q_i' \cup \Sigma)^*$ by $\pi_i(a) = a$ for $a \in \Sigma$ and $\pi_1(x, y) = x$, $\pi_2(x, y) = y$ for $(x, y) \in Q_{B_\cup}$.

Fix $\sigma \in \Sigma$. Let $Q_{i,\sigma}^+ := \{x \in Q_i \mid \delta_i(x, \sigma) \ne \emptyset\}$ and $r_i := |Q_{i,\sigma}^+|$.

### Construction of the horizontal DFAs for $\sigma$

1. **States $(q, p) \in Q_1 \times Q_2$:**
   Define $G_{(q,p),\sigma}$ with state set $(C^1_{q,\sigma} \times C^2_{p,\sigma}) \cup \{\bot_{q,p}\}$, start state $(c^1_{q,\sigma,0}, c^2_{p,\sigma,0})$, and accepting set $E^1_{q,\sigma} \times E^2_{p,\sigma}$. On $a \in \Sigma$, transition $(c^1, c^2) \mapsto (\gamma^1_{q,\sigma}(c^1, a), \gamma^2_{p,\sigma}(c^2, a))$; on $(x, y) \in Q_1 \times Q_2$, transition $(c^1, c^2) \mapsto (\gamma^1_{q,\sigma}(c^1, x), \gamma^2_{p,\sigma}(c^2, y))$; on $(\mathrm{dead}, y)$ or $(x, \mathrm{dead})$, transition to the absorbing rejecting sink $\bot_{q,p}$. Clearly $G_{(q,p),\sigma}$ is a complete DFA recognizing
   $$L_{(q,p),\sigma} = \{ w \in \Gamma_\cup^* \mid \pi_1(w) \in \delta_1(q, \sigma) \text{ and } \pi_2(w) \in \delta_2(p, \sigma) \}$$
   with size
   $$|G_{(q,p),\sigma}| = d^1_{q,\sigma} d^2_{p,\sigma} + 1.$$
   *(This explicitly handles child states containing $\mathrm{dead}$, avoiding any implicit extra state.)*

2. **States $(q, \mathrm{dead})$ with $q \in Q_1$:**
   - **If $r_2 = 0$** (so $\bigcup_{p \in Q_2} \delta_2(p, \sigma) = \emptyset$): Define $G_{(q,\mathrm{dead}),\sigma}$ with state set $C^1_{q,\sigma} \cup \{\bot_1\}$, start $c^1_{q,\sigma,0}$, accepting set $E^1_{q,\sigma}$; follow $\gamma^1_{q,\sigma}$ on $a \in \Sigma$ and on $(x, y)$ with $x \in Q_1$, and go to the absorbing rejecting sink $\bot_1$ on $(\mathrm{dead}, y)$. Its size is $d^1_{q,\sigma} + 1$.
   - **If $r_2 \ge 1$:** Let $R_{2,\sigma} \subseteq \prod_{p \in Q_{2,\sigma}^+} C^2_{p,\sigma}$ be the set of tuples reachable from $(c^2_{p,\sigma,0})_{p \in Q_{2,\sigma}^+}$ under words in $(Q_2 \cup \Sigma)^*$ via the product transition $\gamma^{2,+}_\sigma((c_p), \alpha) := (\gamma^2_{p,\sigma}(c_p, \alpha))_{p \in Q_{2,\sigma}^+}$. Note that $R_{2,\sigma}$ is non-empty and closed under $\gamma^{2,+}_\sigma$ on all of $Q_2 \cup \Sigma$.

     Define $G_{(q,\mathrm{dead}),\sigma}$ with state set
     $$\big(C^1_{q,\sigma} \times (R_{2,\sigma} \cup \{\bot_2\})\big) \cup \{\bot_1\},$$
     where $\bot_2$ records that some child state $(x, \mathrm{dead})$ has been read (so $\pi_2(w) \notin (Q_2 \cup \Sigma)^*$, hence $\pi_2(w) \notin \bigcup_{p\in Q_2} \delta_2(p,\sigma)$ permanently), and $\bot_1$ is an absorbing rejecting sink entered whenever $(\mathrm{dead}, y)$ is read. The start state is $(c^1_{q,\sigma,0}, (c^2_{p,\sigma,0})_{p\in Q_{2,\sigma}^+})$. Transitions from $(c^1, u)$ are:
     - on $a \in \Sigma$: $(\gamma^1_{q,\sigma}(c^1, a), u')$, where $u' = \bot_2$ if $u = \bot_2$, and $u' = \gamma^{2,+}_\sigma(u, a)$ otherwise;
     - on $(\mathrm{dead}, y)$ ($y \in Q_2$): $\bot_1$;
     - on $(x, \mathrm{dead})$ ($x \in Q_1$): $(\gamma^1_{q,\sigma}(c^1, x), \bot_2)$;
     - on $(x, y)$ ($x \in Q_1, y \in Q_2$): $(\gamma^1_{q,\sigma}(c^1, x), u')$, where $u' = \bot_2$ if $u = \bot_2$, and $u' = \gamma^{2,+}_\sigma(u, y)$ otherwise.

     Accept $(c^1, u)$ iff $c^1 \in E^1_{q,\sigma}$ and either $u = \bot_2$ or $u = (c_p)_{p\in Q_{2,\sigma}^+}$ satisfies $c_p \notin E^2_{p,\sigma}$ for every $p \in Q_{2,\sigma}^+$.

     Because $R_{2,\sigma}$ is closed under $\gamma^{2,+}_\sigma$, this transition function is total and deterministic. For any $w \in \Gamma_\cup^*$:
     - If $w$ contains $(\mathrm{dead}, y)$, then $\pi_1(w) \notin (Q_1 \cup \Sigma)^*$, so $\pi_1(w) \notin \delta_1(q, \sigma)$, and $G_{(q,\mathrm{dead}),\sigma}$ ends in $\bot_1$ (rejecting).
     - Otherwise, if $w$ contains $(x, \mathrm{dead})$, then $\pi_1(w) \in (Q_1 \cup \Sigma)^*$ and $\pi_2(w) \notin (Q_2 \cup \Sigma)^*$ (hence $\pi_2(w) \notin \bigcup_{p\in Q_2} \delta_2(p,\sigma)$), and $G_{(q,\mathrm{dead}),\sigma}$ ends in $(\gamma^{1*}_{q,\sigma}(c^1_{q,\sigma,0}, \pi_1(w)), \bot_2)$, which accepts iff $\pi_1(w) \in \delta_1(q,\sigma)$.
     - Otherwise $w \in ((Q_1 \times Q_2) \cup \Sigma)^*$, so $\pi_i(w) \in (Q_i \cup \Sigma)^*$, and $G_{(q,\mathrm{dead}),\sigma}$ ends in $(\gamma^{1*}_{q,\sigma}(c^1_{q,\sigma,0}, \pi_1(w)), (\gamma^{2*}_{p,\sigma}(c^2_{p,\sigma,0}, \pi_2(w)))_{p\in Q_{2,\sigma}^+})$, which accepts iff $\pi_1(w) \in \delta_1(q, \sigma)$ and $\pi_2(w) \notin \bigcup_{p\in Q_{2,\sigma}^+} \delta_2(p,\sigma) = \bigcup_{p\in Q_2} \delta_2(p,\sigma)$.

     Thus $G_{(q,\mathrm{dead}),\sigma}$ recognizes exactly
     $$L_{(q,\mathrm{dead}),\sigma} = \Big\{ w \in \Gamma_\cup^* \;\Big|\; \pi_1(w) \in \delta_1(q, \sigma) \text{ and } \pi_2(w) \notin \bigcup_{p\in Q_2} \delta_2(p, \sigma) \Big\}.$$

   **Bounding $|R_{2,\sigma}|$:** For each $p \in Q_{2,\sigma}^+$, let $C^{2,\mathrm{reach}}_{p,\sigma} \subseteq C^2_{p,\sigma}$ be the set of states reachable from $c^2_{p,\sigma,0}$ in $D^2_{p,\sigma}$, and write $e_p := |C^{2,\mathrm{reach}}_{p,\sigma} \cap E^2_{p,\sigma}|$ and $s_p := |C^{2,\mathrm{reach}}_{p,\sigma} \setminus E^2_{p,\sigma}|$. Clearly $e_p + s_p \le d^2_{p,\sigma}$, and $e_p \ge 1$ because $\delta_2(p,\sigma) \ne \emptyset$.
   - If $r_2 \ge 2$, then for every $p \in Q_{2,\sigma}^+$ there exists $p' \in Q_{2,\sigma}^+ \setminus \{p\}$ and a word $v \in \delta_2(p',\sigma)$; by pairwise disjointness, $v \notin \delta_2(p,\sigma)$, so the reachable state $\gamma^{2*}_{p,\sigma}(c^2_{p,\sigma,0}, v)$ lies in $C^{2,\mathrm{reach}}_{p,\sigma} \setminus E^2_{p,\sigma}$, giving $s_p \ge 1$. Moreover, **no** tuple $(c_p) \in R_{2,\sigma}$ can have two distinct coordinates $p \ne p'$ with $c_p \in E^2_{p,\sigma}$ and $c_{p'} \in E^2_{p',\sigma}$ (any word $v$ reaching it would belong to $\delta_2(p,\sigma) \cap \delta_2(p',\sigma) = \emptyset$). Counting tuples in $\prod_{p\in Q_{2,\sigma}^+} C^{2,\mathrm{reach}}_{p,\sigma}$ with at most one accepting coordinate and applying Lemma 1(2) and Lemma 1(1) gives
     $$|R_{2,\sigma}| \le \prod_{p\in Q_{2,\sigma}^+} s_p + \sum_{p\in Q_{2,\sigma}^+} e_p \prod_{p' \ne p} s_{p'} \le \Phi\big((d^2_{p,\sigma})_{p\in Q_{2,\sigma}^+}\big) \le \prod_{p\in Q_{2,\sigma}^+} d^2_{p,\sigma} - (2^{r_2} - r_2 - 1).$$
   - If $r_2 = 1$ (say $Q_{2,\sigma}^+ = \{p_1\}$), trivially $|R_{2,\sigma}| \le d^2_{p_1,\sigma}$.

   **Unified bound on $|G_{(q,\mathrm{dead}),\sigma}|$ for all $r_2 \in \{0, 1, \dots, n\}$** (using $n \ge 3$ and every $d^2_{p,\sigma} \ge 2$):
   - **$r_2 = 0$:** $|G_{(q,\mathrm{dead}),\sigma}| = d^1_{q,\sigma} + 1$. Since $\prod_{p\in Q_2} d^2_{p,\sigma} \ge 2^n$, we have
     $$d^1_{q,\sigma}\prod_{p\in Q_2} d^2_{p,\sigma} - |G_{(q,\mathrm{dead}),\sigma}| \ge d^1_{q,\sigma}(2^n - 1) - 1 \ge d^1_{q,\sigma}(2^n - n - 2) - 1.$$
   - **$r_2 = 1$:** $|G_{(q,\mathrm{dead}),\sigma}| \le d^1_{q,\sigma}(d^2_{p_1,\sigma} + 1) + 1 \le d^1_{q,\sigma}(2 d^2_{p_1,\sigma}) + 1$. Since $n - 1 \ge 2$ and each of the $n - 1$ dropped factors is $\ge 2$, $\prod_{p\in Q_2} d^2_{p,\sigma} \ge 2^{n-1} d^2_{p_1,\sigma}$, so
     $$d^1_{q,\sigma}\prod_{p\in Q_2} d^2_{p,\sigma} - |G_{(q,\mathrm{dead}),\sigma}| \ge d^1_{q,\sigma} d^2_{p_1,\sigma}(2^{n-1} - 2) - 1 \ge d^1_{q,\sigma}(2^n - 4) - 1 \ge d^1_{q,\sigma}(2^n - n - 2) - 1$$
     (using $d^2_{p_1,\sigma} \ge 2$ and $n \ge 3 \implies n + 2 \ge 5 > 4$).
   - **$r_2 = 2$:** $|G_{(q,\mathrm{dead}),\sigma}| \le d^1_{q,\sigma}(\Phi(d^2_{p_1,\sigma}, d^2_{p_2,\sigma}) + 1) + 1 = d^1_{q,\sigma} d^2_{p_1,\sigma} d^2_{p_2,\sigma} + 1$. Since $\prod_{p\in Q_2} d^2_{p,\sigma} \ge 2^{n-2} d^2_{p_1,\sigma} d^2_{p_2,\sigma}$ and $d^2_{p_1,\sigma} d^2_{p_2,\sigma} \ge 4$,
     $$d^1_{q,\sigma}\prod_{p\in Q_2} d^2_{p,\sigma} - |G_{(q,\mathrm{dead}),\sigma}| \ge d^1_{q,\sigma} d^2_{p_1,\sigma} d^2_{p_2,\sigma}(2^{n-2} - 1) - 1 \ge d^1_{q,\sigma}(2^n - 4) - 1 \ge d^1_{q,\sigma}(2^n - n - 2) - 1.$$
   - **$r_2 \ge 3$:** Set $t := n - r_2 \ge 0$ and $P := \prod_{p\in Q_{2,\sigma}^+} d^2_{p,\sigma} \ge 2^{r_2}$. Since each of the $t$ dropped factors satisfies $d^2_{p,\sigma} \ge 2$, we have $\prod_{p\in Q_2} d^2_{p,\sigma} \ge 2^t P$. Moreover, $|R_{2,\sigma}| + 1 \le P - (2^{r_2} - r_2 - 2)$. Therefore
     $$\prod_{p\in Q_2} d^2_{p,\sigma} - (|R_{2,\sigma}| + 1) \ge (2^t - 1) P + (2^{r_2} - r_2 - 2) \ge (2^t - 1) 2^{r_2} + 2^{r_2} - r_2 - 2 = 2^n - r_2 - 2 \ge 2^n - n - 2.$$
     Hence in **all** cases $0 \le r_2 \le n$,
     $$|G_{(q,\mathrm{dead}),\sigma}| \le d^1_{q,\sigma} \prod_{p\in Q_2} d^2_{p,\sigma} - (2^n - n - 2) d^1_{q,\sigma} + 1.$$

3. **States $(\mathrm{dead}, p)$ with $p \in Q_2$:**
   By exact symmetry between $A_1$ and $A_2$, we construct a complete DFA $G_{(\mathrm{dead},p),\sigma}$ recognizing
   $$L_{(\mathrm{dead},p),\sigma} = \Big\{ w \in \Gamma_\cup^* \;\Big|\; \pi_1(w) \notin \bigcup_{q\in Q_1} \delta_1(q, \sigma) \text{ and } \pi_2(w) \in \delta_2(p, \sigma) \Big\}$$
   with
   $$|G_{(\mathrm{dead},p),\sigma}| \le d^2_{p,\sigma} \prod_{q\in Q_1} d^1_{q,\sigma} - (2^m - m - 2) d^2_{p,\sigma} + 1.$$

### Correctness of $B_\cup$

For each $\sigma \in \Sigma$, the sets $\{\pi_1(w) \in \delta_1(q, \sigma)\}_{q\in Q_1}$ and $\{\pi_1(w) \notin \bigcup_{q\in Q_1} \delta_1(q,\sigma)\}$ partition $\Gamma_\cup^*$ (since the $\delta_1(q,\sigma)$ are pairwise disjoint), and similarly for $\pi_2$. Hence the languages $L_{(s_1,s_2),\sigma}$ over $(s_1, s_2) \in Q_{B_\cup}$ are pairwise disjoint, so $B_\cup$ is a valid WDTA with complete horizontal DFAs. By structural induction on any tree $t \in T_\Sigma$, $B_\cup$ assigns to the root of $t$ the pair $(s_1, s_2) \in Q_{B_\cup}$ where $s_i$ is the state assigned by $A_i$ to $t$ (or $\mathrm{dead}$ if $A_i$ assigns no state), and assigns no state iff $s_1 = s_2 = \mathrm{dead}$. (Base case: leaf $t = a$ has child sequence $w = \varepsilon$, with $\pi_1(\varepsilon) = \pi_2(\varepsilon) = \varepsilon$. Inductive step: for a node with label $\sigma$ and children $t_1, \dots, t_k$, if any non-leaf child $t_j$ has $s_1 = s_2 = \mathrm{dead}$ — i.e., neither $A_1$ nor $A_2$ assigns it a state — then $B_\cup$ assigns no state to $t_j$ and hence no state to the parent node, matching $s_1 = s_2 = \mathrm{dead}$; otherwise each leaf child $t_j = a \in \Sigma$ contributes its label $a$ directly with $\pi_1(a) = \pi_2(a) = a$, and each non-leaf child $t_j$ contributes its inductively assigned state $(x_j, y_j) \in Q_{B_\cup}$ with $\pi_1(x_j, y_j) = x_j$ and $\pi_2(x_j, y_j) = y_j$, so $\pi_1(w)$ and $\pi_2(w)$ are precisely the horizontal child words seen by $A_1$ and $A_2$ — with the occurrence of $\mathrm{dead}$ in $\pi_i(w)$ corresponding to $A_i$ assigning no state to that child and hence no state to the parent.) Therefore $t \in L(B_\cup)$ iff $s_1 \in F_1$ or $s_2 \in F_2$, i.e., $L(B_\cup) = L(A_1) \cup L(A_2)$.

### Total horizontal state count

Summing the bounds over all $(s_1, s_2) \in Q_{B_\cup}$ for a fixed $\sigma \in \Sigma$:
$$U_{\cup,\sigma}(d^1, d^2) - H_{\cup,\sigma} \ge (2^n - n - 2)\sum_{q\in Q_1} d^1_{q,\sigma} + (2^m - m - 2)\sum_{p\in Q_2} d^2_{p,\sigma} - (mn + m + n).$$
For every integer $k \ge 3$, $2^k - k - 2 \ge k$ (base $k = 3$: $8 - 3 - 2 = 3 \ge 3$; step: $(2^{k+1}-(k+1)-2) - (2^k-k-2) = 2^k - 1 \ge 7 > 1$). Since every $d^1_{q,\sigma}, d^2_{p,\sigma} \ge 2$, $\sum_q d^1_{q,\sigma} \ge 2m$ and $\sum_p d^2_{p,\sigma} \ge 2n$, so
$$U_{\cup,\sigma}(d^1, d^2) - H_{\cup,\sigma} \ge 2mn + 2nm - mn - m - n = 3mn - m - n \ge 3mn - \frac{mn}{3} - \frac{mn}{3} = \frac{7}{3} mn > 0.$$
$\square$

---

## 4. Exponential Asymptotic Gap, Non-Vacuous Witnesses, and Incomplete-DFA Remark

### Exponential asymptotic gap
Suppose $m = n \ge 3$ and $d^1_{q,\sigma} = d^2_{p,\sigma} = d \ge 2$ for all $q, p, \sigma$. Then:
- Lemma 3.1 gives $U_{\cup,\sigma} = n^2 d^2 + 2 n d^{n+1} = \Theta(n d^{n+1})$.
- Theorem 1's construction gives
  $$H_{\cup,\sigma} \le n^2(d^2 + 1) + 2n \big(d\big((d-1)^{n-1}(d + n - 1) + 1\big) + 1\big) = \Theta\!\big(n^2 (d-1)^{n-1}\big).$$
  - At $d = 2$: $H_{\cup,\sigma} \le 5n^2 + 4n(n+2) + 2n = 9n^2 + 10n = \Theta(n^2)$, versus $U_{\cup,\sigma} = 4n^2 + 2n \cdot 2^{n+1} = \Theta(n 2^n)$.
  - For every fixed $d \ge 2$: $\frac{H_{\cup,\sigma}}{U_{\cup,\sigma}} \le O\!\left(n \left(1 - \frac{1}{d}\right)^n\right) \to 0$ exponentially fast.
  - Even when $d = n \to \infty$: $\frac{H_{\cup,\sigma}}{U_{\cup,\sigma}} \to \frac{2}{e} \approx 0.7358 < 1$.
  - Even when $d \gg n$: $\Phi(d, \dots, d) + 1 = d^n - \binom{n}{2} d^{n-2} + O(d^{n-3}) < d^n$, still strictly below $U_{\cup,\sigma}$.

### Explicit non-vacuous witness family (all $m, n \ge 3$, $d \ge 2$)
To confirm that Theorem 1 applies non-vacuously to minimal, trimmed, pairwise-disjoint complete WDTAs with all $m$ and $n$ vertical states reachable and pairwise distinguishable (and all horizontal languages non-empty):

Let $\Sigma = \{a_0, \dots, a_{m-1}, b_0, \dots, b_{n-1}, c\}$, $Q_1 = \{q_0, \dots, q_{m-1}\}$, $F_1 = \{q_0\}$, and $\Gamma_1 = Q_1 \cup \Sigma$. For each $\sigma \in \Sigma$:
- For $i \in \{1, \dots, m-1\}$, set $\delta_1(q_i, \sigma) := \Gamma_1^* c^{d-2} a_i$, recognized by the complete $d$-state DFA $D_i$ on $\{0, \dots, d-1\}$ with start $0$, accepting state $d-1$, and transitions:
  - for $0 \le s \le d-3$: $c \mapsto s+1$, all other letters $\mapsto 0$;
  - for $s = d-2$: $c \mapsto d-2$, $a_i \mapsto d-1$, all other letters $\mapsto 0$;
  - for $s = d-1$: $c \mapsto 1$ (if $d \ge 3$) or $0$ (if $d = 2$), $a_i \mapsto d-1$ (if $d = 2$) or $0$ (if $d \ge 3$), all other letters $\mapsto 0$.
- For $i = 0$, define $T_\sigma := \{a_0, q_k\}$ if $\sigma = a_k$ with $1 \le k \le m-1$, and $T_\sigma := \{a_0\}$ otherwise; set $\delta_1(q_0, \sigma) := \{\varepsilon\} \cup \Gamma_1^* c^{d-2} T_\sigma$, recognized by the complete $d$-state DFA $D_0$:
  - if $d = 2$: states $\{0, 1\}$, start $1$, accepting $\{1\}$, $x \in T_\sigma \mapsto 1$, all other letters $\mapsto 0$;
  - if $d \ge 3$: states $\{0, \dots, d-1\}$, start $d-1$, accepting $\{d-1\}$, transitions for $0 \le s \le d-3$ as above; from $s = d-2$: $c \mapsto d-2$, $x \in T_\sigma \mapsto d-1$, else $\mapsto 0$; from $s = d-1$: $c \mapsto 1$, else $\mapsto 0$.

Check:
1. **Minimality and completeness:** Every $D_i$ is complete, has all $d$ states reachable (for $d = 2$: $\varepsilon, c$ reach $1, 0$ when $i = 0$ and $\varepsilon, a_i$ reach $0, 1$ when $i \ge 1$; for $d \ge 3$: $\varepsilon, a_0, c^s$ [$1 \le s \le d-2$] reach $d-1, 0, s$ when $i = 0$, and $\varepsilon, c^s$ [$1 \le s \le d-2$], $c^{d-2} a_i$ reach $0, s, d-1$ when $i \ge 1$), and pairwise inequivalent ($d-1$ is the unique accepting state, and for $0 \le s_1 < s_2 \le d-2$, $c^{d-2-s_2} a_i$ [or $a_0$] sends $s_2 \mapsto d-1$ and $s_1 \mapsto 0$).
2. **Pairwise disjointness and non-emptiness:** $\varepsilon$ lies only in $\delta_1(q_0, \sigma)$; every non-empty word in $\delta_1(q_0, \sigma)$ ends in $T_\sigma$, while every word in $\delta_1(q_i, \sigma)$ ($i \ge 1$) ends in $a_i \notin T_\sigma$. All languages are non-empty ($a_0$ or $\varepsilon$ in $q_0$; $c^{d-2} a_i$ in $q_i$).
3. **Vertical reachability and distinguishability:** Height-$1$ trees $t_i := a_0(c^{d-2} a_i)$ reach $q_i$ for every $0 \le i \le m-1$ (and leaf $a_0$ also reaches $q_0$ via $\varepsilon \in \delta_1(q_0, a_0)$). For any $0 \le j_1 < j_2 \le m-1$, setting $k = j_2 \ge 1$, the context $a_k(c^{d-2} \square)$ (with $d-2$ leaf children labeled $c$) maps $t_{j_2}$ to horizontal word $c^{d-2} q_{j_2}$ (accepted in $q_0 \in F_1$ since $q_k \in T_{a_k}$) and maps $t_{j_1}$ to horizontal word $c^{d-2} q_{j_1}$ (rejected since $q_{j_1} \notin T_{a_k} \cup \{a_1,\dots,a_{m-1}\}$).
4. Define $A_2$ symmetrically on $Q_2 = \{p_0, \dots, p_{n-1}\}$, $F_2 = \{p_0\}$, using $b_0, \dots, b_{n-1}$ in place of $a_0, \dots, a_{m-1}$. (Since $a_k \notin \{b_0, \dots, b_{n-1}\}$, the contexts $a_k(c^{d-2}\square)$ and $b_\ell(c^{d-2}\square)$ also work for $A_1, A_2$ simultaneously.)

`verify.py` constructs these exact WDTAs for $(m, n, d) \in \{(3, 3, 2), (3, 3, 3), (4, 3, 2)\}$, checks completeness, minimality (partition refinement), pairwise disjointness, vertical reachability/distinguishability, builds our $B_\cup$, confirms its horizontal state count is strictly below Lemma 3.1's bound, and checks $L(B_\cup) = L(A_1) \cup L(A_2)$ on representative trees including all leaf/height-1/height-2 trees over a witness subset.

### Remark: Incomplete DFAs violate Lemma 3.1
Lemma 3.1 cannot be rescued by taking horizontal DFAs to be incomplete (omitting dead states): let $\Sigma = \{a, b, e_1, e_2\}$, $Q_1 = \{q_1\} = F_1$, $Q_2 = \{p_1\} = F_2$. Let $D^1_{q_1,a}$ be the $1$-state incomplete DFA accepting $\{b\}^*$ (single accepting state looping on $b$, undefined on other letters), and let $D^2_{p_1,a}$ be the $2$-state incomplete DFA accepting $\{b\}$ ($0 \xrightarrow{b} 1$, accepting $\{1\}$, all other transitions undefined); set $\delta_1(q_1, e_1) = \{q_1\}$, $\delta_2(p_1, e_1) = \emptyset$, $\delta_1(q_1, e_2) = \emptyset$, $\delta_2(p_1, e_2) = \{p_1\}$, and $\delta_1(q_1, b) = \delta_2(p_1, b) = \emptyset$. In Lemma 3.1's union construction $B_\cup$, the horizontal language $\delta((q_1, \mathrm{dead}), a)$ consists of all words over $\{b\}$ in $\{b\}^* \setminus \{b\} = \{\varepsilon\} \cup \{b^k \mid k \ge 2\}$, whose minimal incomplete (and complete) DFA has **3 states** ($0_{\mathrm{acc}} \xrightarrow{b} 1_{\mathrm{rej}} \xrightarrow{b} 2_{\mathrm{acc}} \circlearrowleft b$), strictly exceeding $|D^1_{q_1,a}| \cdot |D^2_{p_1,a}| = 1 \cdot 2 = 2$. (Indeed, complementing an incomplete DFA requires adding a sink state, so $|D^i_{x,\sigma}|$ without $+1$ applies only to complete DFAs.) Moreover, keeping $F_1 = \{q_1\}$ and setting $Q_2 = \{p_1, p_2\}$ with $F_2 = \{p_2\}$ and $\delta_2(p_2, e_2) = \{p_1\}$ (with $\delta_1(q_1, e_2) = \emptyset$, $\delta_1(q_1, e_1) = \{q_1\}$, $\delta_2(p_1, e_1) = \delta_2(p_2, e_1) = \emptyset$, and $\delta_2(p_2, a) = \delta_2(p_2, b) = \delta_2(p_1, e_2) = \emptyset$) gives $e_1(a(b^k)) \in L(A_1) \cup L(A_2)$ for all $k \ge 0$ while $e_2(a(b^k)) \in L(A_1) \cup L(A_2)$ iff $k = 1$; thus any WDTA recognizing $L(A_1) \cup L(A_2)$ must assign to $a(b^1)$ a vertical state distinct from those of $a(b^0)$ and $a(b^2)$, and in Lemma 3.1's construction itself the single state $(q_1, \mathrm{dead})$ requires $3 > 1 \cdot 2 = 2$ states on symbol $a$.

---

## 5. Note on the Intersection Bound

The formal question in Open problem 1 asks *"Are the upper bounds for the numbers of horizontal states given in Lemma 3.1 tight?"* — answered **NO** by Theorem 1 (and §4) for the union bound. For completeness, we note on the intersection side that for any $m, n \ge 1$ over $\Sigma = \{b, c\}$, setting $\delta_1(q_i, \sigma) = \{w \in (Q_1 \cup \Sigma)^* : (\sum_{r=0}^{m-1} r \#_{q_r}(w) + \#_b(w)) \equiv i \pmod m\}$ and $\delta_2(p_j, \sigma) = \{w \in (Q_2 \cup \Sigma)^* : (\sum_{s=0}^{n-1} s \#_{p_s}(w) + \#_c(w)) \equiv j \pmod n\}$ yields complete minimal DFAs of sizes $m, n$ for which every factor $G_{(q_i,p_j),\sigma}$ in the product construction $B_\cap$ has exactly $mn$ reachable pairwise-distinguishable states (total $m^2 n^2$ per $\sigma$). We do not claim a lower bound over *all* WDTAs recognizing $L(A_1) \cap L(A_2)$ (which may use more than $mn$ vertical states to trade off horizontal states), leaving the prose question of tight lower bounds for WDTAs open.
