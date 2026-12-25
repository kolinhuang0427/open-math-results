# Proof: Generalizing the Stratification / `»ilpo` Proof Order to Greek Strings

**Target:** `felgenhauer-rta2013.174-greek-ilpo-order`
**Verdict:** `answered-yes`
**Source:** B. Felgenhauer and V. van Oostrom, *Proof Orders for Decreasing Diagrams*, *RTA 2013*, *LIPIcs* **21**:174–189 (`doi:10.4230/LIPIcs.RTA.2013.174`), §6 p. 188.

## 1. Obstruction for Naive Uncontracted `»ilpo`

In Section 4.2 (Definition 16), the order `»ilpo` stratifies a string at its $\succ$-maximal letters and fixes a total order on the argument places $0, \dots, n$ of each head symbol $\hat{\ell}_1 \cdots \hat{\ell}_n$, requiring $i$ before $i+1$ when $\hat{\ell}_{i+1}$ is grave ($\grave{\;}$) and $i+1$ before $i$ when $\hat{\ell}_{i+1}$ is acute ($\acute{\;}$).

For a Greek head containing a single macron $\bar{\ell}(t_0, t_1)$ with $\ell \succ m$:
- The cliff rule $\bar{\ell}\, \grave{m} \Rightarrow \grave{m}\, \bar{\ell}$ maps $\bar{\ell}(\varepsilon, \grave{m})$ to $\bar{\ell}(\grave{m}, \varepsilon)$, forcing argument place $1$ to precede $0$.
- The reverse cliff rule $\acute{m}\, \bar{\ell} \Rightarrow \bar{\ell}\, \acute{m}$ maps $\bar{\ell}(\acute{m}, \varepsilon)$ to $\bar{\ell}(\varepsilon, \acute{m})$, forcing argument place $0$ to precede $1$.

Hence **no** fixed total order on the uncontracted argument places of $\bar{\ell}(t_0, t_1)$ satisfies both cliff orientations of Church–Rosser modulo. Contracting each maximal contiguous run of maximal macrons into a single tagged block resolves this obstruction completely while staying polynomial-time computable and preserving the exact stratification structure of Section 4.2 on French strings.

## 2. Definition of the Order $\gg^g$

Let $(L, \succ)$ be an arbitrary (finite or infinite) well-founded strict partial order. Identify accents with ranks in $\{0, 1, 2\}$:
$$c(\grave{\ell}) = 0 \text{ (grave)}, \qquad c(\bar{\ell}) = 1 \text{ (macron)}, \qquad c(\acute{\ell}) = 2 \text{ (acute)}.$$

For each depth $d \in \mathbb{N}$ ($d \ge 0$), define the enriched label poset $L_d = L \times \mathbb{N}^d$ (with $\mathbb{N}^0 = \{()\}$) equipped with the strict partial order $\succ_d$:
$$(\ell, w) \succ_d (m, v) \iff \ell \succ m \;\lor\; (\ell = m \land w >_{\mathrm{lex}} v),$$
where $>_{\mathrm{lex}}$ compares $d$-tuples of natural numbers lexicographically under the standard well-founded order $>$ on $\mathbb{N}$ (in particular, $>_{\mathrm{lex}}$ is empty for $d = 0$, so $\succ_0$ coincides with $\succ$). Since $(L, \succ)$ and $(\mathbb{N}, >)$ are well-founded strict partial orders, $(L_d, \succ_d)$ is a well-founded strict partial order for every $d \ge 0$.

Let $\mathcal{G}_d = (L_d \times \{0, 1, 2\})^*$ be the set of finite **$d$-weighted Greek strings**. For a letter $x = ((\ell, w), a) \in L_d \times \{0, 1, 2\}$, write $\mathrm{base}(x) = \ell$, $\mathrm{wt}(x) = w$, $\mathrm{lbl}(x) = (\ell, w) \in L_d$, and $\mathrm{acc}(x) = a \in \{0, 1, 2\}$. We identify the set of plain Greek strings $\overline{L}$ with $\mathcal{G}_0$ via $\grave{\ell} \mapsto ((\ell, ()), 0)$, $\bar{\ell} \mapsto ((\ell, ()), 1)$, and $\acute{\ell} \mapsto ((\ell, ()), 2)$. For $x, y \in L_d \times \{0, 1, 2\}$, write $x \succ_d y$ for $\mathrm{lbl}(x) \succ_d \mathrm{lbl}(y)$, and for a set $S \subseteq L_d \times \{0, 1, 2\}$, write $\{S_\succ\}$ for the set of strings $q \in \mathcal{G}_d$ such that every letter of $q$ is strictly $\succ_d$-below some element of $S$.

### Head decomposition and macron-block contraction

Given $s = x_1 \cdots x_N \in \mathcal{G}_d$ ($N \ge 0$):

1. **Head extraction:** Let $i_1 < i_2 < \cdots < i_n$ ($n \ge 0$) be all indices $i \in \{1, \dots, N\}$ such that no $j \in \{1, \dots, N\}$ satisfies $\mathrm{lbl}(x_j) \succ_d \mathrm{lbl}(x_i)$. Set:
   - the **head string** $h_d(s) = x_{i_1} \cdots x_{i_n} \in \mathcal{G}_d$ (note that its labels are pairwise $\succ_d$-incomparable, though identical labels may repeat with the same or different accents),
   - the **interstitial substrings** $p_0, p_1, \dots, p_n \in \mathcal{G}_d$ such that $s = p_0\, x_{i_1}\, p_1\, \cdots\, x_{i_n}\, p_n$,
   - the **head label multiset** $\mathrm{ms}(h_d(s)) = [\mathrm{lbl}(x_{i_1}), \dots, \mathrm{lbl}(x_{i_n})]$,
   - the **inversion count**
     $$\mathrm{inv}(h_d(s)) = \bigl|\{(a, b) \mid 1 \le a < b \le n \text{ and } \mathrm{acc}(x_{i_a}) > \mathrm{acc}(x_{i_b})\}\bigr| \in \mathbb{N}.$$
   Since $s$ is finite and $\succ_d$ is a strict partial order, every letter $y$ occurring in any $p_r$ satisfies $\mathrm{lbl}(x) \succ_d \mathrm{lbl}(y)$ for some letter $x$ in $h_d(s)$.

2. **Macron-block contraction:** Partition the head $h_d(s)$ at its non-macron letters ($\mathrm{acc} \in \{0, 2\}$): write $\mathrm{nm}(s) = y_1 \cdots y_k$ ($k \ge 0$) for the subsequence of non-macron letters of $h_d(s)$ in order. Between $y_r$ and $y_{r+1}$ (and before $y_1$, after $y_k$) lie $k + 1$ maximal contiguous runs of macrons $M_0, M_1, \dots, M_k$ (possibly empty) with corresponding interstitial substrings $p_{r,0}, \dots, p_{r, m_r}$ where $m_r = |M_r|$.

   For each block $r \in \{0, \dots, k\}$, define the tagging map $\mathrm{tag}_{m_r, j} : \mathcal{G}_d \to \mathcal{G}_{d+1}$ for $0 \le j \le m_r$ letterwise by
   $$\mathrm{tag}_{m_r, j}((\ell, w), a) = \bigl((\ell, w \cdot (b_{m_r, j}(a))),\, a\bigr), \qquad b_{m_r, j}(a) = \begin{cases} j & \text{if } a = 0 \text{ (grave)}, \\ 0 & \text{if } a = 1 \text{ (macron)}, \\ m_r - j & \text{if } a = 2 \text{ (acute)}, \end{cases}$$
   and form the single **contracted block string** $U_r(s) \in \mathcal{G}_{d+1}$:
   $$U_r(s) = \mathrm{tag}_{m_r, 0}(p_{r,0}) \cdot \mathrm{tag}_{m_r, 1}(p_{r,1}) \cdots \mathrm{tag}_{m_r, m_r}(p_{r, m_r}).$$
   Notice that $|U_r(s)| = \sum_{j=0}^{m_r} |p_{r,j}| < |s|$ whenever $s \neq \varepsilon$ (since $h_d(s)$ is nonempty). Also, accents never change under tagging, and every macron receives weight $0$ at every depth, so every macron in $\mathcal{G}_d$ reached from $\mathcal{G}_0$ has weight tuple $0^d = (0, \dots, 0)$.

