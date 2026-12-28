# Proof: `t-Veto-Comb-DCAC` is Fixed-Parameter Tractable in the Number of Voters

**Target:** `chen-jair5515-2veto-comb-dcac`
**Source:** Jiehua Chen, Piotr Faliszewski, Rolf Niedermeier, and Nimrod Talmon, *Elections with Few Voters: Candidate Control Can Be Easy*, *Journal of Artificial Intelligence Research* **60** (2017), 937–1002 (`doi:10.1613/jair.5515`, `jair:11100/26290`), §1.2 Footnote 3 (p. 940 / PDF p. 4), Table 1 (p. 947 / PDF p. 11), and §9 Open Question 1 (p. 978 / PDF p. 42).
**Answer:** **In `FPT` parameterized by the number of voters $n = |V|$**, for **every fixed integer $t \ge 1$** — settling Open Question 1 (`2-Veto-Comb-DCAC`, $t = 2$) and the general case noted in Footnote 3 ($t \ge 2$).

> **Note on a typo in the source paper:** Section 4, item 3 (p. 950 / PDF p. 14) prints *"For each fixed integer $t \ge 2$, $t$-Veto-Comb-DCAC is W[1]-hard."* This contradicts §1.2 Footnote 3 (p. 940), Table 1 (p. 947, entry `? / XP`), §7.1 (p. 975, which cites only $t$-Approval-Comb-DCAC as W[1]-hard from Section 4), and §9 Open Question 1 (p. 978). Inspection of Section 4 (Theorems 4.1–4.4, pp. 952–958) confirms no W[1]-hardness proof for $t$-Veto-Comb-DCAC appears there. Under $\mathrm{FPT} \neq \mathrm{W}[1]$, Theorem 1 below refutes that printed sentence.

---

## 1. Exact Problem Statement and Notation

Following §2.1–§2.2 of Chen et al. (pp. 942–944):

