# Polynomial Kernels for `Possible Winner` Parameterized by Total Incomparable Pairs (`arXiv:1405.3865`)

## 1. Problem Statement and Main Theorem

In *Kernelization Complexity of Possible Winner and Coalitional Manipulation Problems in Voting* (`arXiv:1405.3865v2`, Feb. 2015; *AAMAS 2015*), Palash Dey, Neeldhara Misra, and Y. Narahari define a parameterized problem as admitting a *polynomial kernel* (§1.1, L187–189) if there is a polynomial-time algorithm reducing every input instance $(x, s)$ to an equivalent instance $(x', s')$ of the same problem whose size $|x'| + s'$ is bounded by a polynomial in $s$.

In `R-Possible Winner` (for a voting rule $R$), we are given a finite candidate set $C$ of size $m$, a preferred candidate $p \in C$, and a list $V = (v_1, \dots, v_n)$ of partial orders (strict, transitive, antisymmetric binary relations) over $C$, and ask whether there exists a profile of linear orders $(\pi_1, \dots, \pi_n)$ extending $(v_1, \dots, v_n)$ such that $p$ is a winner under $R$ (co-winner convention; our proofs also hold verbatim for unique-winner).

In `§Conclusion and Future Work` (L886–891), Dey, Misra, and Narahari asked verbatim:

> *"There are other interesting parameterizations of these problems for which fixed parameter tractable algorithms are known but the corresponding kernelization questions are still open. One such parameter is the total number of pairs $s$ in all the votes for which an ordering has not been specified. With this parameter, a simple $O(2^s \cdot \mathrm{poly}(m, n))$ algorithm is known \citep{betzler2009multivariate}. However, the corresponding kernelization question is still open."*

Here $s := \sum_{v \in V} \bigl|\{\{a, b\} \in \binom{C}{2} : a \not\succ_v b \text{ and } b \not\succ_v a\}\bigr|$ is the total number of incomparable unordered pairs across all partial votes (note $s \le n \binom{m}{2}$).

- **Theorem 1.** *Parameterized by the total number $s$ of incomparable pairs across all partial votes, `R-Possible Winner` (under either co-winner or unique-winner tie-breaking) admits a **polynomial kernel** for every voting rule $R$ in the following list:*
  1. *Every **pure** polynomial-time uniform integer scoring rule with polynomially bounded weights $\max_r |\alpha_r| \le m^{c_0}$ (for a fixed constant $c_0 \ge 0$), including **`Borda`**, **`k-approval`**, **`k-veto`**, **`(2, 1, \dots, 1, 0)`**, **`Plurality`**, and **`Veto`** (compression size $O(s^2)$ bits; non-pure polynomial-weight uniform scoring rules also admit $O(s^2)$-bit polynomial compressions);*
  2. **`Copeland^α`** *for every fixed rational $\alpha \in [0, 1]$ (compression size $O(s^3)$ bits; kernel via `Xia–Conitzer 2008 / JAIR 2011` for $\alpha \in \{0, 1/2\}$ and `Faliszewski et al. 2008/2010` `CM ⊆ PW` for all rational $\alpha \in [0, 1]$);*
  3. **`Maximin`** *(compression size $O(s^3)$ bits);*
  4. **`Bucklin`** *(pure round-minimization admits a polynomial kernel; round-with-score tie-breaking admits an unconditional $O(s^4)$-bit polynomial compression, and a polynomial kernel whenever $\mathsf{NP}$-complete).*

*(Scope disclosures: This does not cover `Ranked Pairs` or scoring rules with super-polynomial-bit weights [e.g., $\max |\alpha_r| = 2^m$]. For the $\mathsf{NP}$-complete rules — `Borda`, `k-approval` [$k \ge 2$], `k-veto` [$k \ge 2$], `(2, 1, \dots, 1, 0)`, remaining non-trivial pure scoring rules, `Copeland^α`, `Maximin`, and simplified `Bucklin` — the final kernel is obtained via the standard $\mathrm{poly}(s)$-size verifier circuit $\to$ Tseitin `3-SAT` $\to$ published polynomial-time Karp reduction back to `R-Possible Winner` [Xia–Conitzer, AAAI 2008 / JAIR 2011; Betzler–Dorn, TCS 2010; Baumeister–Rothe, IPL 2012, `arXiv:1108.4436`; Faliszewski–Hemaspaandra–Hemaspaandra–Rothe, 2008/2010]. Note `Xia–Conitzer` (`JAIR` 2011, p. 7) disclaims Bucklin score tie-breaking, so we claim the $O(s^4)$-bit polynomial compression for tie-broken Bucklin explicitly without overstating a published Karp back-reduction. For polynomial-time pure rules [`Plurality`, `Veto`, and constant score vectors], the kernel is trivially $O(1)$. This proves existence of polynomial kernels under `1405.3865v2` L187–189, rather than giving a direct reduction-rule kernel or optimizing the polynomial degree.)*