3. **Canonical argument order:** For $\mathrm{nm}(s) = y_1 \cdots y_k$, orient the path graph on $\{0, \dots, k\}$ by putting an edge $(r - 1) \to r$ if $\mathrm{acc}(y_r) = 0$ (grave) and $r \to (r - 1)$ if $\mathrm{acc}(y_r) = 2$ (acute). Since this directed graph is an orientation of a path, it is acyclic. Define the canonical permutation $\pi(\mathrm{nm}(s)) = (\pi_0, \dots, \pi_k)$ of $\{0, \dots, k\}$ by repeatedly choosing the smallest remaining index with no incoming edge from any remaining index (identical to the greedy rule in Footnote 8, p. 181). Notice that for every $r \in \{1, \dots, k\}$:
   - if $\mathrm{acc}(y_r) = 0$ (grave), then $r - 1$ precedes $r$ in $\pi(\mathrm{nm}(s))$;
   - if $\mathrm{acc}(y_r) = 2$ (acute), then $r$ precedes $r - 1$ in $\pi(\mathrm{nm}(s))$.

### Recursive definition of $\gg_d$

For each $d \ge 0$, define the binary relation $\gg_d$ on $\mathcal{G}_d$ by recursion on $\max(|s|, |t|)$:
- If $s = \varepsilon$, then $s \not\gg_d t$.
- If $s \neq \varepsilon$ and $t = \varepsilon$, then $s \gg_d t$.
- Otherwise ($s, t \neq \varepsilon$), letting $h_1 = h_d(s)$ and $h_2 = h_d(t)$:
  1. If $\mathrm{ms}(h_1) \;(\succ_d)_{\mathrm{mul}}\; \mathrm{ms}(h_2)$, then $s \gg_d t$.
  2. Else if $\mathrm{ms}(h_1) = \mathrm{ms}(h_2)$ and $\mathrm{inv}(h_1) > \mathrm{inv}(h_2)$, then $s \gg_d t$.
  3. Else if $h_1 = h_2$ (exact equality as strings in $\mathcal{G}_d$, hence same $k$, same $\mathrm{nm}$, and same canonical order $\pi = (\pi_0, \dots, \pi_k)$) and there exists $q \in \{0, \dots, k\}$ such that $U_{\pi_p}(s) = U_{\pi_p}(t)$ for all $p < q$ and $U_{\pi_q}(s) \gg_{d+1} U_{\pi_q}(t)$, then $s \gg_d t$.
  4. Otherwise, $s \not\gg_d t$.

Finally, define $\gg^g \;=\; \gg_0$ on $\overline{L} = \mathcal{G}_0$.

**Termination of the recursion & complexity:** Since $|U_r(s)| < |s|$ and $|U_r(t)| < |t|$ whenever $s, t \neq \varepsilon$, the recursion strictly decreases $\max(|s|, |t|)$ and always terminates. Moreover, each non-base call partitions the string into disjoint blocks whose total length is strictly smaller than the input length, so at each of at most $\min(|s|, |t|) + 1$ recursion depths the total work to extract maxima, compute inversions, and tag blocks (comparing weight tuples of length $d \le \min(|s|, |t|)$) is $O(\max(|s|, |t|)^3)$, giving polynomial total time $O(\max(|s|, |t|)^4)$ worst-case (assuming an $O(1)$ oracle for $\succ$ on $L$) — in contrast to the exponential unfolding of $\overline{\gg}_\bullet$ in Section 5.1.

*(Relation to Section 4.2 on French strings:)* If $s, t \in \mathcal{G}_0$ are French strings (no macron letters), then every block has $m_r = 0$, so every letter receives weight $0$ at every depth; $\mathrm{ms}(h_d(s))$ is the multiset of maximal labels; $\mathrm{inv}(h_d(s))$ is the exact number of acute-before-grave pairs in $h_d(s)$ (the middle component of the area triple in Definition 16); $\mathrm{nm}(s) = h_d(s)$; and $\pi(\mathrm{nm}(s))$ is the exact accent-compatible argument order of Definition 16. Thus on French strings, $\gg^g$ **coincides identically with `»ilpo`** from Definition 16 (under the canonical Footnote 8 argument order $\pi$).

*(Proof that $\gg^g = \text{»ilpo}$ on French strings:)* By induction on $|s| + |t|$:
- ($\Rightarrow$) (1) If $\mathrm{ms}(h_1) \succ_{\mathrm{mul}} \mathrm{ms}(h_2)$, then $h_1 \mathrel{\text{»}} h_2$ and every proper subterm $t_j$ of $t^\sharp$ has every label strictly below some label of $h_2$ (hence below some label of $h_1$, so $\mathrm{ms}(h_1) \succ_{\mathrm{mul}} \mathrm{ms}(h(t_j))$), giving $s^\sharp \mathrel{\text{»ilpo}} t^\sharp$ by IH; (2) if $\mathrm{ms}(h_1) = \mathrm{ms}(h_2)$ and $\mathrm{inv}(h_1) > \mathrm{inv}(h_2)$, then $h_1 \mathrel{\text{»}} h_2$ and every $t_j$ satisfies $\mathrm{ms}(h_1) = \mathrm{ms}(h_2) \succ_{\mathrm{mul}} \mathrm{ms}(h(t_j))$, giving $s^\sharp \mathrel{\text{»ilpo}} t^\sharp$; (3) if $h_1 = h_2$ and the subterm tuple decreases lexicographically along $\pi$, then every $t_j$ is either equal to $s_j$ (for $j$ before the first difference), strictly below $s_j$ (at the first difference), or has $\mathrm{ms}(h_1) \succ_{\mathrm{mul}} \mathrm{ms}(h(t_j))$ (after the first difference), so $s^\sharp \mathrel{\text{»ilpo}} t^\sharp$ by the `ilpo` lexicographic rule.
- ($\Leftarrow$) Note that for every nonempty French term $u^\sharp$, every proper subterm $u_i^\sharp$ satisfies $\mathrm{ms}(h(u)) \succ_{\mathrm{mul}} \mathrm{ms}(h(u_i))$ by Definition 12. If $t = \varepsilon$, then $s \neq \varepsilon$ gives $s \gg^g t$. Otherwise, if $s^\sharp \mathrel{\text{»ilpo}} t^\sharp$ by the subterm clause ($s_i^\sharp \mathrel{\text{»ilpo}^=} t^\sharp$), then either $s_i = t$ or (by IH) $s_i \gg^g t$, so $\mathrm{ms}(h(s)) \succ_{\mathrm{mul}} \mathrm{ms}(h(s_i)) \succeq_{\mathrm{mul}} \mathrm{ms}(h(t))$, giving $s \gg^g t$ by clause (1). If by head precedence ($h(s) \mathrel{\text{»}} h(t)$), then $s \gg^g t$ by clause (1) or (2). If by the lexicographic clause ($h(s) = h(t)$ and lex decrease along $\pi$), then $s \gg^g t$ by IH and clause (3).

