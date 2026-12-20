# Proof: Unweighted Borda Manipulation under Single-Peaked Elections is $\mathsf{NP}$-Complete for Every $t \ge 3$

## Target & Verdict

- **Target:** `targets/yang-guo-1304.3145-ubm-sp-t3`
- **Primary Source:** Yongjie Yang and Jiong Guo, *"Exact Algorithms for Weighted and Unweighted Borda Manipulation Problems"*, `arXiv:1304.3145v1` (*AAMAS 2013*, extended abstract, pp. 1327–1328; journal version *Theoretical Computer Science* **622** (2016), 79–89, `doi:10.1016/j.tcs.2016.02.003`).
- **Verbatim Open Problem (`bordamanipulations.tex` L100, *Conclusion and Future Work*):**
  > *"Furthermore, the complexity of UBM in the case of more than two manipulators under single-peaked elections remains open."*
- **Verdict:** **SETTLED ($\mathsf{NP}$-complete for every fixed $t \ge 3$, and consequently for arbitrary $t$).**

---

## Exact Problem Definition (`1304.3145v1`)

Following `introduction.tex` (L32–60) and `bordamanipulationSP.tex` (L9–48):

- A vote over a set of $M$ candidates $\mathcal{C} \cup \{p\}$ is a bijection $\pi_v : \mathcal{C} \cup \{p\} \to [M]$, contributing Borda score $SC_v(c) := \pi_v(c) - 1 \in \{0, 1, \dots, M - 1\}$ to each candidate $c$. For a voter set $\mathcal{V}$, $SC_{\mathcal{V}}(c) := \sum_{v \in \mathcal{V}} SC_v(c)$.
- Given a bijection (harmonious order) $\mathcal{L} : \mathcal{C} \cup \{p\} \to [M]$, a vote $\pi_v$ is *coincident* with $\mathcal{L}$ (equivalently, single-peaked with respect to $\mathcal{L}$) iff for all $c_1, c_2, c_3$ with $\mathcal{L}(c_1) < \mathcal{L}(c_2) < \mathcal{L}(c_3)$ or $\mathcal{L}(c_3) < \mathcal{L}(c_2) < \mathcal{L}(c_1)$, $\pi_v(c_3) > \pi_v(c_2)$ implies $\pi_v(c_2) > \pi_v(c_1)$. By Lemma `lem:consecutive` (Trick 1989), $\pi_v$ is coincident with $\mathcal{L}$ iff every top prefix $\{c : \pi_v(c) \ge j\}$ ($1 \le j \le M$) forms a contiguous interval in $\mathcal{L}$.
- **Unique-winner model (`introduction.tex` L37, L60; `bordamanipulationSP.tex` L172):** Ties are broken randomly, so $p$ wins the manipulated election iff $p$ is the **unique** candidate with the strictly highest total score:
  $$SC_{\mathcal{V} \cup \mathcal{V}'}(c) < SC_{\mathcal{V} \cup \mathcal{V}'}(p) \qquad \text{for all } c \in \mathcal{C}.$$
- **Problem `UBM-t-SP` (for a fixed integer $t \ge 1$):**
  - *Input:* A single-peaked election $(\mathcal{C} \cup \{p\}, \Pi_{\mathcal{V}}, \mathcal{V})$ in which $p$ is not the winner, together with a harmonious order $\mathcal{L}$ of $(\mathcal{C} \cup \{p\}, \Pi_{\mathcal{V}}, \mathcal{V})$ (and a set $\mathcal{V}'$ of $t$ manipulators).
  - *Question:* Can the $t$ manipulators cast single-peaked votes $\Pi_{\mathcal{V}'}$ coincident with $\mathcal{L}$ such that $p$ is the unique Borda winner of $(\mathcal{C} \cup \{p\}, \Pi_{\mathcal{V}} \uplus \Pi_{\mathcal{V}'}, \mathcal{V} \cup \mathcal{V}')$?
- **Problem `UBM-SP` (arbitrary $t$):** Same input, except $t = |\mathcal{V}'|$ is part of the input (specified in unary as a set $\mathcal{V}'$ of $t$ manipulators).

---

## Main Result

**Theorem 1.** *For every fixed integer $t \ge 3$, `UBM-t-SP` is $\mathsf{NP}$-complete. Consequently, `UBM-SP` (with an arbitrary number of manipulators) is $\mathsf{NP}$-complete (and $\mathsf{NP}$-hard already for $t = 3$, regardless of unary or binary encoding of $t$).*

*(Remark 1: Under the non-strict co-winner tie-breaking convention $SC_{\mathcal{V} \cup \mathcal{V}'}(c) \le SC_{\mathcal{V} \cup \mathcal{V}'}(p)$, the exact same proof applies verbatim by adding $+1$ to each non-manipulator score target $s_{l_i}, s_{r_j}$ in Lemma 4.)*

### Proof Architecture