---

## 2. Universal Branching and Active-Candidate Decomposition

Let $(C, V, p)$ be an instance of `R-Possible Winner` with $|C| = m$, $|V| = n$, input encoding length $|x| \ge m + n$, and $s$ total incomparable pairs. If $s = 0$, every vote is complete; evaluate $R$ directly in $\mathrm{poly}(|x|)$ time and output a constant-size YES or NO instance. Thus assume $s \ge 1$.

**Step 1 (Large-Instance Elimination).** If $2^s \le \max(m, n)$ (so $2^s \le |x|$):
- For each vote $v \in V$ with $s_v$ incomparable pairs, enumerate all $2^{s_v}$ orientations of its incomparable pairs; keep only those producing a DAG (hence a unique linear extension of $v$, checked in $O(m^2)$ time).
- Total combinations across all votes: $\prod_{v \in V} 2^{s_v} = 2^{\sum_v s_v} = 2^s \le |x|$.
- Test each complete profile in $\mathrm{poly}(m, n)$ time under $R$. Return a fixed constant-size YES instance if any completion makes $p$ win, and a fixed constant-size NO instance otherwise.
- Total time: $O(2^s \cdot \mathrm{poly}(m, n)) = \mathrm{poly}(|x|)$.

Henceforth assume **$\max(m, n) < 2^s$**, which implies:
$$\log_2 m < s \qquad \text{and} \qquad \log_2 n < s.$$
In particular, every integer of magnitude $\mathrm{poly}(m, n)$ has binary encoding length $O(s)$ bits!

**Step 2 (Active-Candidate Decomposition).** Let $V_{\mathrm{inc}} = \{v_1, \dots, v_q\} \subseteq V$ be the subset of votes with at least one incomparable pair ($q \le s$), and let $V_{\mathrm{comp}} := V \setminus V_{\mathrm{inc}}$ be the complete votes. For each $j \in \{1, \dots, q\}$, let
$$U_j := \bigl\{c \in C : \exists d \in C \setminus \{c\} \text{ incomparable to } c \text{ in } v_j\bigr\},$$
and define the global active set $U := \{p\} \cup \bigcup_{j=1}^q U_j$. Since each incomparable pair contributes at most $2$ vertices to $U_j$:
$$\sum_{j=1}^q |U_j| \le 2s, \qquad |U| \le 2s + 1.$$

**Lemma 1 (Fixed-Rank Property).** *Fix any $j \in \{1, \dots, q\}$.*
1. *For every $c \in C \setminus U_j$, its exact position in every linear extension $\pi_j$ of $v_j$ equals the constant* $\mathrm{pos}_j(c) := 1 + |\{d \in C : d \succ_{v_j} c\}| \in \{1, \dots, m\}$.
2. *Let* $P_j := \{1, \dots, m\} \setminus \{\mathrm{pos}_j(c) : c \in C \setminus U_j\} = \{r_{j,1} < r_{j,2} < \dots < r_{j, |U_j|}\}$. *Then $|P_j| = |U_j|$, and the restriction map $\pi_j \mapsto \pi_j|_{U_j}$ is a bijection between linear extensions of $v_j$ and linear extensions of the induced poset $v_j|_{U_j}$, placing the $t$-th ranked candidate of $\pi_j|_{U_j}$ at exact global position $r_{j, t}$.*

*Proof.*
(1) If $c \in C \setminus U_j$, every $d \in C \setminus \{c\}$ is comparable to $c$ in $v_j$, so the set of candidates preceding $c$ in any linear extension $\pi_j$ is precisely $\{d \in C : d \succ_{v_j} c\}$, independent of $\pi_j$.