## 3. Lemma 1: Strict Partial Order

**Lemma 1.** For every $d \ge 0$, $\gg_d$ is a strict partial order (irreflexive and transitive) on $\mathcal{G}_d$.

**Proof.** We prove both properties by induction on $|s|$ (resp. $\max(|s|, |t|, |u|)$), simultaneously over all $d \ge 0$.

*Irreflexivity:* If $s = \varepsilon$, then $\varepsilon \not\gg_d \varepsilon$ by definition. If $s \neq \varepsilon$, clauses (1) and (2) fail since $(\succ_d)_{\mathrm{mul}}$ and $>$ are irreflexive, and clause (3) fails since $U_{\pi_q}(s) = U_{\pi_q}(s)$ cannot satisfy $U_{\pi_q}(s) \gg_{d+1} U_{\pi_q}(s)$ by IH (as $|U_{\pi_q}(s)| < |s|$).

*Transitivity:* Suppose $s \gg_d t$ and $t \gg_d u$. Note that $s \neq \varepsilon$ (since $s \gg_d t$) and $t \neq \varepsilon$ (since $t \gg_d u$). If $u = \varepsilon$, then $s \gg_d u$ immediately since $s \neq \varepsilon$. Otherwise $s, t, u \neq \varepsilon$; let $h_1 = h_d(s)$, $h_2 = h_d(t)$, $h_3 = h_d(u)$.

Notice that for any $a \gg_d b$ ($a, b \neq \varepsilon$), we have $\mathrm{ms}(h_d(a)) \succeq_{\mathrm{mul}} \mathrm{ms}(h_d(b))$, where $\succeq_{\mathrm{mul}}$ is the reflexive closure of the strict partial order $(\succ_d)_{\mathrm{mul}}$. Thus $\mathrm{ms}(h_1) \succeq_{\mathrm{mul}} \mathrm{ms}(h_2) \succeq_{\mathrm{mul}} \mathrm{ms}(h_3)$.
- If either inequality is strict, transitivity of $(\succ_d)_{\mathrm{mul}}$ yields $\mathrm{ms}(h_1) \;(\succ_d)_{\mathrm{mul}}\; \mathrm{ms}(h_3)$, so $s \gg_d u$ by clause (1).
- Otherwise $\mathrm{ms}(h_1) = \mathrm{ms}(h_2) = \mathrm{ms}(h_3)$. Then $s \gg_d t$ and $t \gg_d u$ imply $\mathrm{inv}(h_1) \ge \mathrm{inv}(h_2) \ge \mathrm{inv}(h_3)$.
  - If either inequality is strict, then $\mathrm{inv}(h_1) > \mathrm{inv}(h_3)$, so $s \gg_d u$ by clause (2).
  - Otherwise $\mathrm{inv}(h_1) = \mathrm{inv}(h_2) = \mathrm{inv}(h_3)$. Hence both $s \gg_d t$ and $t \gg_d u$ must hold via clause (3), which forces $h_1 = h_2$ and $h_2 = h_3$, so $h_1 = h_3$ (same $\pi = (\pi_0, \dots, \pi_k)$). Let $q_1$ (resp. $q_2$) be the first index in $\pi$ where $U_{\pi_{q_1}}(s) \gg_{d+1} U_{\pi_{q_1}}(t)$ (resp. $U_{\pi_{q_2}}(t) \gg_{d+1} U_{\pi_{q_2}}(u)$), and set $q = \min(q_1, q_2)$. For all $p < q$, $U_{\pi_p}(s) = U_{\pi_p}(t) = U_{\pi_p}(u)$. At $p = q$:
    - if $q_1 < q_2$, then $U_{\pi_q}(s) \gg_{d+1} U_{\pi_q}(t) = U_{\pi_q}(u)$;
    - if $q_2 < q_1$, then $U_{\pi_q}(s) = U_{\pi_q}(t) \gg_{d+1} U_{\pi_q}(u)$;
    - if $q_1 = q_2$, then $U_{\pi_q}(s) \gg_{d+1} U_{\pi_q}(t) \gg_{d+1} U_{\pi_q}(u)$, so $U_{\pi_q}(s) \gg_{d+1} U_{\pi_q}(u)$ by IH (as all block lengths are strictly less than $\max(|s|, |t|, |u|)$).
    In all cases $s \gg_d u$ by clause (3). $\square$

## 4. Theorem 2: Well-Foundedness

**Theorem 2.** For every well-founded strict partial order $(L, \succ)$, the order $\gg^g = \gg_0$ on $\overline{L} = \mathcal{G}_0$ is well-founded.

**Proof.** Say a string $s \in \mathcal{G}_d$ is **properly tagged** if every macron letter $x$ in $s$ ($\mathrm{acc}(x) = 1$) satisfies $\mathrm{wt}(x) = 0^d$. Notice that every string in $\mathcal{G}_0$ is vacuously properly tagged (as $\mathrm{wt}(x) = () = 0^0$), and whenever $s \in \mathcal{G}_d$ is properly tagged, every contracted block $U_r(s) \in \mathcal{G}_{d+1}$ is properly tagged (as tagging preserves accents and appends $0$ to macrons).

Suppose for contradiction that there exists an infinite descending chain $s_0 \gg_0 s_1 \gg_0 s_2 \gg_0 \cdots$ of properly tagged strings in $\mathcal{G}_0$. By recursion on $d \ge 0$, we construct nondecreasing starting indices $0 \le N_0 \le N_1 \le \cdots$, finite nonempty heads $h_d^* \in \mathcal{G}_d$, block indices $r_d$, and infinite descending chains $(u_{d,i})_{i \ge N_d}$ of properly tagged strings in $\mathcal{G}_d$ such that:
- $u_{0,i} = s_i$ for all $i \ge N_0 = 0$;
- $h_d(u_{d,i}) = h_d^*$ for all $i \ge N_d$;
- $u_{d+1, t} = U_{r_d}(u_{d, \phi_d(t)})$ for a strictly increasing index map $\phi_d : \mathbb{N} \to \mathbb{N}_{\ge N_{d+1}}$ (constructed in Step 5).