The proof proceeds in five self-contained, elementary stages:
1. **$\mathsf{NP}$ membership** (§1).
2. **Tight Multiset-Tableau Equivalence (Lemmas 1–2):** Equivalence between feasible $t$-manipulator profiles and arranging a multiset $\mathcal{U}$ of $t a$ integers into a $t \times a$ matrix with non-decreasing rows and columns and prescribed column sums $\alpha_i$.
3. **Exact Single-Peaked Non-Manipulator Vote Realization & Sentinel Isolation (Lemmas 3–4):** An explicit 2-vote-per-unit single-peaked Borda score construction ($U_k + D_k$) plus 2 sentinels and 2 far-end dummies reducing any tight multiset-tableau instance directly to an exact `UBM-t-SP` instance.
4. **Polynomial-Range $B_3$-Sequence & Strictly-Increasing-Rows Block-Permutation Reduction (Lemmas 5–6):** An explicit $O(N^3)$-bounded $B_3$-sequence $F(r)$ (proved collision-free via Newton's identities over $\mathbb{F}_q$) locking every column $i$ to three prescribed blocks $r_1(i) < r_2(i) < r_3(i)$ while leaving every block's payload permutation completely free.
5. **Dual-Rail Layered Reduction from `Positive 1-in-3 SAT` & $t \ge 4$ Extension (Lemmas 7–8):** Four exact layer primitives (`create_var`, `swap_adjacent`, `join_first_two`, `combine_first_two`) compiling any `Positive 1-in-3 SAT` formula into a strictly-increasing-rows block-permutation instance with exact local conservation $\sum T_i = \sum_r \sum E_r$, followed by a $+3Q$ shift with $(t-3)a$ zeros extending $t = 3$ to every fixed $t \ge 3$.

---

## 1. Membership in $\mathsf{NP}$

For any fixed $t \ge 3$ (and for `UBM-SP` with unary manipulator set $\mathcal{V}'$ of size $t$), a certificate is a $t$-tuple of votes $\Pi_{\mathcal{V}'} = (\pi_1, \dots, \pi_t)$. Each $\pi_v$ has size $O(M)$ and can be checked in $O(M)$ time to be a bijection $\mathcal{C} \cup \{p\} \to [M]$ coincident with $\mathcal{L}$ (by checking, as candidates are scanned from rank $M$ down to $1$, that the active interval $[\ell, r]$ of $\mathcal{L}$-indices expands by exactly one adjacent index at every step, per Lemma `lem:consecutive`). Computing $SC_{\mathcal{V} \cup \mathcal{V}'}(c)$ for all $c \in \mathcal{C} \cup \{p\}$ and checking $SC_{\mathcal{V} \cup \mathcal{V}'}(c) < SC_{\mathcal{V} \cup \mathcal{V}'}(p)$ for every $c \in \mathcal{C}$ takes $O((|\mathcal{V}| + t) M)$ time. Thus `UBM-t-SP` (for every fixed $t \ge 3$) and `UBM-SP` lie in $\mathsf{NP}$.

---

## 2. Exact Tight Multiset-Tableau Characterization

Let $(\mathcal{C} \cup \{p\}, \Pi_{\mathcal{V}}, \mathcal{V})$ be a single-peaked election with harmonious order $\mathcal{L}$ ordering $\mathcal{C} \cup \{p\}$ as
$$l_{a'} \;\rhd\; l_{a'-1} \;\rhd\; \dots \;\rhd\; l_1 \;\rhd\; p \;\rhd\; r_1 \;\rhd\; r_2 \;\rhd\; \dots \;\rhd\; r_{b'},$$
so $M = a' + b' + 1$, $\mathcal{C}_L = \{l_1, \dots, l_{a'}\}$, and $\mathcal{C}_R = \{r_1, \dots, r_{b'}\}$.

**Lemma 1 (Rank-Offset Characterization).** *An instance of `UBM-t-SP` with axis as above is a YES-instance if and only if there exists a matrix $y \in \{0, 1, \dots, b'\}^{t \times a'}$ such that:*
1. *(Row monotonicity)* $0 \le y_{v, 1} \le y_{v, 2} \le \dots \le y_{v, a'} \le b'$ *for all $v \in [t]$;*
2. *(Left-candidate bounds)* $\sum_{v=1}^t y_{v, i} \ge \alpha'_i := SC_{\mathcal{V}}(l_i) - SC_{\mathcal{V}}(p) - t i + 1$ *for all $i \in [a']$;*
3. *(Right-candidate bounds)* $\#\{(v, i) \in [t] \times [a'] : y_{v, i} \ge j\} \le \gamma'_j := SC_{\mathcal{V}}(p) - SC_{\mathcal{V}}(r_j) + t(a' + j) - 1$ *for all $j \in [b']$.*

*Proof.* By Lemma `lem:ob2` of Yang & Guo (`bordamanipulationSP.tex` L79–105), every YES-instance admits a winning profile $\Pi_{\mathcal{V}'}$ in which every manipulator $v \in [t]$ places $p$ at position $M$ (contributing score $M - 1 = a' + b'$ to $p$). By Observation `obs:cons` (L136–138), a vote $\pi_v$ with peak $p$ is coincident with $\mathcal{L}$ iff $\pi_v(l_1) > \dots > \pi_v(l_{a'})$ and $\pi_v(r_1) > \dots > \pi_v(r_{b'})$. Such votes are in exact bijection with non-decreasing sequences $0 \le y_{v, 1} \le \dots \le y_{v, a'} \le b'$ via
$$y_{v, i} := \#\{j \in [b'] : \pi_v(r_j) > \pi_v(l_i)\}.$$
In vote $\pi_v$:
- The candidates strictly preferred to $l_i$ are $p$, $l_1, \dots, l_{i-1}$, and the $y_{v, i}$ right candidates $r_1, \dots, r_{y_{v, i}}$ (total $i + y_{v, i}$ candidates). Hence $\pi_v(l_i) = (a' + b' + 1) - (i + y_{v, i})$ and $SC_v(l_i) = \pi_v(l_i) - 1 = a' + b' - i - y_{v, i}$. Summing over $v \in [t]$, the strict winning condition $SC_{\mathcal{V}}(l_i) + \sum_{v=1}^t SC_v(l_i) \le SC_{\mathcal{V}}(p) + t(a' + b') - 1$ simplifies to
  $$SC_{\mathcal{V}}(l_i) + t(a' + b' - i) - \sum_{v=1}^t y_{v, i} \le SC_{\mathcal{V}}(p) + t(a' + b') - 1 \iff \sum_{v=1}^t y_{v, i} \ge SC_{\mathcal{V}}(l_i) - SC_{\mathcal{V}}(p) - t i + 1 = \alpha'_i.$$
- Because $r_1, \dots, r_{b'}$ appear in decreasing order of $\pi_v$, we have $\pi_v(r_j) > \pi_v(l_i) \iff y_{v, i} \ge j$. Thus the candidates strictly preferred to $r_j$ are $p$, $r_1, \dots, r_{j-1}$, and the $a' - \#\{i \in [a'] : y_{v, i} \ge j\}$ left candidates placed above $r_j$. Hence
  $$SC_v(r_j) = (a' + b') - \bigl(j + a' - \#\{i \in [a'] : y_{v, i} \ge j\}\bigr) = b' - j + \#\{i \in [a'] : y_{v, i} \ge j\}.$$
  Summing over $v \in [t]$, the strict winning condition $SC_{\mathcal{V}}(r_j) + \sum_{v=1}^t SC_v(r_j) \le SC_{\mathcal{V}}(p) + t(a' + b') - 1$ simplifies to
  $$SC_{\mathcal{V}}(r_j) + t(b' - j) + \#\{(v, i) : y_{v, i} \ge j\} \le SC_{\mathcal{V}}(p) + t(a' + b') - 1 \iff \#\{(v, i) : y_{v, i} \ge j\} \le \gamma'_j.$$
Since the correspondence between peak-$p$ single-peaked profiles and row-monotone matrices $y \in \{0, \dots, b'\}^{t \times a'}$ is a bijection, the lemma follows. $\square$

**Lemma 2 (Tight Multiset-Tableau Equivalence).** *Let $a \ge 1$, $b \ge 2$, $t \ge 1$, let $\mathcal{U}$ be a multiset of $t a$ integers in $\{0, 1, \dots, b - 1\}$, and let $\alpha = (\alpha_1, \dots, \alpha_a) \in \mathbb{Z}_{\ge 0}^a$ satisfy the exact-sum condition*
$$\sum_{i=1}^a \alpha_i = \sum_{u \in \mathcal{U}} u.$$
*Define $\gamma_j := \#\{u \in \mathcal{U} : u \ge j\}$ for $j \in [b - 1]$. Then there exists $y \in \{0, \dots, b - 1\}^{t \times a}$ with non-decreasing rows ($y_{v, 1} \le \dots \le y_{v, a}$), column sums $\sum_{v=1}^t y_{v, i} \ge \alpha_i$ ($\forall i \in [a]$), and threshold counts $\#\{(v, i) : y_{v, i} \ge j\} \le \gamma_j$ ($\forall j \in [b - 1]$) **if and only if** there exists a $t \times a$ matrix $M$ whose entry multiset is $\mathcal{U}$, whose rows and columns are both non-decreasing ($M_{v, 1} \le \dots \le M_{v, a}$ and $M_{1, i} \le \dots \le M_{t, i}$), and whose column sums satisfy $\sum_{v=1}^t M_{v, i} = \alpha_i$ for every $i \in [a]$.*

*Proof.* ($\Leftarrow$) Immediate by taking $y = M$: since the entry multiset of $M$ is $\mathcal{U}$, $\#\{(v, i) : M_{v, i} \ge j\} = \#\{u \in \mathcal{U} : u \ge j\} = \gamma_j$ for every $j \in [b - 1]$.

($\Rightarrow$) Let $y \in \{0, \dots, b - 1\}^{t \times a}$ satisfy the three conditions. Because every $y_{v, i} \in \{0, \dots, b - 1\}$ satisfies $y_{v, i} = \sum_{j=1}^{b-1} \mathbf{1}[y_{v, i} \ge j]$, we have
$$\sum_{i=1}^a \alpha_i \;\le\; \sum_{i=1}^a \sum_{v=1}^t y_{v, i} \;=\; \sum_{j=1}^{b-1} \#\{(v, i) : y_{v, i} \ge j\} \;\le\; \sum_{j=1}^{b-1} \gamma_j \;=\; \sum_{u \in \mathcal{U}} u \;=\; \sum_{i=1}^a \alpha_i.$$
Every inequality in this chain must hold with equality:
- $\sum_{v=1}^t y_{v, i} = \alpha_i$ for every $i \in [a]$; and
- $\#\{(v, i) : y_{v, i} \ge j\} = \gamma_j = \#\{u \in \mathcal{U} : u \ge j\}$ for every $j \in [b - 1]$, so the multiplicity of each value $r \in \{0, \dots, b - 1\}$ in $y$ equals its multiplicity in $\mathcal{U}$ (as $\#\{x = r\} = \#\{x \ge r\} - \#\{x \ge r + 1\}$ with $\#\{x \ge 0\} = t a$ and $\#\{x \ge b\} = 0$). Hence the entry multiset of $y$ is $\mathcal{U}$.

Now form $M$ by sorting each column $i \in [a]$ of $y$ in non-decreasing order: $M_{1, i} \le M_{2, i} \le \dots \le M_{t, i}$. This preserves the entry multiset $\mathcal{U}$ and all column sums $\alpha_i$. To verify row monotonicity, fix $k \in [t]$ and $i \in [a - 1]$. By definition of the $k$-th smallest element $M_{k, i}$ of column $i$, at least $t - k + 1$ row indices $v \in [t]$ satisfy $y_{v, i} \ge M_{k, i}$. For each such $v$, row monotonicity of $y$ gives $y_{v, i + 1} \ge y_{v, i} \ge M_{k, i}$. Thus column $i + 1$ contains at least $t - k + 1$ entries $\ge M_{k, i}$, so its $k$-th smallest entry satisfies $M_{k, i + 1} \ge M_{k, i}$. $\square$

---

## 3. Single-Peaked Non-Manipulator Vote Realization & Sentinel Isolation

**Lemma 3 (Exact Single-Peaked Borda Realization).** *Let $c_0 \rhd c_1 \rhd \dots \rhd c_{M-1}$ be a harmonious axis of $M \ge 4$ candidates. Given any vector $(s_1, \dots, s_{M-2}) \in \mathbb{Z}_{\ge 0}^{M-2}$ with $S := \sum_{k=1}^{M-2} s_k > 0$, there is an explicit multiset $\Pi_{\mathcal{V}}$ of $2 S$ single-peaked votes coincident with $\rhd$ (constructible in $O(S M)$ time) such that:*
$$SC_{\mathcal{V}}(c_r) = M S + s_r \quad (\forall r \in \{1, \dots, M - 2\}), \qquad SC_{\mathcal{V}}(c_0) \le (M - 2) S, \qquad SC_{\mathcal{V}}(c_{M-1}) \le (M - 2) S.$$

*Proof.* For each $k \in \{1, \dots, M - 2\}$, define two linear orders (written from highest score $M - 1$ down to lowest score $0$):
$$U_k := (c_1, c_2, \dots, c_k, \; c_0, \; c_{k+1}, c_{k+2}, \dots, c_{M-1}),$$
$$D_k := (c_{M-2}, c_{M-3}, \dots, c_k, \; c_{M-1}, \; c_{k-1}, c_{k-2}, \dots, c_0).$$
Both votes are single-peaked with respect to $\rhd$ by Lemma `lem:consecutive`:
- In $U_k$, the top $j$ candidates form the contiguous interval $\{c_1, \dots, c_j\}$ for $1 \le j \le k$, and $\{c_0, c_1, \dots, c_{j-1}\}$ for $k + 1 \le j \le M$.
- In $D_k$, the top $j$ candidates form the contiguous interval $\{c_{M-1-j}, \dots, c_{M-2}\}$ for $1 \le j \le M - 1 - k$, and $\{c_{M-j}, \dots, c_{M-1}\}$ for $M - k \le j \le M$.

The Borda scores contributed by $U_k$ and $D_k$ are:
- $SC_{U_k}(c_r) = M - r$ for $1 \le r \le k$, $\; SC_{U_k}(c_0) = M - 1 - k$, $\; SC_{U_k}(c_r) = M - 1 - r$ for $k + 1 \le r \le M - 1$ (in particular $SC_{U_k}(c_{M-1}) = 0$).
- $SC_{D_k}(c_r) = r + 1$ for $k \le r \le M - 2$, $\; SC_{D_k}(c_{M-1}) = k$, $\; SC_{D_k}(c_r) = r$ for $0 \le r \le k - 1$ (in particular $SC_{D_k}(c_0) = 0$).

Summing $SC_{U_k}(c_r) + SC_{D_k}(c_r)$ gives:
$$SC_{U_k}(c_r) + SC_{D_k}(c_r) = \begin{cases} M - 1 - k & \text{if } r = 0, \\ (M - r) + r = M & \text{if } 1 \le r \le k - 1, \\ (M - k) + (k + 1) = M + 1 & \text{if } r = k, \\ (M - 1 - r) + (r + 1) = M & \text{if } k + 1 \le r \le M - 2, \\ k & \text{if } r = M - 1. \end{cases}$$
Since $1 \le k \le M - 2$, both endpoints satisfy $M - 1 - k \le M - 2$ and $k \le M - 2$. Forming $\Pi_{\mathcal{V}}$ by including $s_k$ copies of $\{U_k, D_k\}$ for each $k \in \{1, \dots, M - 2\}$ gives $|\mathcal{V}| = 2 S$ votes with $SC_{\mathcal{V}}(c_r) = M S + s_r$ for every $r \in \{1, \dots, M - 2\}$, and $SC_{\mathcal{V}}(c_0), SC_{\mathcal{V}}(c_{M-1}) \le (M - 2) S$. $\square$

**Lemma 4 (Sentinel Isolation: Tight Multiset-Tableau $\le_p$ `UBM-t-SP`).** *Let $(a, b - 1, t, \alpha, \mathcal{U})$ be any tight multiset-tableau instance with $a \ge 1$, $b \ge 2$, $t \ge 3$, $\mathcal{U} \subset \{0, \dots, b - 1\}$ ($|\mathcal{U}| = t a$), $\alpha \in \mathbb{Z}_{\ge 0}^a$, and $\sum_{i=1}^a \alpha_i = \sum_{u \in \mathcal{U}} u$. Then in time polynomial in $(a + b + t)$, we can construct an instance $(\mathcal{C} \cup \{p\}, \Pi_{\mathcal{V}}, \mathcal{V}, \mathcal{L}, t)$ of `UBM-t-SP` with $M = a + b + 4$ candidates and $|\mathcal{V}| \le 2 t M (a + b + 2)$ single-peaked votes (in which $p$ is not initially the winner) that is a YES-instance iff $(\alpha, \mathcal{U})$ admits a sorted $t \times a$ matrix $M_{\mathrm{tab}}$ as in Lemma 2.*

*Proof.* Set $a' := a + 2$, $b' := b + 1$, $M := a' + b' + 1 = a + b + 4 \ge 7$, and define the harmonious axis $\mathcal{L}$ by:
$$d_L (= l_{a+2}) \;\rhd\; l_{a+1} \;\rhd\; l_a \;\rhd\; \dots \;\rhd\; l_1 \;\rhd\; p \;\rhd\; r_1 \;\rhd\; \dots \;\rhd\; r_{b-1} \;\rhd\; r_b \;\rhd\; d_R (= r_{b+1}),$$
where $c_0 = d_L$ and $c_{M-1} = d_R$ are the two far-end dummies, $l_{a+1}$ is the left sentinel, and $r_b$ is the right sentinel. Let $\gamma_j := \#\{u \in \mathcal{U} : u \ge j\} \in \{0, \dots, t a\}$ for $j \in [b - 1]$. For the $M - 2$ interior candidates, assign non-negative integers:
- $s_p := 0$,
- $s_{l_i} := \alpha_i + t i - 1$ for $i \in [a]$ (note $s_{l_i} \ge t - 1 \ge 2$),
- $s_{l_{a+1}} := t b' + t(a + 1) - 1 = t(a + b + 2) - 1 \ge 2$,
- $s_{r_j} := t(a' + j) - 1 - (\gamma_j + 2 t) = t(a + j) - \gamma_j - 1$ for $j \in [b - 1]$ (since $\gamma_j \le t a$, $s_{r_j} \ge t j - 1 \ge 2$),
- $s_{r_b} := t(a' + b) - 1 - 2 t = t(a + b) - 1 \ge 2$.

Clearly $0 < S := \sum_{c \notin \{d_L, d_R\}} s_c \le M \cdot t(a + b + 2)$: observe that if $\alpha_i > t(b - 1)$ for any $i \in [a]$, then $(\alpha, \mathcal{U})$ is trivially a NO-instance (since every entry of $\mathcal{U}$ is $\le b - 1$, so no column can sum above $t(b - 1)$) and we may output a fixed constant-size NO-instance of `UBM-t-SP`; otherwise $\alpha_i \le t(b - 1)$ for all $i \in [a]$, giving $s_{l_i} \le t(a + b - 1) - 1 < t(a + b + 2)$ and hence $s_c < t(a + b + 2)$ for every interior candidate $c$. Apply Lemma 3 to obtain $\Pi_{\mathcal{V}}$ of $2 S \le 2 t M (a + b + 2)$ single-peaked votes. Then:
- $SC_{\mathcal{V}}(p) = M S$, while $SC_{\mathcal{V}}(l_{a+1}) = M S + s_{l_{a+1}} > M S$, so $p$ is not initially the winner.
- By Lemma 1, the induced parameters $\alpha'_i = SC_{\mathcal{V}}(l_i) - SC_{\mathcal{V}}(p) - t i + 1$ and $\gamma'_j = SC_{\mathcal{V}}(p) - SC_{\mathcal{V}}(r_j) + t(a' + j) - 1$ are:
  - $\alpha'_i = \alpha_i$ for $i \in [a]$, and $\alpha'_{a+1} = t b'$;
  - $\gamma'_j = \gamma_j + 2 t$ for $j \in [b - 1]$, and $\gamma'_b = 2 t$;
  - For $d_L = l_{a+2}$: $SC_{\mathcal{V}}(d_L) \le (M - 2) S < M S = SC_{\mathcal{V}}(p)$, so $\alpha'_{a+2} < 1 - t(a + 2) < 0$;
  - For $d_R = r_{b+1}$: $SC_{\mathcal{V}}(d_R) \le (M - 2) S < M S = SC_{\mathcal{V}}(p)$, so $\gamma'_{b+1} > t(a' + b') - 1 > 2 t$.

**Equivalence:**
- ($\Rightarrow$, Completeness) Given a sorted $t \times a$ matrix $M_{\mathrm{tab}} \in \{0, \dots, b - 1\}^{t \times a}$ for $(\alpha, \mathcal{U})$, define $y \in \{0, \dots, b'\}^{t \times a'}$ by $y_{v, i} := (M_{\mathrm{tab}})_{v, i} \le b - 1$ for $i \in [a]$ and $y_{v, a+1} = y_{v, a+2} := b'$ for all $v \in [t]$. Then every row $v$ is non-decreasing ($0 \le y_{v, 1} \le \dots \le y_{v, a} \le b - 1 < b' = y_{v, a+1} = y_{v, a+2}$). For row sums: $\sum_v y_{v, i} = \alpha_i = \alpha'_i$ ($i \in [a]$), $\sum_v y_{v, a+1} = t b' = \alpha'_{a+1}$, and $\sum_v y_{v, a+2} = t b' > 0 > \alpha'_{a+2}$. For threshold counts: for $j \in [b - 1]$, $\#\{(v, i) \in [t] \times [a'] : y_{v, i} \ge j\} = \gamma_j + 2 t = \gamma'_j$; for $j = b$, the count is $2 t = \gamma'_b$; for $j = b' = b + 1$, the count is $2 t < \gamma'_{b+1}$. By Lemma 1, the `UBM-t-SP` instance is YES.
- ($\Leftarrow$, Soundness) Conversely, let $y \in \{0, \dots, b'\}^{t \times a'}$ satisfy Lemma 1. Row $a + 1$ satisfies $\sum_{v=1}^t y_{v, a+1} \ge \alpha'_{a+1} = t b'$; since every entry is $\le b'$, this forces $y_{v, a+1} = b'$ for all $v \in [t]$. By row monotonicity, $y_{v, a+2} \ge y_{v, a+1} = b'$, forcing $y_{v, a+2} = b'$ for all $v \in [t]$. Hence rows $a + 1$ and $a + 2$ already contribute $2 t$ entries $\ge b$. Since column $b$ has upper bound $\#\{(v, i) \in [t] \times [a'] : y_{v, i} \ge b\} \le \gamma'_b = 2 t$, no entry in $[t] \times [a]$ can be $\ge b$, so $y_{v, i} \in \{0, \dots, b - 1\}$ for all $v \in [t], i \in [a]$. Restricting $y$ to $[t] \times [a]$ preserves row monotonicity, preserves $\sum_{v=1}^t y_{v, i} \ge \alpha_i$ for $i \in [a]$, and yields $\#\{(v, i) \in [t] \times [a] : y_{v, i} \ge j\} = \#\{(v, i) \in [t] \times [a'] : y_{v, i} \ge j\} - 2 t \le \gamma'_j - 2 t = \gamma_j$ for every $j \in [b - 1]$. By Lemma 2, $(\alpha, \mathcal{U})$ admits a sorted $t \times a$ matrix $M_{\mathrm{tab}}$. $\square$

---

## 4. Explicit $B_3$-Sequence & Strictly-Increasing-Rows Block-Permutation Reduction

**Lemma 5 (Polynomial-Range $B_3$-Sequence).** *For any integer $N \ge 1$, let $q$ be the smallest prime strictly greater than $\max(N, 3)$ (so $5 \le q \le 2 \max(N, 3)$ by Bertrand's postulate), set $B_0 := 3 q$, and define*
$$F(r) := r B_0^2 + (r^2 \bmod q) B_0 + (r^3 \bmod q) \qquad \text{for } r \in \{1, 2, \dots, N\},$$
*where $x \bmod q \in \{0, 1, \dots, q - 1\}$ is the least non-negative residue of $x$ modulo $q$. Then:*
1. $F$ *is strictly increasing: $1 \le F(1) < F(2) < \dots < F(N) < (N + 1) B_0^2 = O(N^3)$.*
2. *(Unique 3-sum property)* *For all $x, y, z, x', y', z' \in \{1, \dots, N\}$,*
   $$F(x) + F(y) + F(z) = F(x') + F(y') + F(z') \iff \{x, y, z\} = \{x', y', z'\} \text{ as multisets.}$$

*Proof.* (1) For every $r \in [N]$, the lower two terms satisfy
$$0 \le (r^2 \bmod q) B_0 + (r^3 \bmod q) \le (q - 1)(3q) + (q - 1) = 3q^2 - 2q - 1 < 9q^2 = B_0^2.$$
Hence for every $r \in [N - 1]$, $F(r + 1) - F(r) > B_0^2 - B_0^2 = 0$, so $F(1) < F(2) < \dots < F(N)$, and $F(N) < N B_0^2 + B_0^2 = (N + 1) B_0^2$.

(2) ($\Leftarrow$) is trivial. For ($\Rightarrow$), suppose $F(x) + F(y) + F(z) = F(x') + F(y') + F(z')$. Write each side in base $B_0 = 3 q$:
- Units digit: $0 \le (x^3 \bmod q) + (y^3 \bmod q) + (z^3 \bmod q) \le 3(q - 1) < B_0$ (no carry!).
- $B_0$-digit: $0 \le (x^2 \bmod q) + (y^2 \bmod q) + (z^2 \bmod q) \le 3(q - 1) < B_0$ (no carry!).
- $B_0^2$-part: $x + y + z$.

By uniqueness of base-$B_0$ digits (for the units and $B_0$ positions, and quotient by $B_0^2$ for the top part), we obtain exact equalities of the three power sums in the finite field $\mathbb{F}_q$:
$$p_1 := x + y + z \equiv x' + y' + z' \pmod q,$$
$$p_2 := x^2 + y^2 + z^2 \equiv (x')^2 + (y')^2 + (z')^2 \pmod q,$$
$$p_3 := x^3 + y^3 + z^3 \equiv (x')^3 + (y')^3 + (z')^3 \pmod q.$$
Because $q \ge 5$ is prime, $2$ and $3$ (and hence $6$) are invertible in $\mathbb{F}_q$. By Newton's identities in $\mathbb{F}_q$, the elementary symmetric polynomials of $(x, y, z)$ in $\mathbb{F}_q$ are uniquely determined by $(p_1, p_2, p_3)$:
$$e_1 = p_1, \qquad e_2 = 2^{-1}(p_1^2 - p_2), \qquad e_3 = 6^{-1}(p_1^3 - 3 p_1 p_2 + 2 p_3).$$
Thus $(T - x)(T - y)(T - z) = T^3 - e_1 T^2 + e_2 T - e_3 = (T - x')(T - y')(T - z')$ in the unique factorization domain $\mathbb{F}_q[T]$. Therefore $\{x \bmod q, y \bmod q, z \bmod q\} = \{x' \bmod q, y' \bmod q, z' \bmod q\}$ as multisets in $\mathbb{F}_q$. Since $1 \le x, y, z, x', y', z' \le N < q$, the map $r \mapsto r \bmod q$ is injective on $\{1, \dots, N\}$, yielding $\{x, y, z\} = \{x', y', z'\}$ as multisets in $\mathbb{Z}$. $\square$

---

**Definition (Strictly-Increasing-Rows Block-Permutation System, `SIR-BPS`).**
An instance of `SIR-BPS` consists of integers $a \ge 1$, $N \ge 3$, three functions $r_1, r_2, r_3 : [a] \to [N]$, a target $T_i \in \{0, 1, \dots, 6\}$ for each column $i \in [a]$, and a payload multiset $E_r \subset \{0, 1, 2\}$ for each block $r \in [N]$, satisfying:
- **(I1) Strict row increase:** $r_v(1) < r_v(2) < \dots < r_v(a)$ for each $v \in \{1, 2, 3\}$;
- **(I2) Strict column increase:** $1 \le r_1(i) < r_2(i) < r_3(i) \le N$ for each $i \in [a]$;
- **(I3) Multiplicity match:** For every $r \in [N]$, $|E_r| = m_r := |\{(v, i) \in \{1, 2, 3\} \times [a] : r_v(i) = r\}|$ (note (I1) implies $m_r \le 3$ and all occurrences of $r$ lie in distinct rows $v$);
- **(I4) Exact conservation:** $\sum_{i=1}^a T_i = \sum_{r=1}^N \sum_{e \in E_r} e$.

A *solution* is a collection of assignments $e : \{1, 2, 3\} \times [a] \to \{0, 1, 2\}$ such that:
1. For every block $r \in [N]$, the multiset $\{e(v, i) : r_v(i) = r\}$ equals $E_r$; and
2. For every column $i \in [a]$, $e(1, i) + e(2, i) + e(3, i) = T_i$.

**Lemma 6 (`SIR-BPS` $\le_p$ Tight Multiset-Tableau for $t = 3$).** *Given any `SIR-BPS` instance $(a, N, r_1, r_2, r_3, (E_r), (T_i))$, let $F(1) < \dots < F(N)$ be the $B_3$-sequence of Lemma 5, set $b - 1 := 10 F(N) + 2 = O(N^3)$, and define*
$$\mathcal{U}_3 := \{10 F(r) + e : r \in [N], \; e \in E_r\}, \qquad \alpha^{(3)}_i := 10\bigl(F(r_1(i)) + F(r_2(i)) + F(r_3(i))\bigr) + T_i \;\; (i \in [a]).$$
*Then $|\mathcal{U}_3| = 3 a$, $\sum_{i=1}^a \alpha^{(3)}_i = \sum_{u \in \mathcal{U}_3} u$, and the `SIR-BPS` instance has a solution if and only if $(\alpha^{(3)}, \mathcal{U}_3)$ admits a sorted $3 \times a$ matrix $M$ as in Lemma 2.*

*Proof.* By (I3), $|\mathcal{U}_3| = \sum_{r=1}^N m_r = 3 a$. By (I3) and (I4),
$$\sum_{u \in \mathcal{U}_3} u = 10 \sum_{r=1}^N m_r F(r) + \sum_{r=1}^N \sum_{e \in E_r} e = 10 \sum_{i=1}^a \sum_{v=1}^3 F(r_v(i)) + \sum_{i=1}^a T_i = \sum_{i=1}^a \alpha^{(3)}_i.$$

($\Rightarrow$) Given a `SIR-BPS` solution $e(v, i)$, define $M_{v, i} := 10 F(r_v(i)) + e(v, i)$. The entry multiset of $M$ is $\mathcal{U}_3$ by condition (1), and column $i$ sums to $\alpha^{(3)}_i$ by condition (2). For any $v \in \{1, 2, 3\}$ and $i \in [a - 1]$, (I1) and Lemma 5(1) give $F(r_v(i)) + 1 \le F(r_v(i + 1))$, whence
$$M_{v, i} \le 10 F(r_v(i)) + 2 < 10\bigl(F(r_v(i)) + 1\bigr) \le 10 F(r_v(i + 1)) \le M_{v, i + 1}.$$
Identically, (I2) gives $M_{1, i} < M_{2, i} < M_{3, i}$ for every $i \in [a]$. Thus $M$ is a valid sorted $3 \times a$ matrix.

($\Leftarrow$) Conversely, let $M$ be any sorted $3 \times a$ matrix with entry multiset $\mathcal{U}_3$ and column sums $\alpha^{(3)}_i$. Every entry of $\mathcal{U}_3$ is uniquely written as $10 F(r) + e$ with $r \in [N]$ and $e \in \{0, 1, 2\}$ (since $e = u \bmod 10$ and $F$ is strictly increasing). Write $M_{v, i} = 10 F(q_v(i)) + e(v, i)$ with $q_v(i) \in [N]$ and $e(v, i) \in \{0, 1, 2\}$. For each column $i \in [a]$,
$$10\bigl(F(q_1(i)) + F(q_2(i)) + F(q_3(i))\bigr) + \bigl(e(1, i) + e(2, i) + e(3, i)\bigr) = 10\bigl(F(r_1(i)) + F(r_2(i)) + F(r_3(i))\bigr) + T_i.$$
Because $0 \le e(1, i) + e(2, i) + e(3, i) \le 6 < 10$ and $0 \le T_i \le 6 < 10$, taking remainders and quotients by $10$ yields BOTH:
$$e(1, i) + e(2, i) + e(3, i) = T_i \qquad \text{and} \qquad F(q_1(i)) + F(q_2(i)) + F(q_3(i)) = F(r_1(i)) + F(r_2(i)) + F(r_3(i)).$$
By Lemma 5(2), $\{q_1(i), q_2(i), q_3(i)\} = \{r_1(i), r_2(i), r_3(i)\}$ as multisets. Since $M_{1, i} \le M_{2, i} \le M_{3, i}$ and $F$ is strictly increasing with $10 F(r) + 2 < 10 F(r + 1)$, we have $q_1(i) \le q_2(i) \le q_3(i)$; together with $r_1(i) < r_2(i) < r_3(i)$ by (I2), this forces $q_v(i) = r_v(i)$ for all $v \in \{1, 2, 3\}$ and all $i \in [a]$. Because the entry multiset of $M$ is $\mathcal{U}_3$, the multiset $\{e(v, i) : r_v(i) = r\}$ equals $E_r$ for every $r \in [N]$, giving a valid `SIR-BPS` solution. $\square$

---

## 5. Reduction from `Positive 1-in-3 SAT` to `SIR-BPS`

Recall that **`Positive 1-in-3 SAT`** (Schaefer 1978, Lemma 3.5) is $\mathsf{NP}$-complete: given $n$ Boolean variables $x_0, \dots, x_{n-1}$ and $m \ge 1$ clauses $C_c = (u_c, v_c, w_c)$ (each consisting of 3 distinct variables), decide whether there exists $x \in \{0, 1\}^n$ such that $x_{u_c} + x_{v_c} + x_{w_c} = 1$ for every $c \in [m]$. Removing unused variables in linear time, we assume every variable $v \in \{0, \dots, n - 1\}$ appears with degree $d_v \ge 1$ (so $\sum_{v=0}^{n-1} d_v = 3 m$ and $n \le 3 m$).

**Lemma 7 (`Positive 1-in-3 SAT` $\le_p$ `SIR-BPS`).** *Given any `Positive 1-in-3 SAT` instance $\varphi$ with $m \ge 1$ clauses, we can construct in polynomial time an equivalent `SIR-BPS` instance with $a = O(m^3)$ columns and $N = O(m^3)$ blocks.*

*Proof.* We construct the `SIR-BPS` instance sequentially in *layers*, allocating integer block IDs $1, 2, \dots, N$ strictly in order of creation and appending columns $(r_1, r_2, r_3, T)$ layer by layer.

### Layer Interface & Wire Value Invariants

Every *dead block* has multiset $\{0\}$ and appears in exactly one column. Every *wire block* $B$ has multiset $\{0, 1\}$ and appears in exactly two columns: a **creation column** (in Row 2 or Row 3), receiving edge value $e_{\mathrm{in}}(B) \in \{0, 1\}$, and a **consumption column** in the next layer (in Row 1, except for the special second wire of `join_first_two` / `combine_first_two` which is consumed in Row 2 after being created in Row 3), emitting edge value $e_{\mathrm{out}}(B) \in \{0, 1\}$. Since $\{e_{\mathrm{in}}(B), e_{\mathrm{out}}(B)\} = \{0, 1\}$, we always have $e_{\mathrm{in}}(B) = 1 - e_{\mathrm{out}}(B)$. We define the **carried Boolean value** of wire $B$ to be
$$\mathrm{val}(B) := e_{\mathrm{out}}(B) \in \{0, 1\} \qquad \text{(so } e_{\mathrm{in}}(B) = 1 - \mathrm{val}(B)\text{)}.$$

Between consecutive macro-operations, we maintain an ordered list of $K$ active wires $W = (w_0, w_1, \dots, w_{K-1})$ with block IDs $B_0 < B_1 < \dots < B_{K-1}$ satisfying the **Interface Invariant**:
- **(L1)** Every column appended so far satisfies (I1) and (I2), with $r_1^* < B_0 < B_1 < \dots < B_{K-1} \le B_{\max}$, where $(r_1^*, r_2^*, r_3^*, T^*)$ is the last column appended so far (vacuous when no columns exist yet) and $B_{\max}$ is the largest block ID allocated so far.
- **(L2)** Every active wire block $B_s$ ($0 \le s < K$) has appeared in **exactly one** column so far, in Row 2 or Row 3 (never Row 1), and has multiset $\{0, 1\}$.
- **(L3)** Every non-active block $r \le B_{\max}$ has already appeared in its exact multiset count $|E_r|$ of columns, all in distinct rows.

Observe the **Propagation Rule**: if a column $(B_{\mathrm{old}}, B_{\mathrm{new}}, D, T = 1)$ (or $(B_{\mathrm{old}}, D, B_{\mathrm{new}}, T = 1)$) connects an incoming wire $B_{\mathrm{old}}$, a fresh wire $B_{\mathrm{new}}$ ($\{0, 1\}$), and a dead block $D$ ($\{0\}$), its column equation is
$$\mathrm{val}(B_{\mathrm{old}}) + \bigl(1 - \mathrm{val}(B_{\mathrm{new}})\bigr) + 0 = 1 \iff \mathrm{val}(B_{\mathrm{new}}) = \mathrm{val}(B_{\mathrm{old}}).$$

We now specify four macro-operations and verify (I1), (I2), (L1)–(L3), and exact Boolean semantics for each:

#### Operation 1: `create_var` (appends 4 new wires $(x, x, \neg x, \neg x)$ at the right end of $W$)
Uses two layers:
- **Layer A ($K + 1$ columns):**
  1. Allocate a fresh dead block $D_{\mathrm{var}}$ ($\{0\}$). (Note $B_{\max} < D_{\mathrm{var}}$.)
  2. For $s = 0, \dots, K - 1$ in order: allocate fresh $B'_s$ ($\{0, 1\}$) then dead $D_s$ ($\{0\}$), and append column $(B_s, B'_s, D_s, T = 1)$.
  3. Allocate fresh blocks $V_+$ ($\{0, 2\}$) then $V_-$ ($\{0, 2\}$), and append column $(D_{\mathrm{var}}, V_+, V_-, T = 2)$.
- **Layer B ($K + 2$ columns):**
  1. For $s = 0, \dots, K - 1$ in order: allocate fresh $B''_s$ ($\{0, 1\}$) then dead $D'_s$ ($\{0\}$), and append column $(B'_s, B''_s, D'_s, T = 1)$.
  2. Allocate four fresh wire blocks $B_{p1} < B_{p2} < B_{n1} < B_{n2}$ (each $\{0, 1\}$), and append two columns:
     $$(V_+, B_{p1}, B_{p2}, T = 2) \qquad \text{and} \qquad (V_-, B_{n1}, B_{n2}, T = 2).$$
  3. New active wire list ($K + 4$ wires): $(B''_0, \dots, B''_{K-1}, B_{p1}, B_{p2}, B_{n1}, B_{n2})$.

*Verification of Operation 1:*
- Allocation order: $B_0 < \dots < B_{K-1} \le B_{\max} < D_{\mathrm{var}} < B'_0 < D_0 < \dots < B'_{K-1} < D_{K-1} < V_+ < V_- < B''_0 < D'_0 < \dots < B''_{K-1} < D'_{K-1} < B_{p1} < B_{p2} < B_{n1} < B_{n2}$.
- Boundary from previous layer to Layer A: if $K \ge 1$, Layer A starts at $(B_0, B'_0, D_0)$ with $r_1^* < B_0$ by (L1) and $r_2^*, r_3^* \le B_{\max} < B'_0 < D_0$; if $K = 0$, Layer A starts at $(D_{\mathrm{var}}, V_+, V_-)$ with all IDs $> B_{\max}$.
- Within Layer A: $r_1$: $B_0 < \dots < B_{K-1} < D_{\mathrm{var}}$; $r_2$: $B'_0 < \dots < B'_{K-1} < V_+$; $r_3$: $D_0 < \dots < D_{K-1} < V_-$.
- Boundary from Layer A to Layer B: last column of Layer A is $(D_{\mathrm{var}}, V_+, V_-)$. If $K \ge 1$, Layer B starts at $(B'_0, B''_0, D'_0)$ with $D_{\mathrm{var}} < B'_0$, $V_+ < B''_0$, $V_- < D'_0$; if $K = 0$, Layer B starts at $(V_+, B_{p1}, B_{p2})$ with $D_{\mathrm{var}} < V_+$, $V_+ < B_{p1}$, $V_- < B_{p2}$.
- Within Layer B: $r_1$: $B'_0 < \dots < B'_{K-1} < V_+ < V_-$; $r_2$: $B''_0 < \dots < B''_{K-1} < B_{p1} < B_{n1}$; $r_3$: $D'_0 < \dots < D'_{K-1} < B_{p2} < B_{n2}$. In every column $r_1 < r_2 < r_3$.
- Distinct rows: $V_+$ appears in Row 2 (Layer A) and Row 1 (Layer B); $V_-$ appears in Row 3 (Layer A) and Row 1 (Layer B); $B'_s$ in Row 2 then Row 1; $B_{p1}, B_{n1}$ in Row 2; $B_{p2}, B_{n2}$ in Row 3. Last Row-1 entry is $r_1^* = V_- < B''_0 < \dots < B_{n2}$, restoring (L1)–(L3).
- Semantics: In $(D_{\mathrm{var}}, V_+, V_-, T = 2)$, $0 + e_{\mathrm{in}}(V_+) + e_{\mathrm{in}}(V_-) = 2$ with $e_{\mathrm{in}}(V_+), e_{\mathrm{in}}(V_-) \in \{0, 2\}$, so there is a unique bit $x \in \{0, 1\}$ with $e_{\mathrm{in}}(V_+) = 2(1 - x)$, $e_{\mathrm{in}}(V_-) = 2 x$, hence $e_{\mathrm{out}}(V_+) = 2 x$ and $e_{\mathrm{out}}(V_-) = 2(1 - x)$. Then $(V_+, B_{p1}, B_{p2}, T = 2)$ gives $2 x + (1 - \mathrm{val}(B_{p1})) + (1 - \mathrm{val}(B_{p2})) = 2 \iff \mathrm{val}(B_{p1}) = \mathrm{val}(B_{p2}) = x$, and $(V_-, B_{n1}, B_{n2}, T = 2)$ gives $2(1 - x) + (1 - \mathrm{val}(B_{n1})) + (1 - \mathrm{val}(B_{n2})) = 2 \iff \mathrm{val}(B_{n1}) = \mathrm{val}(B_{n2}) = 1 - x$. Both $x = 0$ and $x = 1$ are freely achievable, and existing wires $0, \dots, K - 1$ preserve their values.

#### Operation 2: `swap_adjacent(j)` (swaps active wires $j$ and $j + 1$, for $0 \le j \le K - 2$)
Uses one layer of $K$ columns:
- For $s = 0, \dots, K - 1$ in order:
  - If $s \notin \{j, j + 1\}$: allocate fresh $B'_s$ ($\{0, 1\}$) then dead $D_s$ ($\{0\}$), append $(B_s, B'_s, D_s, T = 1)$, and set new wire $s$ to $B'_s$.
  - At $s = j$ (handling both $j$ and $j + 1$ together): allocate in order dead $D_a$ ($\{0\}$), wire $B'_j$ ($\{0, 1\}$), wire $B'_{j+1}$ ($\{0, 1\}$), dead $D_b$ ($\{0\}$), append the two columns
    $$(B_j, D_a, B'_{j+1}, T = 1) \qquad \text{and} \qquad (B_{j+1}, B'_j, D_b, T = 1),$$
    and set new wire $j$ to $B'_j$ and new wire $j + 1$ to $B'_{j+1}$.

*Verification of Operation 2:* Every newly allocated block is $> B_{\max} \ge r_2^*, r_3^*$, and $r_1$ is $B_0 < \dots < B_{K-1}$ with $r_1^* < B_0$ by (L1). For the pair $(j, j + 1)$, $D_a < B'_j < B'_{j+1} < D_b$, so $r_2(j) = D_a < B'_j = r_2(j + 1)$ and $r_3(j) = B'_{j+1} < D_b = r_3(j + 1)$, while all blocks of earlier columns are $< D_a$ and all blocks of later columns are $> D_b$; in every column $r_1 < r_2 < r_3$. New wire IDs satisfy $B'_0 < \dots < B'_j < B'_{j+1} < \dots < B'_{K-1}$ and $r_1^* = B_{K-1} < B'_0$, restoring (L1)–(L3). By the Propagation Rule, $\mathrm{val}(B'_{j+1}) = \mathrm{val}(B_j)$ and $\mathrm{val}(B'_j) = \mathrm{val}(B_{j+1})$, while all other wires preserve their values.

#### Helper Layer: `prep_first_two` (for $K \ge 2$)
Allocates all Row-2 blocks first (Band A), then all Row-3 blocks second (Band B):
- **Band A:** For $s = 0, \dots, K - 1$, allocate $A_s$, where $A_1$ is dead ($\{0\}$) and every $A_s$ ($s \neq 1$) is a wire ($\{0, 1\}$).
- **Band B:** For $s = 0, \dots, K - 1$, allocate $C_s$, where $C_1$ is a wire ($\{0, 1\}$) and every $C_s$ ($s \neq 1$) is dead ($\{0\}$).
- Append $K$ columns: $(B_s, A_s, C_s, T = 1)$ for $s = 0, \dots, K - 1$.

*Properties of `prep_first_two`:* All $A_s, C_s$ exceed $B_{\max}$, with $A_0 < A_1 < \dots < A_{K-1} < C_0 < C_1 < \dots < C_{K-1}$. Thus (I1) and (I2) hold across the entry boundary and throughout the layer; the last column is $(B_{K-1}, A_{K-1}, C_{K-1})$; by the Propagation Rule, $\mathrm{val}(A_0) = \mathrm{val}(B_0)$, $\mathrm{val}(C_1) = \mathrm{val}(B_1)$, and $\mathrm{val}(A_s) = \mathrm{val}(B_s)$ for $s \ge 2$. Crucially, $A_0$ and $A_2, \dots, A_{K-1}$ were created in Row 2, whereas $C_1$ was created in **Row 3** with $A_{K-1} < C_1 \le C_{K-1}$.

#### Operation 3: `join_first_two` (for $K \ge 2$; enforces $\mathrm{val}(w_0) + \mathrm{val}(w_1) = 1$ and removes $w_0, w_1$)
1. Run `prep_first_two`, obtaining $A_0$, $C_1$, and $A_2 < \dots < A_{K-1}$.
2. Allocate dead $D_{\mathrm{join}}$ ($\{0\}$) (strictly $> C_{K-1}$!) and append column $(A_0, C_1, D_{\mathrm{join}}, T = 1)$.
3. For $s = 2, \dots, K - 1$: allocate fresh wire $B'_s$ ($\{0, 1\}$) then dead $D'_s$ ($\{0\}$), and append $(A_s, B'_s, D'_s, T = 1)$.
4. New active wire list ($K - 2$ wires): $(B'_2, \dots, B'_{K-1})$.

*Verification of Operation 3:*
- Boundary from `prep_first_two` (last col $(B_{K-1}, A_{K-1}, C_{K-1})$) to Col 0 $(A_0, C_1, D_{\mathrm{join}})$:
  $B_{K-1} < A_0$, $\; A_{K-1} < C_1$, $\; C_{K-1} < D_{\mathrm{join}}$ — all three rows strictly increase!
- Within Col 0: $A_0 < C_1 < D_{\mathrm{join}}$.
- If $K > 2$, Col 0 $\to$ Col 1 $(A_2, B'_2, D'_2)$: $A_0 < A_2$, $C_1 < B'_2$ (since $C_1 \le C_{K-1} < D_{\mathrm{join}} < B'_2$), $D_{\mathrm{join}} < D'_2$.
- Distinct rows: $A_0$ and $A_s$ ($s \ge 2$) were Row 2 $\to$ Row 1; $C_1$ was Row 3 $\to$ Row 2!
- If $K > 2$, last Row-1 entry is $A_{K-1} < B'_2 < \dots < B'_{K-1}$, restoring (L1)–(L3). (If $K = 2$, $W$ becomes empty and construction terminates cleanly.)
- Semantics: Col 0 enforces $\mathrm{val}(A_0) + \mathrm{val}(C_1) + 0 = 1 \iff \mathrm{val}(w_0) + \mathrm{val}(w_1) = 1$.

#### Operation 4: `combine_first_two(T)` (for $K \ge 2$, $T \in \{1, 2\}$; replaces $w_0, w_1$ by one wire $S$ at index $0$)
Identical to Operation 3, except in step 2 allocate a fresh **wire block** $S_{\mathrm{out}}$ ($\{0, 1\}$) instead of dead $D_{\mathrm{join}}$, append $(A_0, C_1, S_{\mathrm{out}}, T)$, and set the new active wire list ($K - 1$ wires) to $(S_{\mathrm{out}}, B'_2, \dots, B'_{K-1})$.

*Verification of Operation 4:* All block-ordering inequalities are identical to Operation 3. Moreover, $S_{\mathrm{out}}$ was allocated before $B'_2$, so $A_{K-1} < C_{K-1} < S_{\mathrm{out}} < B'_2 < \dots < B'_{K-1}$ (preserving $r_1^* < S_{\mathrm{out}} < B'_2 < \dots < B'_{K-1}$ in (L1), even when $K = 2$ since $A_0 < S_{\mathrm{out}}$!), and $S_{\mathrm{out}}$ was created in Row 3 (restoring (L2)).
- Semantics: Col 0 enforces $\mathrm{val}(w_0) + \mathrm{val}(w_1) + (1 - \mathrm{val}(S_{\mathrm{out}})) = T$:
  - If $T = 1$: $\mathrm{val}(S_{\mathrm{out}}) = \mathrm{val}(w_0) + \mathrm{val}(w_1) \in \{0, 1\}$ (forcing $\mathrm{val}(w_0) + \mathrm{val}(w_1) \le 1$).
  - If $T = 2$: $\mathrm{val}(S_{\mathrm{out}}) = \mathrm{val}(w_0) + \mathrm{val}(w_1) - 1 \in \{0, 1\}$ (forcing $\mathrm{val}(w_0) + \mathrm{val}(w_1) \ge 1$).

### Compiling $\varphi$ via Operations 1–4

Write `bring(i, pos)` (for $\text{pos} \le i$) for the sequence of $i - \text{pos}$ calls `swap_adjacent(i-1)`, ..., `swap_adjacent(pos)` moving wire $i$ left to index `pos`.

1. **Variable & Fan-Out Phase:** For each variable $v \in \{0, \dots, n - 1\}$ (having degree $d_v \ge 1$):
   - Call `create_var`, obtaining 2 wires labeled $(v, +)$ (value $x_v$) and 2 wires labeled $(v, -)$ (value $1 - x_v$).
   - If $d_v = 1$: bring one $(v, +)$ to index $0$ and one $(v, -)$ to index $1$, and call `join_first_two` (enforcing $x_v + (1 - x_v) = 1$, always satisfied, leaving 1 copy of each polarity).
   - While the current multiplicity $c$ of $(v, +)$ is $< d_v$: call `create_var` for a fresh temporary variable $x'$, bring one $(v, +)$ to index $0$ and one $(x', -)$ to index $1$, call `join_first_two` (enforcing $x_v + (1 - x') = 1 \iff x' = x_v$), and relabel the remaining wires of $x'$ (two positive, one negative) as $v$. Each step increments the count of both $(v, +)$ and $(v, -)$ by $+1$.
   At the end of Phase 1, $W$ contains exactly $d_v$ wires of $(v, +)$ (all carrying $x_v$) and $d_v$ wires of $(v, -)$ (all carrying $1 - x_v$) for each $v$, totaling $6 m$ active wires.
2. **Dual-Rail Clause Evaluation Phase:** For each clause $C_c = (u_c, v_c, w_c)$ ($c = 1, \dots, m$):
   - *Positive rail ($T = 1$):* Bring one $(u_c, +)$ wire to index $0$ and one $(v_c, +)$ wire to index $1$; call `combine_first_two(1)` (leaving wire $S_+$ carrying $x_{u_c} + x_{v_c} \in \{0, 1\}$ at index $0$); bring one $(w_c, +)$ wire to index $1$; call `join_first_two` (enforcing $(x_{u_c} + x_{v_c}) + x_{w_c} = 1$).
   - *Negative rail ($T = 2$):* Bring one $(u_c, -)$ wire to index $0$ and one $(v_c, -)$ wire to index $1$; call `combine_first_two(2)` (leaving wire $S_-$ carrying $(1 - x_{u_c}) + (1 - x_{v_c}) - 1 = 1 - x_{u_c} - x_{v_c} \in \{0, 1\}$ at index $0$); bring one $(w_c, -)$ wire to index $1$; call `join_first_two` (enforcing $(1 - x_{u_c} - x_{v_c}) + (1 - x_{w_c}) = 1 \iff x_{u_c} + x_{v_c} + x_{w_c} = 1$).

After all $m$ clauses, every variable's $d_v$ positive and $d_v$ negative wires have been consumed, leaving $W = \emptyset$.

### Checking Exact Conservation (I4), Correctness, and Size

- **Exact Conservation (I4):** We track the potential $\Phi := \sum_{\text{all cols so far}} T_i - \sum_{\text{all blocks so far}} \sum E_r + \frac{1}{2} K$, where $K = |W|$ is the current number of active wires:
  - Initially $\sum T_i = 0$, $\sum \sum E_r = 0$, $K = 0$, so $\Phi = 0$.
  - Every propagation column: $\Delta T = 1$, $\Delta E = 1$ (one $\{0, 1\}$ block), $\Delta K = 0 \implies \Delta \Phi = 0$.
  - `create_var`: Layer A adds col $T = 2$ and two $\{0, 2\}$ blocks ($\Delta T = 2, \Delta E = 4$); Layer B adds two cols $T = 2, 2$ and four $\{0, 1\}$ blocks ($\Delta T = 4, \Delta E = 4$). Net: $\Delta(T - E) = -2$ and $\Delta K = +4$, so $\Delta \Phi = -2 + 2 = 0$.
  - `swap_adjacent`: $\Delta T = K$, $\Delta E = K$, $\Delta K = 0 \implies \Delta \Phi = 0$.
  - `join_first_two`: `prep_first_two` has $\Delta(T - E) = 0$; Join col has $\Delta T = 1, \Delta E = 0$, and $\Delta K = -2 \implies \Delta \Phi = 1 - 1 = 0$.
  - Dual-rail clause pair (one `combine_first_two(1)` + `join_first_two`, plus one `combine_first_two(2)` + `join_first_two`):
    - `combine_first_two(1)`: $\Delta T = 1, \Delta E = 1, \Delta K = -1 \implies \Delta(T - E) = 0$.
    - `join_first_two`: $\Delta T = 1, \Delta E = 0, \Delta K = -2 \implies \Delta(T - E) = +1$.
    - `combine_first_two(2)`: $\Delta T = 2, \Delta E = 1, \Delta K = -1 \implies \Delta(T - E) = +1$.
    - `join_first_two`: $\Delta T = 1, \Delta E = 0, \Delta K = -2 \implies \Delta(T - E) = +1$.
    - Total for the pair: $\Delta(T - E) = +3$ and $\Delta K = -6$, so $\Delta \Phi = 3 - 3 = 0$.
  - Since $\Phi$ starts at $0$, is preserved identically by every phase, and ends at $K = 0$, we obtain $\sum_{i=1}^a T_i = \sum_{r=1}^N \sum_{e \in E_r} e$ identically for every formula $\varphi$ (satisfiable or unsatisfiable).
- **Correctness ($\varphi \text{ SAT} \iff \text{`SIR-BPS` solvable}$):** Immediate by induction over the layer semantics above: any assignment $x \in \{0, 1\}^n$ satisfying all $m$ clauses yields a valid permutation of every block's multiset satisfying every column sum, and conversely any `SIR-BPS` solution determines unique bits $x_0, \dots, x_{n-1} \in \{0, 1\}$ at the `create_var` blocks which propagate faithfully through fan-out and satisfy $x_{u_c} + x_{v_c} + x_{w_c} = 1$ at every clause.
- **Polynomial Size:** At every step, $K \le 6 m + 4$. Phase 1 executes at most $3 m$ calls to `create_var` (2 layers each) and at most $3 m$ calls to `join_first_two` (each preceded by at most $2 K$ swaps). Phase 2 executes $2 m$ clause evaluations (each taking at most $3 K$ swaps plus 4 layers). Thus the total number of layers is $O(m^2)$, and each layer adds at most $K + 2 = O(m)$ columns and $O(m)$ blocks, yielding $a = O(m^3)$ and $N = O(m^3)$. $\square$

---

## 6. Extension from $t = 3$ to Every Fixed $t \ge 3$ & Proof of Theorem 1

**Lemma 8 (Extension to Arbitrary $t \ge 3$).** *Let $(a, b_3 - 1, 3, \alpha^{(3)}, \mathcal{U}_3)$ be the tight multiset-tableau instance produced by Lemma 6 (so every $u \in \mathcal{U}_3$ satisfies $10 \le u \le b_3 - 1 = 10 F(N) + 2$, and $\sum_{i=1}^a \alpha^{(3)}_i = \sum_{u \in \mathcal{U}_3} u$). For any integer $t \ge 4$, set $Q := b_3 = 10 F(N) + 3$, $b_t - 1 := 4 Q - 1$,*
$$\mathcal{U}_t := \{u + 3 Q : u \in \mathcal{U}_3\} \;\uplus\; \{\underbrace{0, 0, \dots, 0}_{(t - 3) a}\}, \qquad \alpha^{(t)}_i := \alpha^{(3)}_i + 9 Q \;\; (i \in [a]).$$
*Then $|\mathcal{U}_t| = t a$, $\mathcal{U}_t \subset \{0, \dots, b_t - 1\}$, $\sum_{i=1}^a \alpha^{(t)}_i = \sum_{u \in \mathcal{U}_t} u$, and $(\alpha^{(t)}, \mathcal{U}_t)$ admits a sorted $t \times a$ matrix iff $(\alpha^{(3)}, \mathcal{U}_3)$ admits a sorted $3 \times a$ matrix.*

*Proof.* Every shifted element satisfies $3 Q < u + 3 Q \le 3 Q + (Q - 1) = 4 Q - 1 = b_t - 1$, and
$$\sum_{u' \in \mathcal{U}_t} u' = \sum_{u \in \mathcal{U}_3} u + 3 a (3 Q) = \sum_{i=1}^a (\alpha^{(3)}_i + 9 Q) = \sum_{i=1}^a \alpha^{(t)}_i.$$
($\Leftarrow$) Given a sorted $3 \times a$ matrix $M^{(3)}$ for $(\alpha^{(3)}, \mathcal{U}_3)$, form $M^{(t)}$ by prepending $t - 3$ rows of all zeros above the $3$ rows $M^{(3)} + 3 Q$. All rows and columns of $M^{(t)}$ are non-decreasing, its entry multiset is $\mathcal{U}_t$, and column $i$ sums to $\alpha^{(3)}_i + 9 Q = \alpha^{(t)}_i$.

($\Rightarrow$) Conversely, let $M^{(t)}$ be any sorted $t \times a$ matrix for $(\alpha^{(t)}, \mathcal{U}_t)$. Because $\alpha^{(3)}_i = 10(F(r_1(i)) + F(r_2(i)) + F(r_3(i))) + T_i \in [30, \; 3(Q - 1)]$, every column sum satisfies
$$9 Q < \alpha^{(t)}_i \le 12 Q - 3.$$
For each column $i \in [a]$, let $k_i \in \{0, \dots, t\}$ be the number of nonzero entries in column $i$. Every nonzero entry of $\mathcal{U}_t$ lies in $[3 Q + 1, \; 4 Q - 1]$, so:
- If $k_i \le 2$, column $i$ sums to at most $2(4 Q - 1) = 8 Q - 2 < 9 Q < \alpha^{(t)}_i$, impossible.
- If $k_i \ge 4$, column $i$ sums to at least $4(3 Q + 1) = 12 Q + 4 > 12 Q - 3 \ge \alpha^{(t)}_i$, impossible.

Therefore $k_i = 3$ for every column $i \in [a]$. Since every column of $M^{(t)}$ is non-decreasing, the top $t - 3$ rows of $M^{(t)}$ are identically $0$, and subtracting $3 Q$ from the bottom $3$ rows yields a sorted $3 \times a$ matrix $M^{(3)}$ with entry multiset $\mathcal{U}_3$ and column sums $\alpha^{(t)}_i - 9 Q = \alpha^{(3)}_i$. $\square$

### Proof of Theorem 1

Fix any integer $t \ge 3$. Membership of `UBM-t-SP` (and `UBM-SP`) in $\mathsf{NP}$ is established in §1. For $\mathsf{NP}$-hardness, compose Lemmas 7, 6, 8 (identity when $t = 3$), and 4 to reduce `Positive 1-in-3 SAT` to `UBM-t-SP`:
1. Lemma 7 maps $\varphi$ (with $m \ge 1$ clauses) to an equivalent `SIR-BPS` instance with $a = O(m^3)$ and $N = O(m^3)$.
2. Lemmas 5 and 6 map this to a tight $t = 3$ multiset-tableau instance with $b_3 - 1 = 10 F(N) + 2 = O(N^3) = O(m^9)$.
3. If $t \ge 4$, Lemma 8 maps this to a tight $t$-manipulator multiset-tableau instance with $b_t - 1 = 4(b_3) - 1 = O(m^9)$.
4. Lemma 4 maps this to an equivalent `UBM-t-SP` instance with $M = a + b_t + 4 = O(m^9)$ candidates and $|\mathcal{V}| \le 2 t M (a + b_t + 2) = O(t m^{18})$ explicit single-peaked non-manipulator votes (total description size $O(t m^{27})$), computable in deterministic polynomial time for every fixed $t \ge 3$ (and polynomial in $m + t$ for arbitrary unary $t$).

This settles `UBM-t-SP` as $\mathsf{NP}$-complete for every fixed $t \ge 3$, and hence `UBM-SP` for arbitrary $t$ as well, completely resolving the open problem of Yang & Guo (`arXiv:1304.3145v1` / *AAMAS 2013* / *TCS* 2016). $\blacksquare$

---

## Verification

The standalone pure-Python, zero-float verifier [verify.py](verify.py) independently checks all six components:
1. **Suite 1 (Lemma 5):** Exhaustive collision-freedom & strict monotonicity of $F(r)$ over all $\binom{N+2}{3}$ triples for $N \in \{4, 6, 10, 16, 22, 30\}$.
2. **Suite 2 (Lemma 3):** Explicit single-peakedness of $U_k, D_k$ and exact integer Borda scores (including raw expanded vote lists) for $M \in \{4, 5, 7, 12, 25, 40\}$.
3. **Suite 3 (Lemmas 1, 2, 4):** End-to-end single-peaked election construction, explicit manipulator vote verification, exact backtracking over all full $(a+2) \times (b+1)$ monotone matrices directly from raw Borda scores, and exhaustive enumeration over **all** $(2^{M-1})^3$ single-peaked profiles (including non-peak-$p$ votes!) on tiny $M = 7, t = 3$ elections.
4. **Suite 4 (Lemma 7):** Compilation of 12 SAT & UNSAT `Positive 1-in-3 SAT` formulas (including degree-1 variables, $K_4$, 5-cycle, and 6-variable 6-clause UNSAT instances), asserting (I1)–(I4) on every column and block, constructing explicit sorted $3 \times a$ matrices $M$ for every SAT formula, and running an independent exact constraint-propagation + backtracking solver on the raw `SIR-BPS` equations to prove every UNSAT formula has zero solutions.
5. **Suite 5 (Stitched End-to-End Micro-Circuit as Actual Single-Peaked Borda Election):** Compiles a concrete YES and NO `SIR-BPS` instance ($N = 4, q = 5$) all the way through $10 F(r) + e$ $\to$ Sentinels $\to$ $U_k + D_k$ ($M = 9{,}199$ candidates), checks exact Borda scores and explicit single-peaked manipulator votes of length $9{,}199$.
6. **Suite 6 (Lemma 8):** Verifies the $+3 Q$ shift and $(t - 3) a$ zero-padding on concrete YES and NO instances for $t \in \{3, 4, 5, 6\}$ directly on actual single-peaked elections with an independent exact solver.