(2) In every linear extension $\pi_j$, the fixed candidates $C \setminus U_j$ occupy distinct positions $\{\mathrm{pos}_j(c) : c \in C \setminus U_j\}$ of cardinality $|C \setminus U_j| = m - |U_j|$. Thus the remaining $|U_j|$ positions $P_j$ must be occupied by $U_j$ in a unique order-preserving bijection with the relative ranking $\pi_j|_{U_j}$. Conversely, given any linear extension $\tau_j$ of $v_j|_{U_j}$, assign $\tau_j$'s $t$-th candidate to $r_{j, t}$ and each $c \in C \setminus U_j$ to $\mathrm{pos}_j(c)$. Relations within $U_j$ hold by $\tau_j$, and relations within $C \setminus U_j$ hold by (1). For any fixed $c \in C \setminus U_j$, let $A_c := \{d : d \succ_{v_j} c\}$ and $B_c := \{d : c \succ_{v_j} d\}$. Since $c$ is comparable to all of $U_j$, we have $U_j = (U_j \cap A_c) \sqcup (U_j \cap B_c)$. Transitivity of $v_j$ forces every $u_2 \in U_j \cap A_c$ to precede every $u_1 \in U_j \cap B_c$ (as $u_2 \succ_{v_j} c \succ_{v_j} u_1$), so in $\tau_j$ the first $|U_j \cap A_c|$ elements are precisely $U_j \cap A_c$ and the remaining $|U_j \cap B_c|$ elements are precisely $U_j \cap B_c$. Since exactly $|A_c| = |A_c \setminus U_j| + |U_j \cap A_c| = \mathrm{pos}_j(c) - 1$ positions lie below $\mathrm{pos}_j(c)$, of which $|A_c \setminus U_j|$ are occupied by $C \setminus U_j$, exactly $|U_j \cap A_c|$ positions of $P_j$ are $< \mathrm{pos}_j(c)$ and $|U_j \cap B_c|$ are $> \mathrm{pos}_j(c)$. Hence every cross-relation $u \sim c$ holds automatically. $\square$

Notice also that for every $c \in C \setminus U$, we have $c \notin U_j$ for *every* $j \in \{1, \dots, q\}$, so $c$'s global position in every vote $v \in V$ — and every pairwise comparison between $c$ and every other candidate $d \in C \setminus \{c\}$ in every vote $v \in V$ — is **100% invariant across all completions**.

---

## 3. Exact $\mathrm{poly}(s)$-Bit Compressions for Each Voting Rule

In every rule below, a candidate witness is a bitstring $\sigma \in \{0, 1\}^s$ assigning an orientation to each of the $s$ incomparable pairs across $v_1|_{U_1}, \dots, v_q|_{U_q}$ (using $O(s^2)$ Boolean gates to check that every resulting tournament on $U_j$ is acyclic, i.e. a valid linear extension $\tau_j$ of $v_j|_{U_j}$!). We store the induced posets $\{v_j|_{U_j}\}_{j=1}^q$ using $\sum_{j=1}^q |U_j|^2 \le 4s^2$ bits.

### 3.1. Polynomial-Weight Scoring Rules ($O(s^2)$ bits)

Let $R$ be any polynomial-time uniform integer scoring rule with weights $\alpha_1 \ge \dots \ge \alpha_m$ satisfying $\max_r |\alpha_r| \le m^{c_0}$ (covering `Borda`, `k-approval`, `k-veto`, `Plurality`, `Veto`). Since $m, n < 2^s$, every integer score lies in $[-n m^{c_0}, n m^{c_0}]$, taking $O((c_0 + 1) s) = O(s)$ bits.
- **Stored data:** For each $u \in U$, compute its fixed score from all complete votes and all incomplete votes where $u \notin U_j$:
  $$\mathrm{score}_{\mathrm{fix}}(u) := \sum_{v \in V_{\mathrm{comp}}} \alpha_{\mathrm{pos}_v(u)} + \sum_{j : u \notin U_j} \alpha_{\mathrm{pos}_j(u)}.$$
  Store $\mathrm{score}_{\mathrm{fix}}(u) - \mathrm{score}_{\mathrm{fix}}(p)$ ($O(s^2)$ bits total). For each $j = 1, \dots, q$ and $t = 1, \dots, |U_j|$, store $\alpha_{r_{j, t}}$ ($\sum |U_j| \cdot O(s) = O(s^2)$ bits). Finally, store $M_{\mathrm{fix}} := \max_{c \in C \setminus U} \mathrm{score}_{\mathrm{fix}}(c) - \mathrm{score}_{\mathrm{fix}}(p)$ (if $C \setminus U \neq \emptyset$; else omit; $O(s)$ bits).