*Inductive step ($d \to d+1$):* Given $(u_{d,i})_{i \ge N_d}$ with $u_{d,i} \gg_d u_{d,i+1}$:
1. Notice $u_{d,i} \neq \varepsilon$ for all $i \ge N_d$ (since $\varepsilon$ has no $\gg_d$-smaller element).
2. We have $\mathrm{ms}(h_d(u_{d,i})) \succeq_{\mathrm{mul}} \mathrm{ms}(h_d(u_{d,i+1}))$ for all $i \ge N_d$. Because $(L_d, \succ_d)$ is well-founded, its multiset extension $(\succ_d)_{\mathrm{mul}}$ is well-founded, so $\mathrm{ms}(h_d(u_{d,i}))$ stabilizes from some $N'_d \ge N_d$ onward.
3. For all $i \ge N'_d$, we have $\mathrm{inv}(h_d(u_{d,i})) \ge \mathrm{inv}(h_d(u_{d,i+1}))$ in $(\mathbb{N}, >)$, so $\mathrm{inv}(h_d(u_{d,i}))$ stabilizes from some $N''_d \ge N'_d$ onward.
4. For all $i \ge N''_d$, every step $u_{d,i} \gg_d u_{d,i+1}$ must hold by clause (3), so $h_d(u_{d,i})$ is constant — equal to some finite nonempty string $h_d^* \in \mathcal{G}_d$ (with canonical permutation $\pi = (\pi_0, \dots, \pi_k)$).
5. For every $i \ge N''_d$, let $q_i \in \{0, \dots, k\}$ be the smallest index such that $U_{\pi_{q_i}}(u_{d,i}) \gg_{d+1} U_{\pi_{q_i}}(u_{d,i+1})$. Since $\{0, \dots, k\}$ is finite, let $q^* \in \{0, \dots, k\}$ be the smallest index that equals $q_i$ for infinitely many $i \ge N''_d$. Choose $N_{d+1} \ge N''_d$ so large that $q_i \ge q^*$ for all $i \ge N_{d+1}$, and set $r_d = \pi_{q^*}$. For all $i \ge N_{d+1}$ with $q_i > q^*$ we have $U_{r_d}(u_{d,i}) = U_{r_d}(u_{d,i+1})$, while for the infinitely many $i \ge N_{d+1}$ with $q_i = q^*$ we have $U_{r_d}(u_{d,i}) \gg_{d+1} U_{r_d}(u_{d,i+1})$. Passing to the strictly increasing sequence of indices $i_0 < i_1 < i_2 < \cdots$ in $\{i \ge N_{d+1} \mid q_i = q^*\}$ and setting $u_{d+1, t} = U_{r_d}(u_{d, i_t})$ yields $u_{d+1, t} \gg_{d+1} u_{d+1, t+1}$ for all $t \ge 0$ (since $U_{r_d}(u_{d, i_t}) \gg_{d+1} U_{r_d}(u_{d, i_t + 1}) = U_{r_d}(u_{d, i_t + 2}) = \cdots = U_{r_d}(u_{d, i_{t+1}})$).

Equivalently, re-indexing each chain $(u_{d, t})_{t \ge 0}$ from $t = 0$ onward, we obtain for every $d \ge 0$ a finite nonempty head $h_d^* \in \mathcal{G}_d$, a block index $r_d$, and an infinite descending chain $(u_{d, t})_{t \ge 0}$ of properly tagged strings in $\mathcal{G}_d$ such that $h_d(u_{d, t}) = h_d^*$ for all $t \ge 0$ and every $u_{d+1, t}$ equals $U_{r_d}(u_{d, \phi_d(t)})$ for some $\phi_d(t) \in \mathbb{N}$ (in particular, $u_{d+1, 0} = U_{r_d}(u_{d, \phi_d(0)})$).

Now set $H_d = \{\mathrm{lbl}(x) \mid x \in h_d^*\} \subseteq L_d$ for each $d \ge 0$. Each $H_d$ is a finite nonempty antichain under $\succ_d$. For $z = (\ell, (w_1, \dots, w_{d+1})) \in L_{d+1}$, write $z^- = (\ell, (w_1, \dots, w_d)) \in L_d$ and $\mathrm{base}(z) = \ell \in L$.