- An instance of **$t$-Veto-Comb-DCAC** (for a fixed integer $t \ge 1$) is a tuple $((C, V), A, d, \kappa, k)$, where:
  - $C$ is a finite set of registered candidates and $A$ is a finite set of unregistered candidates disjoint from $C$; write $m := |C \cup A|$ (so $m \ge 1$ since $d \in C$).
  - $V = \{v_1, \dots, v_n\}$ is a collection of $n = |V|$ voters, each equipped with a strict total preference order $\succ_v$ over $C \cup A$ (most preferred to least preferred).
  - $d \in C$ is the despised candidate.
  - $\kappa : A \to \mathcal{P}(A)$ is a bundling function satisfying **$a \in \kappa(a)$ for every $a \in A$** (p. 944, explicitly listed). For $A' \subseteq A$, write $\kappa(A') := \bigcup_{a \in A'} \kappa(a)$.
  - $k \ge 0$ is a non-negative integer budget.
- For any subset $A' \subseteq A$, let $E' := (C \cup \kappa(A'), V)$ be the resulting election with each vote restricted to $C \cup \kappa(A')$. Under **$t$-Veto** (§2.1.1, p. 943), in each vote $v \in V$, the bottom $\min(t, |C \cup \kappa(A')|)$ candidates receive one **veto** (equivalently $0$ points), and all other candidates receive $0$ vetoes ($1$ point). Denote by $\mathrm{veto}_{E'}(c)$ the total number of vetoes received by $c \in C \cup \kappa(A')$.
- Winners follow the **non-unique-winner model** (§2.1, p. 943): $R(E') = \arg\min_{c \in C \cup \kappa(A')} \mathrm{veto}_{E'}(c)$.
- **Question:** Does there exist $A' \subseteq A$ with $|A'| \le k$ such that $d \notin R(C \cup \kappa(A'), V)$, i.e., there exists some $p \in C \cup \kappa(A')$ with $\mathrm{veto}_{E'}(p) < \mathrm{veto}_{E'}(d)$?

For a voter $v \in V$, define the set of unregistered candidates strictly below $d$ in $v$:
$$B_v := \{x \in A : x \prec_v d\}.$$

---

## 2. Main Theorem

**Theorem 1.** *For every fixed integer $t \ge 1$, $t$-Veto-Comb-DCAC parameterized by the number of voters $n = |V|$ belongs to $\mathrm{FPT}$. Specifically, it can be solved (and a valid witness $A'$ returned on every yes-instance) in word-RAM time*
$$O\!\left(n^2 m^{3t} + n^2 m^t \cdot 2^{(2t)^{2^{n-1}}}\right)$$
*(where $m = |C \cup A|$). In particular, for $2$-Veto-Comb-DCAC ($t = 2$), the running time is $O\!\left(n^2 m^6 + n^2 m^2 \cdot 2^{4^{2^{n-1}}}\right)$.*

*(In the case $n = 0$, the algorithm outputs `NO` in $O(1)$ time.)*

For $t = 1$, this also recovers `Veto-Comb-DCAC ∈ FPT(n)` (Corollary 7.6, p. 975 gives a faster single-exponential bound). The key structural ingredient is an iterated Erdős–Szekeres bound showing that whenever a large enough pool of safe unregistered candidates remains and the residual budget is at least $2t + 1$, a *single* voter vetoing $d$ suffices to guarantee a yes-instance with an unvetoed challenger.

---

## 3. Iterated Erdős–Szekeres Lemma

For integers $t \ge 1$ and $i \ge 1$, define recursively
$$L_1(t) := 2t + 1, \qquad L_i(t) := \bigl(L_{i-1}(t) - 1\bigr)^2 + 1 \quad (i \ge 2).$$

**Lemma 1 (Closed form).** *For all integers $t \ge 1$ and $i \ge 1$,*
$$L_i(t) = (2t)^{2^{i-1}} + 1.$$

*Proof.* For $i = 1$, $(2t)^{2^0} + 1 = 2t + 1 = L_1(t)$. For $i \ge 2$, assuming $L_{i-1}(t) = (2t)^{2^{i-2}} + 1$, we obtain
$$L_i(t) = \bigl((2t)^{2^{i-2}}\bigr)^2 + 1 = (2t)^{2 \cdot 2^{i-2}} + 1 = (2t)^{2^{i-1}} + 1. \qquad \square$$

For $t = 2$, the first values are $L_1(2) = 5$, $L_2(2) = 17$, $L_3(2) = 257$, $L_4(2) = 65537$.

**Lemma 2 (Common monotone chain).** *Let $t \ge 1$ and $n \ge 1$, let $U_0$ be a set of size at least $L_n(t)$, and let $\succ_1, \dots, \succ_n$ be $n$ strict total orders on $U_0$. Then there exists a subset $S \subseteq U_0$ of size $2t + 1$ such that for every $i \in [n]$, the restriction $\succ_i|_S$ is either identical to $\succ_1|_S$ or identical to the reverse of $\succ_1|_S$. Moreover, such a subset $S$ can be computed in $O(n |U_0|^2)$ time.*

*Proof.* We induct on $n$. For $n = 1$, $|U_0| \ge 2t + 1$, so any $(2t+1)$-element subset $S \subseteq U_0$ trivially satisfies the claim.

For $n \ge 2$, list the elements of $U_0$ in decreasing $\succ_1$-order as $u_1 \succ_1 u_2 \succ_1 \cdots \succ_1 u_r$ where $r = |U_0| \ge L_n(t) = (L_{n-1}(t) - 1)^2 + 1$. For each $j \in [r]$, let $\rho(u_j) \in [r]$ be the position of $u_j$ in $\succ_n$ (with larger $\rho$ meaning more preferred in $\succ_n$). Since $\rho(u_1), \dots, \rho(u_r)$ is a sequence of at least $(L_{n-1}(t) - 1)^2 + 1$ distinct integers, by the Erdős–Szekeres theorem (1935) it contains either a strictly increasing subsequence or a strictly decreasing subsequence of length at least $L_{n-1}(t)$. (Such a subsequence is computable in $O(r^2)$ time by standard dynamic programming, or $O(r \log r)$ via patience sorting.)

Let $U_1 \subseteq U_0$ be the subset corresponding to that monotone subsequence. Then $|U_1| \ge L_{n-1}(t)$, and $\succ_n|_{U_1}$ equals $\succ_1|_{U_1}$ (if $\rho$ is strictly decreasing along $U_1$) or its reverse (if $\rho$ is strictly increasing along $U_1$). Applying the induction hypothesis to $U_1$ with orders $\succ_1, \dots, \succ_{n-1}$ yields $S \subseteq U_1$ of size $2t + 1$ on which every $\succ_i$ ($i \in [n-1]$) agrees with $\succ_1|_S$ or its reverse. Because $S \subseteq U_1$, the same holds for $\succ_n|_S$. Summing the $O(|U_0|^2)$ DP step over $i = n, n-1, \dots, 2$ gives total construction time $O(n |U_0|^2)$. $\square$

**Corollary 1 (Zero-veto median).** *If $S = \{s_1, \dots, s_{2t+1}\}$ satisfies Lemma 2 with $s_1 \succ_1 s_2 \succ_1 \cdots \succ_1 s_{2t+1}$, then in any election $E' = (C', V)$ with $S \subseteq C'$, the middle element $y := s_{t+1}$ receives $\mathrm{veto}_{E'}(y) = 0$.*

*Proof.* For each voter $v_i \in V$, either $s_{t+2}, \dots, s_{2t+1}$ all lie strictly below $y$ in $\succ_i$ (when $\succ_i|_S = \succ_1|_S$), or $s_1, \dots, s_t$ all lie strictly below $y$ in $\succ_i$ (when $\succ_i|_S$ is the reverse of $\succ_1|_S$). In both cases at least $t$ elements of $S \subseteq C'$ are strictly below $y$ in $\succ_i$, so $y$ is never among the bottom $t$ candidates of $v_i$. $\square$

---

## 4. The FPT Algorithm

Given an instance $((C, V), A, d, \kappa, k)$ of $t$-Veto-Comb-DCAC with $n = |V|$ and $m = |C \cup A|$:

1. **Zero-voter check.** If $n = 0$, return `NO`.
2. **Guess a vetoing voter $v_0$ and a minimal witness $A_0$ for its bottom set.**
   For each voter $v_0 \in V$:
   - Compute $c_0 := |\{x \in C : x \prec_{v_0} d\}|$, $r_0 := (t - 1) - c_0$, and $B_{v_0} := \{x \in A : x \prec_{v_0} d\}$.
   - If $r_0 < 0$, continue to the next voter (since adding candidates cannot remove registered candidates below $d$, $v_0$ can never veto $d$).
   - Enumerate every subset $A_0 \subseteq A$ with $|A_0| \le \min(k, r_0)$:
     - Compute $T_0 := \kappa(A_0) \cap B_{v_0}$. If $|T_0| > r_0$, skip this $A_0$.
     - Compute the safe residual pool
       $$A_{\mathrm{safe}} := \{a \in A : \kappa(a) \cap B_{v_0} \subseteq T_0\}, \qquad A_{\mathrm{rem}} := A_{\mathrm{safe}} \setminus A_0,$$
       and set the residual budget $k' := k - |A_0|$.
     - **Subcase 1 ($k' \le 2t$).** Use DFS backtracking over $A_{\mathrm{rem}}$ (maintaining multiplicities `cnt[u]` for $u \in A$, initialized from $A_0$) to test every subset $A'' \subseteq A_{\mathrm{rem}}$ with $|A''| \le k'$. If for some $A''$, $d \notin R(C \cup \kappa(A_0 \cup A''), V)$, return `YES` (with witness $A_0 \cup A''$).
     - **Subcase 2 ($k' \ge 2t + 1$).** Compute $U := \kappa(A_{\mathrm{rem}})$. Test whether $|U| \ge L_n(t)$ using the early-exit squaring routine: initialize $\mathrm{cap} := 2t$; if $\mathrm{cap} \ge |U|$ then $|U| < L_n(t)$; otherwise repeat $n - 1$ times setting $\mathrm{cap} \leftarrow \mathrm{cap}^2$ and stopping with $|U| < L_n(t)$ if $\mathrm{cap} \ge |U|$; if the loop finishes with $\mathrm{cap} < |U|$, then $|U| \ge L_n(t)$.
       - **Subcase 2a ($|U| \ge L_n(t)$).** Return `YES`. (To output an explicit witness: apply Lemma 2 to $U$ and $V$ to find a $(2t+1)$-element common monotone chain $S \subseteq U$; for each $s \in S$, choose one $a_s \in A_{\mathrm{rem}}$ with $s \in \kappa(a_s)$; return $A' := A_0 \cup \{a_s : s \in S\}$.)
       - **Subcase 2b ($|U| < L_n(t)$).** Use the same DFS backtracking over $A_{\mathrm{rem}}$ to test every subset $A'' \subseteq A_{\mathrm{rem}}$ with $|A''| \le k'$. If for some $A''$, $d \notin R(C \cup \kappa(A_0 \cup A''), V)$, return `YES` (with witness $A_0 \cup A''$).
3. If no branch returned `YES`, return `NO`.

---

## 5. Proof of Correctness

### Soundness

Every acceptance in Subcase 1 or Subcase 2b explicitly verifies $A' = A_0 \cup A'' \subseteq A$, $|A'| \le |A_0| + k' = k$, and $d \notin R(C \cup \kappa(A'), V)$.

Suppose Subcase 2a triggers for some $(v_0, A_0)$ with $r_0 \ge 0$, $|A_0| \le \min(k, r_0)$, $|T_0| \le r_0$, $k' = k - |A_0| \ge 2t + 1$, and $|U| = |\kappa(A_{\mathrm{rem}})| \ge L_n(t)$.
First, verify the early-exit squaring routine: initially $\mathrm{cap}_0 = 2t = L_1(t) - 1$, and after $j$ squarings $\mathrm{cap}_j = (2t)^{2^j} = L_{j+1}(t) - 1$. Because $2t \ge 2$, the sequence $\mathrm{cap}_j$ is strictly increasing; hence $\mathrm{cap}_j \ge |U|$ implies $L_n(t) - 1 = \mathrm{cap}_{n-1} \ge |U|$, i.e., $|U| < L_n(t)$, while finishing with $\mathrm{cap}_{n-1} < |U|$ means $|U| \ge L_n(t)$.

Next, let $S \subseteq U$ be the $(2t+1)$-element common monotone chain given by Lemma 2, let $y$ be its median element, and let $A'' := \{a_s : s \in S\} \subseteq A_{\mathrm{rem}}$ (one element covering each $s \in S$) and $A' := A_0 \cup A''$. Then:
1. **Budget:** Since $A_0$ and $A''$ are disjoint and $|A''| \le |S| = 2t + 1 \le k'$, we have $A' \subseteq A$ and $|A'| = |A_0| + |A''| \le |A_0| + k' = k$.
2. **Candidate $d$ is vetoed by $v_0$:** Because every $a \in A'' \subseteq A_{\mathrm{rem}} \subseteq A_{\mathrm{safe}}$ satisfies $\kappa(a) \cap B_{v_0} \subseteq T_0$ and $\kappa(A_0) \cap B_{v_0} = T_0$, we have $\kappa(A') \cap B_{v_0} = T_0$. Therefore the number of candidates strictly below $d$ in $v_0$ within $E' := (C \cup \kappa(A'), V)$ is
   $$|\{x \in C : x \prec_{v_0} d\}| + |T_0| = c_0 + |T_0| \le c_0 + r_0 = t - 1.$$
   Hence $d$ lies in the bottom $t$ positions of $v_0$ in $E'$, so $\mathrm{veto}_{E'}(d) \ge 1$.
3. **Candidate $y$ receives zero vetoes:** Because $S \subseteq \kappa(A'') \subseteq C \cup \kappa(A')$, Corollary 1 yields $\mathrm{veto}_{E'}(y) = 0$.

Consequently, $\mathrm{veto}_{E'}(y) = 0 < 1 \le \mathrm{veto}_{E'}(d)$, which implies $y \neq d$ and $d \notin R(E')$. (Notice also $|C \cup \kappa(A')| \ge |\{d\}| + |S| \ge 2t + 2 > t$, so the bottom-$t$ veto rule applies non-degenerately.) Thus the instance is indeed a yes-instance.

### Completeness

Assume the instance is a yes-instance, witnessed by $A^* \subseteq A$ with $|A^*| \le k$ and $d \notin R(E^*)$, where $E^* := (C \cup \kappa(A^*), V)$.
- Since $d$ is not a winner, some candidate $p \in C \cup \kappa(A^*)$ satisfies $0 \le \mathrm{veto}_{E^*}(p) < \mathrm{veto}_{E^*}(d)$. Thus $\mathrm{veto}_{E^*}(d) \ge 1$, so in particular $n \ge 1$ (Step 1 does not reject) and some voter $v_0 \in V$ ranks $d$ among the bottom $t$ candidates of $E^*$.
- Let $T^* := \kappa(A^*) \cap B_{v_0}$. Because $v_0$ vetoes $d$ in $E^*$, the total number of candidates below $d$ in $v_0$ is $c_0 + |T^*| \le t - 1$, where $c_0 = |\{x \in C : x \prec_{v_0} d\}|$. Hence $r_0 = (t - 1) - c_0 \ge |T^*| \ge 0$, so the algorithm does not skip $v_0$.
- For each $x \in T^*$, since $x \in \kappa(A^*)$, choose one $a_x \in A^*$ with $x \in \kappa(a_x)$, and set $A_0^* := \{a_x : x \in T^*\}$. Then:
  - $A_0^* \subseteq A^* \subseteq A$,
  - $|A_0^*| \le |T^*| \le r_0$ and $|A_0^*| \le |A^*| \le k$, so $|A_0^*| \le \min(k, r_0)$,
  - $\kappa(A_0^*) \cap B_{v_0} = T^*$ (every $x \in T^*$ lies in $\kappa(a_x) \subseteq \kappa(A_0^*)$, and $A_0^* \subseteq A^*$ implies $\kappa(A_0^*) \cap B_{v_0} \subseteq \kappa(A^*) \cap B_{v_0} = T^*$).
- Therefore the algorithm visits the pair $(v_0, A_0^*)$ with $T_0 = T^*$ and $|T_0| \le r_0$.
- Moreover, for every $a \in A^*$, $\kappa(a) \cap B_{v_0} \subseteq \kappa(A^*) \cap B_{v_0} = T^* = T_0$, so $A^* \subseteq A_{\mathrm{safe}}$. Writing $A''^* := A^* \setminus A_0^*$, we have $A''^* \subseteq A_{\mathrm{rem}}$ and $|A''^*| = |A^*| - |A_0^*| \le k - |A_0^*| = k'$, with $A_0^* \cup A''^* = A^*$.
- Now consider the branch executed at $(v_0, A_0^*)$:
  - If $k' \le 2t$, Subcase 1 tests all subsets $A'' \subseteq A_{\mathrm{rem}}$ of size at most $k'$, including $A''^*$, and returns `YES` (if not already accepted earlier).
  - If $k' \ge 2t + 1$ and $|U| \ge L_n(t)$, Subcase 2a immediately returns `YES`.
  - If $k' \ge 2t + 1$ and $|U| < L_n(t)$, Subcase 2b tests all subsets $A'' \subseteq A_{\mathrm{rem}}$ of size at most $k'$, including $A''^*$, and returns `YES` (if not already accepted earlier).

Note that the completeness argument also covers $A^* = \emptyset$ (where $T^* = \emptyset$, $A_0^* = \emptyset$, $A''^* = \emptyset$) and degenerate cases with $|C \cup \kappa(A')| \le t$ (which cannot satisfy $d \notin R(E')$, since all candidates receive $n$ vetoes). $\square$

---

## 6. Running Time Analysis

Assume $n \ge 1$ and fixed $t \ge 1$. Note $m = |C \cup A| \ge 1$ and $|A| \le m$.

1. **Outer choices $(v_0, A_0)$.** There are $n$ choices of $v_0 \in V$. Since $r_0 \le t - 1$, the number of subsets $A_0 \subseteq A$ with $|A_0| \le \min(k, r_0)$ is at most
   $$\sum_{j=0}^{t-1} \binom{|A|}{j} \le t \cdot m^{t-1} = O(m^{t-1}).$$
   Thus there are at most $O(n m^{t-1})$ pairs $(v_0, A_0)$.

2. **Per-pair setup.** Computing $c_0, r_0, B_{v_0}$ takes $O(m)$ time. Computing $T_0 = \kappa(A_0) \cap B_{v_0}$ takes $O(tm)$ time. Computing $A_{\mathrm{safe}}$, $A_{\mathrm{rem}}$, and $U = \kappa(A_{\mathrm{rem}})$ takes $O(m^2)$ time using boolean arrays indexed by $A$. The early-exit check for $|U| \ge L_n(t)$ executes at most $n - 1$ squarings on integers strictly below $m^2$ (since squaring stops as soon as $\mathrm{cap} \ge |U|$, and $|U| \le m$), taking $O(n)$ word-RAM time (and $O(n \log^2 m)$ bit time). Across all pairs $(v_0, A_0)$, setup takes $O(n m^{t+1} + n^2 m^{t-1}) \le O(n^2 m^{3t})$ time (since $t \ge 1 \implies 3t \ge t + 2 > t + 1$).

3. **DFS backtracking cost.** In both Subcase 1 and Subcase 2b, DFS over $A_{\mathrm{rem}} = [a_1, \dots, a_q]$ maintains reference counts `cnt[u]` for $u \in A$, initialized from $A_0$ in $O(tm)$ time. Each time an element $a_j$ is included, updating `cnt[u]` on entry and exit costs $O(|\kappa(a_j)|) = O(m)$ time; this inclusion step maps injectively to the leaf obtained by skipping all remaining elements $a_{j+1}, \dots, a_q$ (since $a_j$ is the last element of that leaf's chosen set $A''$). At each leaf, computing all veto counts by scanning each voter's preference order in reverse and checking membership in $C \cup \{u : \mathrm{cnt}[u] > 0\}$ takes $O(nm)$ time, followed by $O(m)$ time to test whether some candidate has strictly fewer vetoes than $d$. Hence the total time of a DFS call visiting $\Lambda$ leaves is $O(tm + \Lambda \cdot nm)$.

   - **Subcase 1 ($k' \le 2t$).** $\Lambda = \sum_{j=0}^{\min(k', |A_{\mathrm{rem}}|)} \binom{|A_{\mathrm{rem}}|}{j} \le (2t + 1) m^{2t} = O(m^{2t})$. Cost per pair: $O(n m^{2t+1})$. Summed over $O(n m^{t-1})$ pairs: **$O(n^2 m^{3t})$**.
   - **Subcase 2b ($k' \ge 2t + 1$ and $|U| < L_n(t)$).** Because **$a \in \kappa(a)$ for every $a \in A$**, we have $A_{\mathrm{rem}} \subseteq \kappa(A_{\mathrm{rem}}) = U$, so
     $$|A_{\mathrm{rem}}| \le |U| \le L_n(t) - 1 = (2t)^{2^{n-1}}.$$
     Hence $\Lambda \le 2^{|A_{\mathrm{rem}}|} \le 2^{(2t)^{2^{n-1}}}$. Cost per pair: $O(n m \cdot 2^{(2t)^{2^{n-1}}})$. Summed over $O(n m^{t-1})$ pairs: **$O\!\left(n^2 m^t \cdot 2^{(2t)^{2^{n-1}}}\right)$**.

4. **Subcase 2a termination.** Executed at most once (it terminates the algorithm immediately). Since $L_n(t) \le |U| \le m$, Lemma 2 runs in $O(n |U|^2) = O(n m^2)$ time, and finding one $a_s \in A_{\mathrm{rem}}$ per $s \in S$ takes $O(tm^2)$ time (actually $O(m^2)$ by storing a single cover pointer per $u \in U$ during setup). Both are dominated by $O(n^2 m^{3t})$.

Adding these bounds yields total running time
$$O\!\left(n^2 m^{3t} + n^2 m^t \cdot 2^{(2t)^{2^{n-1}}}\right),$$
which is of the form $f(n) \cdot |I|^{O(1)}$ for every fixed integer $t \ge 1$ (polynomial degree $3t$ independent of $n$). $\square$

---

## 7. Remarks

1. **Unique-winner destructive control ($R(E') \neq \{d\}$).** The same threshold yields an even simpler $\mathrm{FPT}(n)$ algorithm for the variant asking whether $d$ can be prevented from being the *unique* winner: if $k \le 2t$, brute-force all $O(m^{2t})$ subsets $A'$ of size $\le k$; if $k \ge 2t + 1$ and $|\kappa(A)| \ge L_n(t)$, immediately return `YES` (covering a $(2t+1)$-element common monotone chain yields $y \in \kappa(A') \subseteq A$ with $y \neq d$ and $\mathrm{veto}_{E'}(y) = 0 \le \mathrm{veto}_{E'}(d)$, so $R(E') \neq \{d\}$); otherwise $|A| \le |\kappa(A)| < L_n(t)$ and brute-force all $2^{L_n(t)-1}$ subsets.
2. **Dropping reflexivity ($a \in \kappa(a)$).** Even if the requirement $a \in \kappa(a)$ were dropped, deduplicating candidates in $A$ with identical bundle sets $\kappa(a)$ leaves the problem equivalent and guarantees $|A_{\mathrm{rem}}| \le 2^{|U|} \le 2^{(2t)^{2^{n-1}}}$ in Subcase 2b, preserving $\mathrm{FPT}(n)$ membership (with triply exponential dependence $2^{2^{(2t)^{2^{n-1}}}}$).
3. **Parameterization by $n + t$.** The running time above has $t$ in the exponent of $m$ ($m^{3t}$), so Theorem 1 establishes $\mathrm{FPT}(n)$ for each fixed $t \ge 1$ (matching Open Question 1 and Footnote 3), not $\mathrm{FPT}(n + t)$.
4. **Tightness.** The doubly exponential dependence $2^{(2t)^{2^{n-1}}}$ comes directly from iterating Erdős–Szekeres across $n$ voters. Optimizing the function $f(n)$ (e.g., via multi-dimensional Erdős–Szekeres / Dilworth bounds on common monotone subsets across $n$ orders, or avoiding the $L_n(t)$ threshold altogether) is an interesting follow-up.

---

## 8. Computational Verification Scope

`verify.py` (exact pure-integer Python stdlib script, AST-audited: imports only `ast` and `sys`, zero floats, complex numbers, division, modulo, exponentiation, shifts, or bitwise ops) checks:
- Exact equality of the recurrence $L_i(t)$ and closed form $(2t)^{2^{i-1}} + 1$ plus the early-exit squaring routine for $t, n \in \{1, 2, 3, 4\}$ (including $L_4(2) = 65537$).
- The iterated Erdős–Szekeres DP witness extractor on all $5! = 120$ second orders at $(t=1, n=2, |U|=5)$ and deterministic random profiles at $(t=2, n=2, |U|=17)$, $(t=1, n=3, |U|=17)$, $(t=3, n=2, |U|=37)$, and $(t=2, n=3, |U|=257)$.
- The full `FPT(n)` algorithm (checking every returned `YES` witness directly) against exact $2^{|A|}$ brute force on targeted edge cases (including the 5-voter bundle-separation witness, $n=0$, $|C \cup A| \le t$, $k=0$, non-empty $A_0$, and large Subcase 2a instances up to $|U|=257$) and $300$ deterministic random instances across $t \in \{1, 2, 3\}$, $n \in \{1, 2, 3\}$.
- Both remarks (unique-winner destructive control on $100$ random instances and non-reflexive $\kappa$ deduplication on $40$ random instances).

Finite computational checks do not substitute for the general proofs above. Nothing here is externally peer-reviewed or formalized in Lean 4.