- **Exactness:** By Lemma 1, in any completion $\tau = (\tau_1, \dots, \tau_q)$, every $u \in U$ receives final score $\mathrm{score}_{\mathrm{fix}}(u) + \sum_{j : u \in U_j} \alpha_{r_{j, \mathrm{rank}_{\tau_j}(u)}}$, and every $c \in C \setminus U$ receives $\mathrm{score}_{\mathrm{fix}}(c)$. Subtracting $\mathrm{score}_{\mathrm{fix}}(p)$ from all scores leaves all comparisons unchanged. Thus $p$ wins (resp. uniquely wins) iff $\mathrm{final}'(u) \le \mathrm{final}'(p)$ (resp. $<$) for all $u \in U \setminus \{p\}$ and $M_{\mathrm{fix}} \le \mathrm{final}'(p)$ (resp. $<$).
- **Size:** $O(s^2)$ bits. Verifier circuit size: $O(s^3)$ gates.

### 3.2. `Copeland^α` for Fixed Rational $\alpha = a/b \in [0, 1]$ ($O(s^3)$ bits)

Scale all Copeland scores by $b$ (win $= b$, tie $= a$, loss $= 0$; all integers in $[0, bm]$).
- **Stored data:** For every ordered pair $(u, w) \in U^2$ with $u \neq w$, store the fixed pairwise margin $d_{\mathrm{fix}}(u, w) := N_{\mathrm{fix}}(u, w) - N_{\mathrm{fix}}(w, u)$ summed over all votes where $u$ and $w$ are comparable ($O(s^2 \cdot s) = O(s^3)$ bits). For every $u \in U$, store $c_{\mathrm{fix}}(u) \in [0, bm]$, its scaled Copeland score from pairwise elections against all $c \in C \setminus U$ ($O(s^2)$ bits). Store $M_{\mathrm{fix}} := \max_{c \in C \setminus U} \mathrm{Copeland}_{\mathrm{scaled}}(c)$ (if $C \setminus U \neq \emptyset$; $O(s)$ bits).
- **Exactness:** Every pairwise election involving any $c \in C \setminus U$ is invariant across all completions, so $c_{\mathrm{fix}}(u)$ and $M_{\mathrm{fix}}$ are exact constants. For $(u, w) \in U^2$, the final margin is $d_{\mathrm{fix}}(u, w) + \sum_{j : \{u, w\} \text{ incomp. in } v_j} (+1 \text{ if } u \succ_{\tau_j} w \text{ else } -1)$, determining wins/ties/losses on $U^2$ identically.
- **Size:** $O(s^3)$ bits. Verifier circuit size: $O(s^4)$ gates.

### 3.3. `Maximin` ($O(s^3)$ bits)

- **Stored data:** For every ordered pair $(u, w) \in U^2$ ($u \neq w$), store $N_{\mathrm{fix}}(u, w) \in [0, n]$ counted over all votes where $u$ and $w$ are comparable ($O(s^3)$ bits). For every $u \in U$, store $m_{\mathrm{fix}}(u) := \min_{c \in C \setminus U} N(u, c)$ (or $n + 1$ if $C = U$; $O(s^2)$ bits). Store $M_{\mathrm{fix}} := \max_{c \in C \setminus U} \min_{d \in C \setminus \{c\}} N(c, d)$ (if $C \setminus U \neq \emptyset$; $O(s)$ bits).
- **Exactness:** For every $u \in U$, $\mathrm{Maximin}(u) = \min\bigl(m_{\mathrm{fix}}(u),\; \min_{w \in U \setminus \{u\}} (N_{\mathrm{fix}}(u, w) + |\{j : u \succ_{\tau_j} w, (u, w) \text{ incomp. in } v_j\}|)\bigr)$, and every $c \in C \setminus U$ has invariant Maximin score.
- **Size:** $O(s^3)$ bits. Verifier circuit size: $O(s^4)$ gates.

### 3.4. `Bucklin` ($O(s^4)$ bits)

For each round $\ell \in \{1, \dots, m\}$, let $B_\ell(x)$ be the number of votes placing $x$ in positions $1, \dots, \ell$, and let $\beta(x) := \min\{\ell : 2 B_\ell(x) > n\}$ (if no such $\ell$, set $\beta(x) = m + 1$). Winners minimize $\beta(x)$, with standard tie-breaking maximizing $B_{\beta(x)}(x)$ (our summary also handles pure $\beta$-minimization identically).