We establish three properties of $(H_d)_{d \ge 0}$:
- **(P-parent):** For every $d \ge 0$ and every $z \in H_{d+1}$, there exists $x \in H_d$ with $x \succ_d z^-$.
  *Proof:* $z = \mathrm{lbl}(y)$ for some letter $y$ in $u_{d+1, 0} = U_{r_d}(u_{d, \phi_d(0)})$. By definition of tagging, $y = \mathrm{tag}_{m, j}(y')$ for some letter $y'$ in an interstitial substring of $u_{d, \phi_d(0)}$, so $\mathrm{lbl}(y') = z^-$. By head extraction on $u_{d, \phi_d(0)}$, there exists a letter $x'$ in $h_d(u_{d, \phi_d(0)}) = h_d^*$ with $\mathrm{lbl}(x') \succ_d \mathrm{lbl}(y') = z^-$. Taking $x = \mathrm{lbl}(x') \in H_d$ gives $x \succ_d z^-$. In particular, $\mathrm{base}(x) \succeq \mathrm{base}(z)$.
- **(P-macron):** If $h_d^*$ contains a macron letter with base label $m \in L$, then $(m, 0^d) \in H_d$, and for every $k > d$, no element $z \in H_k$ satisfies $\mathrm{base}(z) \succeq m$.
  *Proof:* Since $u_{d, 0}$ is properly tagged, the macron has label $(m, 0^d) \in H_d$. For $k = d + 1$, if some $z \in H_{d+1}$ had $\mathrm{base}(z) \succeq m$, then by (P-parent) there would exist $x = (q, v) \in H_d$ with $x \succ_d z^-$, hence $q \succeq \mathrm{base}(z) \succeq m$. Either $q \succ m$, or $q = \mathrm{base}(z) = m$ and $v >_{\mathrm{lex}} \mathrm{wt}(z^-) \ge_{\mathrm{lex}} 0^d$; in either case $x \succ_d (m, 0^d)$, contradicting that $H_d$ is a $\succ_d$-antichain! For $k > d + 1$, apply induction on $k$ using (P-parent), since $\mathrm{base}(x) \succeq \mathrm{base}(z) \succeq m$.
- **(P-zero):** If $h_d^*$ contains no macron letter, then for every $k > d$, every letter occurring in every string $u_{k, t}$ ($t \ge 0$) has $(d+1)$-st weight coordinate $w_{d+1} = 0$ (and hence every $z = (\ell, (w_1, \dots, w_k)) \in H_k$ has $w_{d+1} = 0$).
  *Proof:* For $k = d + 1$, every block of $h_d^*$ has $m_r = 0$ macrons, so $j = 0$ and $m_r - j = 0$, giving $b_{0, 0}(a) = 0$ for all $a \in \{0, 1, 2\}$; thus every letter of $u_{d+1, t} = U_{r_d}(u_{d, \phi_d(t)})$ has $w_{d+1} = 0$. For $k > d + 1$, tagging only appends new coordinates without modifying earlier coordinates, so $w_{d+1} = 0$ persists for every letter of every $u_{k, t}$ (and in particular every element of $H_k$) by induction on $k$.

Form the rooted tree $T$ with root $\star$ and node set $\{\star\} \sqcup \bigsqcup_{d \ge 0} (\{d\} \times H_d)$. Attach each $(0, x)$ to $\star$, and attach each $(d+1, z)$ to one chosen parent $(d, x)$ satisfying $x \succ_d z^-$ (exists by (P-parent)). Since every $H_d$ is finite and nonempty, $T$ is an infinite finitely branching tree.

**Claim:** Only finitely many $d \ge 0$ have $h_d^*$ containing a macron letter.

*Proof of Claim:* Suppose for contradiction that there exist strictly increasing depths $d_1 < d_2 < \cdots$ such that each $h_{d_s}^*$ contains a macron letter with some base label $m_s \in L$. By (P-macron), each $(d_s, (m_s, 0^{d_s}))$ is a distinct node of $T$. Call a node of $T$ *rich* if its subtree contains infinitely many of the nodes $\{(d_s, (m_s, 0^{d_s}))\}_{s \ge 1}$. The root $\star$ is rich, and every rich node has only finitely many children, so at least one of its children is rich. Inductively choosing a rich child yields an infinite branch $(0, x_0), (1, x_1), (2, x_2), \dots$ of rich nodes in $T$.

By (P-parent), $\mathrm{base}(x_0) \succeq \mathrm{base}(x_1) \succeq \mathrm{base}(x_2) \succeq \cdots$. Since $(L, \succ)$ is well-founded, there exist $d_0 \ge 0$ and $\ell^* \in L$ such that $\mathrm{base}(x_d) = \ell^*$ for all $d \ge d_0$. Since $(d_0, x_{d_0})$ is rich, its subtree contains some node $(d_s, (m_s, 0^{d_s}))$ with $d_s > d_0$. Following (P-parent) along the path from $(d_0, x_{d_0})$ to $(d_s, (m_s, 0^{d_s}))$ yields $\ell^* = \mathrm{base}(x_{d_0}) \succeq m_s$.
- If $\ell^* \succ m_s$, then $x_{d_s} \in H_{d_s}$ satisfies $x_{d_s} \succ_{d_s} (m_s, 0^{d_s})$, contradicting that $H_{d_s}$ is a $\succ_{d_s}$-antichain.
- If $\ell^* = m_s$, then (P-macron) applied at depth $d_s$ forbids any element of $H_{d_s + 1}$ from having base label $\succeq m_s = \ell^*$, contradicting $\mathrm{base}(x_{d_s + 1}) = \ell^*$.

Both cases give a contradiction, proving the Claim.

By the Claim, choose $D \ge 0$ such that for all $d \ge D$, $h_d^*$ contains no macron letter. By König's Lemma, the infinite finitely branching tree $T$ has an infinite branch $(0, x_0), (1, x_1), (2, x_2), \dots$. For every $d \ge D$, write $x_d = (\ell_d, (w_{d,1}, \dots, w_{d,d}))$ and let $\tilde{x}_d = (\ell_d, (w_{d,1}, \dots, w_{d,D})) \in L_D$. Applying (P-zero) at every depth $d' \in \{D, \dots, d - 1\}$ (none of whose heads $h_{d'}^*$ contain a macron), we have $w_{d, j} = 0$ for all $d \ge D$ and all $D < j \le d$. By (P-parent), for every $d \ge D$, we have $x_d \succ_d x_{d+1}^-$, i.e., either $\ell_d \succ \ell_{d+1}$, or $\ell_d = \ell_{d+1}$ and $(w_{d,1}, \dots, w_{d,d}) >_{\mathrm{lex}} (w_{d+1,1}, \dots, w_{d+1,d})$. Since both tuples vanish on coordinates $D+1, \dots, d$, this implies $(w_{d,1}, \dots, w_{d,D}) >_{\mathrm{lex}} (w_{d+1,1}, \dots, w_{d+1,D})$. Hence $\tilde{x}_D \succ_D \tilde{x}_{D+1} \succ_D \tilde{x}_{D+2} \succ_D \cdots$ is an infinite descending chain in $(L_D, \succ_D)$, contradicting well-foundedness of $(L_D, \succ_D)$. $\blacksquare$

## 5. Compatibility with All Decreasing-Diagram Rules

**Lemma 3.** For every $d \ge 0$, all $s, r \in \mathcal{G}_d$, and all letters $x, y \in L_d \times \{0, 1, 2\}$:
- **(R0)** If $q \in \{x_\succ\}$, then $s\, x\, r \gg_d s\, q\, r$.
- **(R1)** If $\mathrm{acc}(x) = 2$, $\mathrm{acc}(y) = 0$, $q_1 \in \{x_\succ\}$, $q_2 \in \{\{x, y\}_\succ\}$, $q_3 \in \{y_\succ\}$, $u \in \{\varepsilon, y\}$, and $v \in \{\varepsilon, x\}$, then
  $$s\, x\, y\, r \gg_d s\, q_1\, u\, q_2\, v\, q_3\, r.$$
- **(R2a)** If $\mathrm{acc}(x) = 1$, $\mathrm{acc}(y) = 0$, $q_1 \in \{x_\succ\} \cap \{y_\succ\}$, $q_2, q_3 \in \{y_\succ\}$, and $u \in \{\varepsilon, y\}$, then
  $$s\, x\, y\, r \gg_d s\, q_1\, u\, q_2\, x\, q_3\, r.$$
- **(R2a')** If $\mathrm{acc}(x) = 1$, $\mathrm{acc}(y) = 2$, $q_1 \in \{x_\succ\} \cap \{y_\succ\}$, $q_2, q_3 \in \{y_\succ\}$, and $u \in \{\varepsilon, y\}$, then
  $$s\, y\, x\, r \gg_d s\, q_3\, x\, q_2\, u\, q_1\, r.$$
- **(R2b)** If $\mathrm{acc}(x) = 1$, $\mathrm{acc}(y) = 0$, $q_1 \in \{x_\succ\}$, $q_2 \in \{\{x, y\}_\succ\}$, and $u \in \{\varepsilon, y\}$, then
  $$s\, x\, y\, r \gg_d s\, q_1\, u\, q_2\, r.$$
- **(R2b')** If $\mathrm{acc}(x) = 1$, $\mathrm{acc}(y) = 2$, $q_1 \in \{x_\succ\}$, $q_2 \in \{\{x, y\}_\succ\}$, and $u \in \{\varepsilon, y\}$, then
  $$s\, y\, x\, r \gg_d s\, q_2\, u\, q_1\, r.$$

**Proof.** We prove each item by induction on the length of the left-hand side (over all $d \ge 0$ simultaneously). Note two elementary facts used throughout:
- **Tag monotonicity:** For any $m \ge 0$, $0 \le j \le m$, and letters $a, b \in \mathcal{G}_d$, if $\mathrm{lbl}(a) \succ_d \mathrm{lbl}(b)$, then $\mathrm{lbl}(\mathrm{tag}_{m, j_1}(a)) \succ_{d+1} \mathrm{lbl}(\mathrm{tag}_{m, j_2}(b))$ for *all* $0 \le j_1, j_2 \le m$ (because $\succ_{d+1}$ compares the first $d+1$ components, i.e., $\succ_d$, before the new last coordinate).
- **Adjacent-swap inversion drop:** For any strings $A, B \in \mathcal{G}_d$ and letters $x, y$ with $\mathrm{acc}(x) > \mathrm{acc}(y)$, we have $\mathrm{ms}(A\, x\, y\, B) = \mathrm{ms}(A\, y\, x\, B)$ and $\mathrm{inv}(A\, x\, y\, B) = \mathrm{inv}(A\, y\, x\, B) + 1$ (pairs inside $A$, inside $B$, between $A$ and $B$, or between $A \cup B$ and $\{x, y\}$ are unchanged; the pair $\{x, y\}$ drops from $1$ inversion to $0$).

Also note a **domination observation**: whenever a multiset $M'$ is obtained from a multiset $M$ by removing a nonempty subset $K \subseteq M$ and adding finitely many elements each strictly $\succ_d$-below some element of $K$, we have $M \;(\succ_d)_{\mathrm{mul}}\; M'$. And if a subset $S_{\mathrm{unc}} \subseteq h_d(\mathrm{LHS})$ remains present in $\mathrm{RHS}$ while every newly introduced letter in $\mathrm{RHS}$ is strictly $\succ_d$-below some element of $h_d(\mathrm{LHS})$, then: (i) every element of $S_{\mathrm{unc}}$ stays $\succ_d$-maximal in $\mathrm{RHS}$ (since $h_d(\mathrm{LHS})$ is an antichain, no added letter can beat an element of $S_{\mathrm{unc}}$ by transitivity); and (ii) every element of $h_d(\mathrm{RHS}) \setminus S_{\mathrm{unc}}$ is either a newly added letter or a letter of $s, r$ that was non-maximal in $\mathrm{LHS}$ and blocked only by elements of $h_d(\mathrm{LHS}) \setminus S_{\mathrm{unc}}$ (hence strictly $\succ_d$-below some element of $h_d(\mathrm{LHS}) \setminus S_{\mathrm{unc}}$).

*(R0):* Let $L = s\, x\, r$, $R = s\, q\, r$.
- If $x$ is maximal in $L$: take $S_{\mathrm{unc}} = h_d(L) \setminus \{x\}$ (leaving $K = \{x\}$). Every element of $q$ is $\prec_d x$, so every element of $h_d(R) \setminus S_{\mathrm{unc}}$ is $\prec_d x$. Thus $\mathrm{ms}(h_d(L)) \;(\succ_d)_{\mathrm{mul}}\; \mathrm{ms}(h_d(R))$ and $L \gg_d R$ by clause (1).
- If $x$ is non-maximal in $L$: some $z \in h_d(L)$ (lying in $s$ or $r$) satisfies $z \succ_d x$, hence $z \succ_d a$ for all $a \in q$ by transitivity. So $h_d(R) = h_d(L)$ (exact same maximal positions in $s$ and $r$). Thus $x$ sits in some interstitial substring $p_{r, j}$ of a single block $r$, and replacing $x$ by $q$ replaces $\mathrm{tag}_{m_r, j}(x)$ by $\mathrm{tag}_{m_r, j}(q)$ in $U_r$. By tag monotonicity, $\mathrm{tag}_{m_r, j}(q) \in \{\mathrm{tag}_{m_r, j}(x)_\succ\}$ in $\mathcal{G}_{d+1}$. Since $|U_r(L)| < |L|$, IH (R0) yields $U_r(L) \gg_{d+1} U_r(R)$, while all other blocks are unchanged, so $L \gg_d R$ by clause (3).

*(R1):* Let $L = s\, x\, y\, r$, $R = s\, q_1\, u\, q_2\, v\, q_3\, r$. We distinguish four cases on maximality of $x, y$ in $L$:
1. *Both $x$ and $y$ are maximal in $L$:* Note that $x, y$ are adjacent in $h_d(L)$ and every letter in $q_1, q_2, q_3$ is $\prec_d x$ or $\prec_d y$.
   - If $u = y$ and $v = x$: both $x$ and $y$ remain in $R$, blocking all letters of $q_1, q_2, q_3$ and all non-maximal letters of $s, r$. Hence $h_d(R)$ is obtained from $h_d(L)$ by swapping the adjacent pair $(x, y) \mapsto (y, x)$. Since $\mathrm{acc}(x) = 2 > 0 = \mathrm{acc}(y)$, $\mathrm{ms}$ ties and $\mathrm{inv}$ drops by $1$, giving $L \gg_d R$ by clause (2).
   - If $u = y$ and $v = \varepsilon$: remove $K = \{x\}$ (keeping $S_{\mathrm{unc}} = h_d(L) \setminus \{x\}$). Any newly maximal letter in $R$ cannot be $\prec_d y$ (since $y \in S_{\mathrm{unc}}$ stays in $R$), so it must be $\prec_d x$ (whether from $q_1$, $q_2$, or unmasked from $s, r$; no element of $q_3$ can be maximal since $q_3 \in \{y_\succ\}$). Thus $\mathrm{ms}(h_d(L)) \;(\succ_d)_{\mathrm{mul}}\; \mathrm{ms}(h_d(R))$.
   - If $u = \varepsilon$ and $v = x$: symmetrically, remove $K = \{y\}$; every newly maximal letter is $\prec_d y$, so $\mathrm{ms}$ strictly decreases.
   - If $u = \varepsilon$ and $v = \varepsilon$: remove $K = \{x, y\}$; every newly maximal letter is $\prec_d x$ or $\prec_d y$, so $\mathrm{ms}$ strictly decreases.
2. *Only $x$ is maximal in $L$ (not $y$):* There exists $z \in h_d(L)$ with $z \succ_d y$ (possibly $z = x$).
   - If $v = \varepsilon$: remove $K = \{x\}$. If $z = x$, then $x \succ_d y$, so $u$, $q_1$, $q_2$, $q_3$, and every letter unmasked from $s, r$ are all $\prec_d x$. If $z \neq x$, then $z \in S_{\mathrm{unc}}$ remains in $R$, blocking $u$ and everything $\prec_d y$, so every newly maximal letter is $\prec_d x$. In both subcases $\mathrm{ms}$ strictly decreases.
   - If $v = x$: both $x$ and $z$ remain in $R$, so $h_d(R) = h_d(L)$ (the position of $x$ retains $x$; all letters in $q_1, u, q_2, q_3$ are blocked by $x$ or $z$). Since $\mathrm{acc}(x) = 2$ (acute), $x$ separates two distinct macron blocks: $B_L$ (immediately left of $x$) and $B_R$ (immediately right of $x$), and $B_R$ precedes $B_L$ in the canonical order $\pi(\mathrm{nm}(L))$. In $B_R$, $y$ sits at the start of $p_{r_R, 0}$ and is replaced by $q_3 \in \{y_\succ\}$ (all other blocks strictly before $B_R$ are untouched; $B_L$ is shifted after $B_R$). By tag monotonicity and IH (R0) at depth $d + 1$ on $U_{r_R}(L)$ (length $< |L|$), $U_{r_R}(L) \gg_{d+1} U_{r_R}(R)$, so $L \gg_d R$ by clause (3).
3. *Only $y$ is maximal in $L$ (not $x$):* Exact mirror of case (2). When $u = \varepsilon$, $\mathrm{ms}$ drops. When $u = y$, $h_d(R) = h_d(L)$, and since $\mathrm{acc}(y) = 0$ (grave), block $B_L$ (ending with $x$ replaced by $q_1 \in \{x_\succ\}$) strictly precedes $B_R$ in $\pi(\mathrm{nm}(L))$; all blocks before $B_L$ are unchanged, so IH (R0) at depth $d + 1$ gives $U_{r_L}(L) \gg_{d+1} U_{r_L}(R)$ and hence $L \gg_d R$ by clause (3).
4. *Neither $x$ nor $y$ is maximal in $L$:* Some $z_1, z_2 \in h_d(L)$ (in $s, r$) satisfy $z_1 \succ_d x$ and $z_2 \succ_d y$, so $h_d(R) = h_d(L)$. The pair $x\, y$ lies inside a single interstitial substring $p_{r, j}$ of a single block $r$ and is replaced in place by $q_1\, u\, q_2\, v\, q_3$. By tag monotonicity, $\mathrm{tag}_{m_r, j}(q_1) \in \{\mathrm{tag}_{m_r, j}(x)_\succ\}$, $\mathrm{tag}_{m_r, j}(q_2) \in \{\{\mathrm{tag}_{m_r, j}(x), \mathrm{tag}_{m_r, j}(y)\}_\succ\}$, $\mathrm{tag}_{m_r, j}(q_3) \in \{\mathrm{tag}_{m_r, j}(y)_\succ\}$, and accents are preserved, so IH (R1) at depth $d + 1$ gives $U_r(L) \gg_{d+1} U_r(R)$ and hence $L \gg_d R$ by clause (3).

*(R2a):* Let $L = s\, x\, y\, r$, $R = s\, q_1\, u\, q_2\, x\, q_3\, r$. Note every letter of $q_1, q_2, q_3$ lies in $\{y_\succ\}$, and $q_1 \in \{x_\succ\}$ as well. Four cases:
1. *Both $x$ and $y$ maximal:* If $u = \varepsilon$, remove $K = \{y\}$ ($x$ remains in $R$, every letter in $q_1, q_2, q_3$ is $\prec_d y$, and any unmasked letter in $s, r$ was blocked by $y$), so $\mathrm{ms}$ strictly decreases. If $u = y$, $h_d(R)$ swaps the adjacent pair $(x, y) \mapsto (y, x)$; since $\mathrm{acc}(x) = 1 > 0 = \mathrm{acc}(y)$, $\mathrm{ms}$ ties and $\mathrm{inv}$ drops by $1$.
2. *Only $x$ maximal (not $y$):* Some $z \in h_d(L)$ satisfies $z \succ_d y$ (possibly $z = x$). Both $x$ and $z$ stay in $R$, blocking all of $q_1, u, q_2, q_3$, so $h_d(R) = h_d(L)$. Because $\mathrm{acc}(x) = 1$ (macron), $x$ lies *inside* a single macron block $r$, separating two consecutive interstitial substrings $p_{r, j-1}$ and $p_{r, j}$ (with $1 \le j \le m_r$). In $L$, $y$ is the first letter of $p_{r, j}$ (receiving tag $\mathrm{tag}_{m_r, j}(y)$ with new last coordinate $j$). In $R$, $p_{r, j-1}$ gains the suffix $q_1\, u\, q_2$ (tagged with $j-1$ for grave $u = y$, giving new last coordinate $j - 1 < j$!) and $y$ in $p_{r, j}$ is replaced by $q_3$ (tagged with $m_r, j$). Hence in $U_r$, the single letter $\mathrm{tag}_{m_r, j}(y)$ is replaced by
   $$Q = \mathrm{tag}_{m_r, j-1}(q_1) \cdot \mathrm{tag}_{m_r, j-1}(u) \cdot \mathrm{tag}_{m_r, j-1}(q_2) \cdot \mathrm{tag}_{m_r, j}(q_3).$$
   By tag monotonicity, every letter in $\mathrm{tag}_{m_r, j-1}(q_1)$, $\mathrm{tag}_{m_r, j-1}(q_2)$, $\mathrm{tag}_{m_r, j}(q_3)$ is strictly $\succ_{d+1}$-below $\mathrm{tag}_{m_r, j}(y)$. If $u = y$, then $\mathrm{tag}_{m_r, j-1}(y)$ has the exact same $\mathcal{G}_d$-label as $\mathrm{tag}_{m_r, j}(y)$ and strictly smaller last weight coordinate $j - 1 < j$, so $\mathrm{tag}_{m_r, j}(y) \succ_{d+1} \mathrm{tag}_{m_r, j-1}(y)$ as well! Thus $Q \in \{\mathrm{tag}_{m_r, j}(y)_\succ\}$, so IH (R0) at depth $d + 1$ yields $U_r(L) \gg_{d+1} U_r(R)$, while all other blocks are unchanged, giving $L \gg_d R$.
3. *Only $y$ maximal (not $x$):* Some $z \in h_d(L)$ satisfies $z \succ_d x$ (possibly $z = y$).
   - If $u = \varepsilon$: remove $K = \{y\}$ (keeping $S_{\mathrm{unc}} = h_d(L) \setminus \{y\}$). If $z = y$, then $y \succ_d x$, so $q_1, x, q_2, q_3$ and every letter unmasked from $s, r$ are all $\prec_d y$; if $z \neq y$, then $z \in S_{\mathrm{unc}}$ stays in $R$ and blocks $x$ (while $q_1, q_2, q_3 \in \{y_\succ\}$). In both subcases every newly maximal letter in $R$ is $\prec_d y$, so $\mathrm{ms}(h_d(L)) \;(\succ_d)_{\mathrm{mul}}\; \mathrm{ms}(h_d(R))$ and $L \gg_d R$ by clause (1).
   - If $u = y$: both $y$ and $z$ stay in $R$, blocking $q_1, x, q_2, q_3$, so $h_d(R) = h_d(L)$. Because $\mathrm{acc}(y) = 0$ (grave), block $B_L$ (ending with $x$ replaced by $q_1 \in \{x_\succ\} \cap \{y_\succ\} \subseteq \{x_\succ\}$) strictly precedes $B_R$ in $\pi(\mathrm{nm}(L))$, and all blocks before $B_L$ are unchanged. By tag monotonicity and IH (R0) at depth $d + 1$, $U_{r_L}(L) \gg_{d+1} U_{r_L}(R)$, giving $L \gg_d R$.
4. *Neither maximal:* $h_d(R) = h_d(L)$, $x\, y$ lies in a single $p_{r, j}$, and IH (R2a) at depth $d + 1$ with tag monotonicity gives $U_r(L) \gg_{d+1} U_r(R)$, hence $L \gg_d R$.

*(R2a'):* Exact mirror of (R2a). Let $L = s\, y\, x\, r$, $R = s\, q_3\, x\, q_2\, u\, q_1\, r$.
1. *Both maximal:* If $u = \varepsilon$, remove $K = \{y\}$, $\mathrm{ms}$ drops. If $u = y$, swap $(y, x) \mapsto (x, y)$; since $\mathrm{acc}(y) = 2 > 1 = \mathrm{acc}(x)$, $\mathrm{inv}$ drops by $1$.
2. *Only $x$ maximal:* $h_d(R) = h_d(L)$, and $x$ separates $p_{r, j-1}$ and $p_{r, j}$ inside block $r$. Since $\mathrm{acc}(y) = 2$ (acute), $y$ at the end of $p_{r, j-1}$ has last weight coordinate $m_r - (j - 1)$, whereas $u = y$ placed at the start of $p_{r, j}$ has last weight coordinate $m_r - j < m_r - (j - 1)$! Thus $\mathrm{tag}_{m_r, j-1}(y)$ is replaced in $U_r$ by $\mathrm{tag}_{m_r, j-1}(q_3)\,\mathrm{tag}_{m_r, j}(q_2)\,\mathrm{tag}_{m_r, j}(u)\,\mathrm{tag}_{m_r, j}(q_1) \in \{\mathrm{tag}_{m_r, j-1}(y)_\succ\}$, and IH (R0) at depth $d + 1$ gives $U_r(L) \gg_{d+1} U_r(R)$.
3. *Only $y$ maximal:* Some $z \in h_d(L)$ satisfies $z \succ_d x$ (possibly $z = y$).
   - If $u = \varepsilon$: remove $K = \{y\}$ (keeping $S_{\mathrm{unc}} = h_d(L) \setminus \{y\}$). Exactly as in (R2a) Case 3, whether $z = y$ or $z \neq y$, every newly maximal letter in $R$ is $\prec_d y$, so $\mathrm{ms}(h_d(L)) \;(\succ_d)_{\mathrm{mul}}\; \mathrm{ms}(h_d(R))$ and $L \gg_d R$ by clause (1).
   - If $u = y$: both $y$ and $z$ stay in $R$, so $h_d(R) = h_d(L)$, and since $\mathrm{acc}(y) = 2$ (acute), block $B_R$ (starting with $x$ replaced by $q_1 \in \{x_\succ\} \cap \{y_\succ\} \subseteq \{x_\succ\}$) strictly precedes $B_L$ in $\pi(\mathrm{nm}(L))$, with all blocks before $B_R$ unchanged; IH (R0) at depth $d + 1$ gives $U_{r_R}(L) \gg_{d+1} U_{r_R}(R)$.
4. *Neither maximal:* IH (R2a') at depth $d + 1$ with tag monotonicity gives $U_r(L) \gg_{d+1} U_r(R)$.

*(R2b) and (R2b'):* Identical to (R1) with $v = \varepsilon$ and $q_3 = \varepsilon$ (and, for (R2b'), mirrored with $\mathrm{acc}(y) = 2$ replacing $\mathrm{acc}(y) = 0$):
- In case (1) (both maximal), $x$ is deleted, so $\mathrm{ms}$ strictly decreases (regardless of $\mathrm{acc}(x) = 1$).
- In case (2) (only $x$ maximal), $x$ is deleted, so $\mathrm{ms}$ strictly decreases (regardless of $\mathrm{acc}(x) = 1$).
- In case (3) (only $y$ maximal), if $u = \varepsilon$, $\mathrm{ms}$ drops; if $u = y$, then $h_d(R) = h_d(L)$, and for (R2b) ($\mathrm{acc}(y) = 0$) block $B_L$ precedes $B_R$ with $x$ replaced by $q_1 \in \{x_\succ\}$, while for (R2b') ($\mathrm{acc}(y) = 2$) block $B_R$ precedes $B_L$ with $x$ replaced by $q_1 \in \{x_\succ\}$; in both cases IH (R0) at depth $d + 1$ gives $L \gg_d R$.
- In case (4) (neither maximal), IH (R2b) / (R2b') at depth $d + 1$ with tag monotonicity gives $L \gg_d R$. $\square$

## 6. Main Theorem (Consequence for Church–Rosser Modulo)

**Theorem 4.** Let $(L, \succ)$ be any well-founded strict partial order. Then $\gg^g = \gg_0$ is a polynomial-time computable, well-founded strict partial order on Greek strings $\overline{L}$ satisfying (R0), (R1), (R2a), (R2a'), (R2b), and (R2b') for all $\ell, m \in L$ and all $s, r \in \overline{L}$, and restricting on French strings to coincide identically with `»ilpo` from Section 4.2 (under the canonical Footnote 8 argument order $\pi$).

In particular, $\gg^g$ directly establishes **Theorem 31** of Felgenhauer–van Oostrom (*RTA 2013*, p. 186): if $(\to_\ell)_{\ell \in L}$ and $(\mathrel{\vdash\!\!\dashv}_\ell)_{\ell \in L}$ (each $\mathrel{\vdash\!\!\dashv}_\ell$ symmetric) satisfy
$$\leftarrow_\ell \cdot \to_m \;\subseteq\; \stackrel{*}{\Longleftrightarrow}_{\vee\ell} \cdot \stackrel{=}{\to}_m \cdot \stackrel{*}{\Longleftrightarrow}_{\vee\ell, m} \cdot \stackrel{=}{\leftarrow}_\ell \cdot \stackrel{*}{\Longleftrightarrow}_{\vee m}$$
and
$$\mathrel{\vdash\!\!\dashv}_\ell \cdot \to_m \;\subseteq\; \bigl(\stackrel{*}{\Longleftrightarrow}_{\vee\ell \cap \vee m} \cdot \stackrel{=}{\to}_m \cdot \stackrel{*}{\Longleftrightarrow}_{\vee m} \cdot \mathrel{\vdash\!\!\dashv}_\ell \cdot \stackrel{*}{\Longleftrightarrow}_{\vee m}\bigr) \cup \bigl(\stackrel{*}{\Longleftrightarrow}_{\vee\ell} \cdot \stackrel{=}{\to}_m \cdot \stackrel{*}{\Longleftrightarrow}_{\vee\ell, m}\bigr)$$
for all $\ell, m \in L$, then $\to_L$ is Church–Rosser modulo $\mathrel{\vdash\!\!\dashv}_L$.

**Proof.** Combine Lemma 1, Theorem 2, and Lemma 3. For Theorem 31, observe that by symmetry of $\mathrel{\vdash\!\!\dashv}_\ell$, taking the relational inverse of the second inclusion yields
$$\leftarrow_m \cdot \mathrel{\vdash\!\!\dashv}_\ell \;\subseteq\; \bigl(\stackrel{*}{\Longleftrightarrow}_{\vee m} \cdot \mathrel{\vdash\!\!\dashv}_\ell \cdot \stackrel{*}{\Longleftrightarrow}_{\vee m} \cdot \stackrel{=}{\leftarrow}_m \cdot \stackrel{*}{\Longleftrightarrow}_{\vee\ell \cap \vee m}\bigr) \cup \bigl(\stackrel{*}{\Longleftrightarrow}_{\vee\ell, m} \cdot \stackrel{=}{\leftarrow}_m \cdot \stackrel{*}{\Longleftrightarrow}_{\vee\ell}\bigr)$$
for all $\ell, m \in L$. Any conversion between two objects that is not yet a valley of shape $\stackrel{*}{\to} \cdot \stackrel{*}{\mathrel{\vdash\!\!\dashv}} \cdot \stackrel{*}{\leftarrow}$ has an interpretation in $\overline{L}$ whose accent sequence is not weakly increasing in $\{0, 1, 2\}$, so it contains an adjacent pair of accents in $\{(2, 0), (1, 0), (2, 1)\}$, i.e., a local peak $\acute{\ell}\grave{m}$, a cliff $\bar{\ell}\grave{m}$, or a reverse cliff $\acute{m}\bar{\ell}$. Replacing that local peak or cliff by the corresponding joining conversion strictly decreases the interpretation under $\gg^g$ by Lemma 3 ((R1), (R2a)/(R2b), or (R2a')/(R2b')). By Theorem 2 (well-foundedness of $\gg^g$), this process terminates in a valley conversion $\stackrel{*}{\to}_L \cdot \stackrel{*}{\mathrel{\vdash\!\!\dashv}}_L \cdot \stackrel{*}{\leftarrow}_L$ between the same endpoints. Corollaries 32 and 33 follow immediately as special cases. $\blacksquare$

## 7. Computational Verification Summary

See [verify.py](verify.py) (zero floats, pure integer/tuple/frozenset/dict/string arithmetic, Python 3.9+ compatible, AST self-audited). It verifies:
1. Irreflexivity, asymmetry, and transitivity of $\gg^g$ on full pools of small Greek strings over 5 distinct posets (total order on 3 labels, diamond on 4 labels, disjoint pair of chains on 4 labels, crown $C_4$, empty order on 3 labels).
2. All 6 decreasing-diagram rules (R0, R1, R2a, R2a', R2b, R2b') with exhaustive short contexts and replacements across those 5 posets.
3. Exact step-by-step decrease of Example 26 from *RTA 2013* (p. 185, with $m \succ \ell \succ \kappa$), plus targeted stress sequences (`ḱ l̄ m̀ → ḱ m̀ l̄ → m̀ ḿ ḱ l̄ → m̀ ḿ l̄ ḱ → m̀ l̄ ḿ ḱ`, `l̄ m̀ → r̄ m̀ l̄`, `ĺ m̀ → p̀ m̀ ĺ`, `ĺ q̀ l̄ m̀ → p̀ q̀ ĺ l̄ m̀`, `ḿ l̄ → l̄ ḿ r̀`).
4. Explicit verification of the Section 1 obstruction (uncontracted `»ilpo` fails for both fixed argument orders on $\bar{\ell}(t_0, t_1)$).
5. Verification that on French strings, $\gg^g$ coincides identically with `»ilpo` from Section 4.2 (under the canonical Footnote 8 argument order $\pi$).
6. Verification of the well-foundedness tree invariants (P-parent, P-macron, P-zero) on all transitions observed during recursive evaluation.