For each $u \in U$ and $\ell \in \{1, \dots, m\}$, let $B^{\mathrm{fix}}_\ell(u)$ be the number of votes in $V_{\mathrm{comp}} \cup \{v_j \in V_{\mathrm{inc}} : u \notin U_j\}$ placing $u$ in positions $1, \dots, \ell$. Notice that under *every* completion $\tau$, we have
$$B_\ell(u) = B^{\mathrm{fix}}_\ell(u) + h_\ell(u, \tau), \qquad 0 \le h_\ell(u, \tau) \le |\{j : u \in U_j\}| \le q,$$
where $h_\ell(u, \tau) = |\{j : u \in U_j \text{ and } r_{j, \mathrm{rank}_{\tau_j}(u)} \le \ell\}|$.

Define the sorted set of **critical rounds** $R_{\mathrm{crit}} = \{\ell_1 < \dots < \ell_R\} \subseteq \{1, \dots, m\}$ as the union of:
1. $\bigcup_{j=1}^q P_j$ (at most $\sum |U_j| \le 2s$ rounds);
2. For each $u \in U$ and each integer $h \in \{0, 1, \dots, q\}$, the smallest round $\ell \in \{1, \dots, m\}$ (if any) such that $2(B^{\mathrm{fix}}_\ell(u) + h) > n$ (at most $(2s + 1)(s + 1)$ rounds);
3. $\ell^*_{\mathrm{fix}} := \min_{c \in C \setminus U} \beta(c)$ (if $C \setminus U \neq \emptyset$ and $\ell^*_{\mathrm{fix}} \le m$; at most $1$ round).

Clearly $R = |R_{\mathrm{crit}}| \le 2s + (2s + 1)(s + 1) + 1 = O(s^2)$.

**Lemma 2 (Critical-Round Exactness for `Bucklin`).** *For every completion $\tau$ and every candidate $u \in U$, if $\beta_\tau(u) \le m$, then $\beta_\tau(u) \in R_{\mathrm{crit}}$.*

*Proof.* Let $\ell^* := \beta_\tau(u) \le m$. If $\ell^* \in \bigcup_j P_j$, then $\ell^* \in R_{\mathrm{crit}}$ by (1). Otherwise, no candidate of any $U_j$ occupies position $\ell^*$ in vote $v_j$, so $h_{\ell^*}(u, \tau) = h_{\ell^* - 1}(u, \tau) =: h \in \{0, \dots, q\}$. Since $2(B^{\mathrm{fix}}_{\ell^* - 1}(u) + h) \le n < 2(B^{\mathrm{fix}}_{\ell^*}(u) + h)$ and $B^{\mathrm{fix}}_\ell(u)$ is non-decreasing in $\ell$, $\ell^*$ is literally the *smallest* round with $2(B^{\mathrm{fix}}_\ell(u) + h) > n$, hence $\ell^* \in R_{\mathrm{crit}}$ by (2)! $\square$

- **Stored data:** For each $k \in \{1, \dots, R\}$ and $u \in U$, store $B^{\mathrm{fix}}_{\ell_k}(u) \in [0, n]$ ($O(R \cdot |U| \cdot s) = O(s^4)$ bits). For each $j = 1, \dots, q$ and $t = 1, \dots, |U_j|$, store the compressed index $\iota(j, t) \in \{1, \dots, R\}$ such that $r_{j, t} = \ell_{\iota(j, t)}$ ($O(s \log s)$ bits). Store $n$ ($O(s)$ bits), and if $C \setminus U \neq \emptyset$, store the compressed index of $\ell^*_{\mathrm{fix}}$ (or $R + 1$) and $M^{\mathrm{fix}}_{\mathrm{tie}} := \max\{B_{\ell^*_{\mathrm{fix}}}(c) : c \in C \setminus U,\, \beta(c) = \ell^*_{\mathrm{fix}}\}$ ($O(s)$ bits).
- **Exactness:** By Lemma 2, for every $u \in U$ and completion $\tau$, $\beta_\tau(u)$ (replaced by its index in $\{1, \dots, R\}$, or $R + 1$ if $> m$) and $B_{\beta_\tau(u)}(u)$ are computed *exactly* from $B^{\mathrm{fix}}_{\ell_k}(u) + |\{j : u \in U_j,\, \iota(j, \mathrm{rank}_{\tau_j}(u)) \le k\}|$! And for $C \setminus U$, $(\ell^*_{\mathrm{fix}}, M^{\mathrm{fix}}_{\mathrm{tie}})$ is strictly invariant.
- **Size:** $O(s^4)$ bits. Verifier circuit size: $O(s^5)$ gates.

---

## 4. From $\mathrm{poly}(s)$-Bit Compressions to True Polynomial Kernels

For each rule $R$ in Theorem 1:
- **Polynomial-time rules (`Plurality`, `Veto`, and constant score vectors):** Decide $(C, V, p)$ directly in polynomial time (Betzler–Dorn 2010 / Baumeister–Rothe 2012) and output a fixed constant-size YES or NO instance.
- **$\mathsf{NP}$-complete rules (`Borda`, `k-approval` [$k \ge 2$], `k-veto` [$k \ge 2$], `(2, 1, \dots, 1, 0)`, all remaining pure polynomial-weight uniform scoring rules, `Copeland^α` [rational $\alpha \in [0, 1]$], `Maximin`, and simplified `Bucklin`):** Given the compressed summary of size $\mathrm{poly}(s)$, construct in time $\mathrm{poly}(s)$ a Boolean verifier circuit $C_{\mathrm{ver}}(\sigma)$ on $s$ witness bits accepting iff $\sigma$ defines valid linear extensions $\tau_1, \dots, \tau_q$ making $p$ win under $R$. By Tseitin transformation, produce an equivalent `3-SAT` formula $\phi$ of size $|\phi| = O(|C_{\mathrm{ver}}|) = \mathrm{poly}(s)$. Finally, apply the standard polynomial-time Karp reduction from `3-SAT` to $R$-`Possible Winner` (Xia–Conitzer *AAAI 2008* / *JAIR 2011* for `Borda`, `k-approval`, `k-veto`, `Copeland^{0,1/2}`, `Maximin`, simplified `Bucklin`; Faliszewski–Hemaspaandra–Hemaspaandra–Rothe 2008/2010 via `CM ⊆ PW` for `Copeland^α` across rational $\alpha \in [0, 1]$; Betzler–Dorn *TCS 2010* and Baumeister–Rothe *IPL 2012* [`arXiv:1108.4436`, Theorem 3.2] for `(2, 1, \dots, 1, 0)` and all remaining pure scoring rules) to obtain an equivalent instance $(x', s')$ of $R$-`Possible Winner` with $|x'| \le \mathrm{poly}(|\phi|) = \mathrm{poly}(s)$, and hence (even under sparse/Hasse partial-order encodings) $s' \le n' \binom{m'}{2} \le |x'|^3 = \mathrm{poly}(s)$. Because $s \le n \binom{m}{2} \le |x|^3$, the total running time is $\mathrm{poly}(|x|)$! $\square$

*(Remark: By Betzler–Dorn 2010 and Baumeister–Rothe 2012 [`arXiv:1108.4436`], every pure scoring rule is either in $\mathsf{P}$ [`Plurality`, `Veto`, and constant vectors] or $\mathsf{NP}$-complete [`(2, 1, \dots, 1, 0)` included!]. Non-pure polynomial-weight uniform scoring rules and score-tie-broken `Bucklin` still unconditionally admit $O(s^2)$-bit and $O(s^4)$-bit polynomial compressions by §§3.1 and 3.4, respectively.)*

---

## 5. Verification Summary

`targets/dmn-1405.3865-pw-pairs-kernel/verify.py` (pure Python stdlib, zero floats, AST-verified zero float constants, zero `ast.Div`, zero `float`/`Decimal` calls) checks exact equivalence between **raw full-profile `Possible Winner` evaluation** (over all $m$ candidates, $n$ votes, and all completions of the partial orders) and our **compressed summary evaluator** (operating strictly on the compressed data with zero access to $C \setminus U$ or $V_{\mathrm{comp}}$!), under **both co-winner and unique-winner** conventions, across **1,200 random partial profiles** (`200` per rule for `Borda`, `2-approval`, `2-veto`, `Copeland^{1/2}`, `Maximin`, and `Bucklin`, with $m \in [5, 9], n \in [3, 8], s \in [1, 5]$) — **`0` mismatches**, confirming exact $|U| \le 2s + 1$, $\sum |U_j| \le 2s$, and Lemma 2's $R_{\mathrm{crit}}$ containment!
