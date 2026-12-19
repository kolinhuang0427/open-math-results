# Disproof of ECCC TR05-063 Conjecture 9.1 (Rev #2 Conjecture 30): The Sorted Sequence Is Not the Worst Case for Smoothed BST Height

**Target:** ECCC TR05-063 (Bodo Manthey and Rüdiger Reischuk, *"Smoothed Analysis of the Height of Binary Search Trees"*, June 2005), §9, Conjecture 9.1, p. 30; unchanged in Revision #2 (Sept 29, 2006), Conjecture 30, p. 29 (published *ISAAC 2005*, `DOI:10.1007/11602613_49`, and *Theor. Comput. Sci.* 378(3):483–492, 2007, `DOI:10.1016/j.tcs.2007.02.035`):
> **Conjecture 9.1.** *For all $p \in [0, 1]$, all $n \in \mathbb{N}$, and every sequence $\sigma$ of length $n$,*
> $$\operatorname{height\text{-}perm}_p(\sigma) \le \operatorname{height\text{-}perm}_p(\sigma_{\mathrm{sort}}^n) \quad\text{and}\quad \operatorname{height\text{-}alter}_p(\sigma) \le \operatorname{height\text{-}alter}_p(\sigma_{\mathrm{sort}}^n).$$

*(Note: In TR05-063, $\operatorname{height\text{-}perm}_p(\sigma)$ and $\operatorname{height\text{-}alter}_p(\sigma)$ already denote expectations; Rev #2 writes $\mathbb{E}[\operatorname{height\text{-}perm}_p(\sigma)]$ and $\mathbb{E}[\operatorname{height\text{-}alter}_p(\sigma)]$.)*

---

## Main Theorem

**Theorem 1 (Disproof of Conjecture 9.1 / Rev #2 Conjecture 30).** Both inequalities of Conjecture 9.1 are **false** for every $n \ge 4$. Specifically:
1. **Exact all-$p$ counterexample at minimum length $n = 4$:** Let $\sigma_{\mathrm{sort}}^4 = (1, 2, 3, 4)$ and $\sigma^* = (1, 4, 2, 3)$. For **every** $p \in (0, 1)$:
   - *(Partial permutations)*
     $$\operatorname{height\text{-}perm}_p(\sigma^*) - \operatorname{height\text{-}perm}_p(\sigma_{\mathrm{sort}}^4) \;=\; \frac{1}{2} p^2(1-p)^2 + \frac{1}{3} p^3(1-p) \;=\; \frac{p^2(1-p)(3-p)}{6} \;>\; 0.$$
   - *(Partial alterations, fresh values $\mathrm{Uniform}\bigl[\tfrac{1}{2}, n + \tfrac{1}{2}\bigr)$)*
     $$\operatorname{height\text{-}alter}_p(\sigma^*) - \operatorname{height\text{-}alter}_p(\sigma_{\mathrm{sort}}^4) \;=\; \frac{1}{4} p(1-p)^3 + \frac{3}{8} p^2(1-p)^2 + \frac{1}{8} p^3(1-p) \;=\; \frac{p(1-p)(2-p)}{8} \;>\; 0.$$
   - *(Parenthetical alteration variant, fresh values $\mathrm{Uniform}[0, n+1)$)*
     $$\operatorname{height\text{-}alter}_p^{[0,n+1)}(\sigma^*) - \operatorname{height\text{-}alter}_p^{[0,n+1)}(\sigma_{\mathrm{sort}}^4) \;=\; \frac{4}{25} p^2(1-p)^2 + \frac{2}{25} p^3(1-p) \;=\; \frac{2p^2(1-p)(2-p)}{25} \;>\; 0.$$
2. **Infinite family (every $n \ge 4$):** Define the *zigzag permutation* $zz_n \in S_n$ recursively by $zz_1 = (1)$ and, for $n \ge 2$,
   $$zz_n := \bigl(1,\; n + 1 - zz_{n-1}\bigr)$$
   (meaning $zz_n[1] = 1$ and $zz_n[i] = n + 1 - zz_{n-1}[i-1]$ for $2 \le i \le n$; explicitly, $zz_n = (1, n, 2, n-1, 3, n-2, \dots)$, with $zz_4 = \sigma^*$). Then $\operatorname{height}(zz_n) = n$ and for **every** $n \ge 4$:
   - There exists $\varepsilon_n > 0$ such that $\operatorname{height\text{-}perm}_p(zz_n) > \operatorname{height\text{-}perm}_p(\sigma_{\mathrm{sort}}^n)$ for all $p \in (0, \varepsilon_n)$ (via the exact $p^2(1-p)^{n-2}$ coefficient $n - 3 > 0$).
   - There exists $\varepsilon'_n > 0$ such that $\operatorname{height\text{-}alter}_p(zz_n) > \operatorname{height\text{-}alter}_p(\sigma_{\mathrm{sort}}^n)$ for all $p \in (0, \varepsilon'_n)$ (via the exact $p(1-p)^{n-1}$ coefficient $\frac{n-2}{2n} > 0$).

*(Moreover, $n = 4$ is the exact minimum length for a counterexample: for $n \in \{1, 2, 3\}$, every $\sigma \in S_n$ satisfies both inequalities with equality for $\sigma = (1, 3, 2)$ and $\sigma_{\mathrm{sort}}^3$.)*

---

## Section 1. Definitions (`TR05-063` §3, Rev #2 §3.1–3.2)

- For a sequence $\sigma = (\sigma_1, \dots, \sigma_n)$ of distinct real numbers, the BST $T(\sigma)$ has root $\sigma_1$, left subtree $T(\sigma_<)$ (subsequence of elements $<\sigma_1$), and right subtree $T(\sigma_>)$ (subsequence of elements $>\sigma_1$). Its height $\operatorname{height}(\sigma)$ is the number of nodes on a longest root-to-leaf path (with $\operatorname{height}(\emptyset) = 0$ and $\operatorname{height}((x)) = 1$).
- Notice order-isomorphism invariance: any strictly increasing map preserves $\operatorname{height}$, and any strictly decreasing map swaps left/right subtrees at every node and therefore also preserves $\operatorname{height}$.
- Let $M_p^n \subseteq [n]$ include each position $i \in [n]$ independently with probability $p$.
  - **Partial permutation** $\Pi(\sigma, \mu)$: choose a permutation $\pi$ of $\mu$ uniformly at random, set $\sigma'_{\pi(i)} = \sigma_i$ for $i \in \mu$ and $\sigma'_i = \sigma_i$ for $i \notin \mu$. Thus
    $$\operatorname{height\text{-}perm}_p(\sigma) = \sum_{k=0}^n p^k (1-p)^{n-k} \sum_{\substack{\mu \subseteq [n] \\ |\mu|=k}} \mathbb{E}\bigl[\operatorname{height}(\Pi(\sigma, \mu))\bigr].$$
  - **Partial alteration** (Rev #2 §3.2): replace each $\sigma_i$ ($i \in \mu$) independently with a fresh real number drawn uniformly from $\bigl[\tfrac{1}{2}, n + \tfrac{1}{2}\bigr)$ (all entries distinct a.s.). Given $\mu$, the $k = |\mu|$ fresh values fall independently into the $n - k + 1$ open intervals formed by the $n - k$ sorted unmarked values inside $\bigl[\tfrac{1}{2}, n + \tfrac{1}{2}\bigr)$ with probabilities proportional to interval lengths, and any subset of fresh values landing in the same interval is uniformly randomly ordered.

---

## Section 2. Exact Proof of Part 1 ($n = 4$, All $p \in (0, 1)$)

Write $\sigma_{\mathrm{sort}}^4 = (1, 2, 3, 4)$ and $\sigma^* = (1, 4, 2, 3)$. Let $C_k(\sigma) := \sum_{|\mu|=k} \mathbb{E}[\operatorname{height}(\sigma' \mid M_p^4 = \mu)]$.

### 2.1 Partial Permutations at $n = 4$
- **$k = 0$:** $\operatorname{height}(1,2,3,4) = 4$ and $\operatorname{height}(1,4,2,3) = 4$ (path $1 \to_R 4 \to_L 2 \to_R 3$), so $C_0(\sigma^*) = C_0(\sigma_{\mathrm{sort}}^4) = 4$.
- **$k = 1$:** Permuting a singleton $\mu = \{i\}$ leaves $\sigma$ unchanged, so $C_1(\sigma^*) = C_1(\sigma_{\mathrm{sort}}^4) = 4 \cdot 4 = 16$.
- **$k = 2$:** Each $\mu = \{i, j\}$ ($i < j$) leaves $\sigma$ unchanged with probability $\tfrac{1}{2}$ (height $4$) and swaps positions $(i, j)$ with probability $\tfrac{1}{2}$:

  | $\mu = \{i,j\}$ | $\operatorname{swap}(\sigma_{\mathrm{sort}}^4, i, j)$ | $\operatorname{ht}$ | $\operatorname{swap}(\sigma^*, i, j)$ | $\operatorname{ht}$ |
  |---|---|---|---|---|
  | $\{1,2\}$ | $(2,1,3,4)$ | $3$ | $(4,1,2,3)$ | $4$ |
  | $\{1,3\}$ | $(3,2,1,4)$ | $3$ | $(2,4,1,3)$ | $3$ |
  | $\{1,4\}$ | $(4,2,3,1)$ | $3$ | $(3,4,2,1)$ | $3$ |
  | $\{2,3\}$ | $(1,3,2,4)$ | $3$ | $(1,2,4,3)$ | $4$ |
  | $\{2,4\}$ | $(1,4,3,2)$ | $4$ | $(1,3,2,4)$ | $3$ |
  | $\{3,4\}$ | $(1,2,4,3)$ | $4$ | $(1,4,3,2)$ | $4$ |
  | **Sum** | | **$20$** | | **$21$** |

  Thus $C_2(\sigma_{\mathrm{sort}}^4) = \tfrac{1}{2}(24 + 20) = 22$ and $C_2(\sigma^*) = \tfrac{1}{2}(24 + 21) = \tfrac{45}{2}$, giving $C_2(\sigma^*) - C_2(\sigma_{\mathrm{sort}}^4) = \tfrac{1}{2}$.
- **$k = 3$:** For each of the 4 choices of the single unmarked position $i \in \{1,2,3,4\}$, we average $\operatorname{height}$ over all $3! = 6$ permutations of the other 3 elements:
  - $i = 1$: unmarked value is $1$ for both $\sigma_{\mathrm{sort}}^4$ and $\sigma^*$. The root is $1$, and the right subtree is a uniform random permutation of $\{2,3,4\}$: heights are $(3,3,2,2,3,3)$, sum $16$, so $\text{sum} = 6 + 16 = 22$ for both!
  - $i = 2$:
    - $\sigma_{\mathrm{sort}}^4$ keeps $\sigma_2 = 2$: $(1,2,3,4):4,\ (1,2,4,3):4,\ (3,2,1,4):3,\ (3,2,4,1):3,\ (4,2,1,3):3,\ (4,2,3,1):3$ → sum **$20$**.
    - $\sigma^*$ keeps $\sigma_2 = 4$: $(1,4,2,3):4,\ (1,4,3,2):4,\ (2,4,1,3):3,\ (2,4,3,1):3,\ (3,4,1,2):3,\ (3,4,2,1):3$ → sum **$20$**.
  - $i = 3$:
    - $\sigma_{\mathrm{sort}}^4$ keeps $\sigma_3 = 3$: $(1,2,3,4):4,\ (1,4,3,2):4,\ (2,1,3,4):3,\ (2,4,3,1):3,\ (4,1,3,2):4,\ (4,2,3,1):3$ → sum **$21$**.
    - $\sigma^*$ keeps $\sigma_3 = 2$: $(1,3,2,4):3,\ (1,4,2,3):4,\ (3,1,2,4):3,\ (3,4,2,1):3,\ (4,1,2,3):4,\ (4,3,2,1):4$ → sum **$21$**.
  - $i = 4$:
    - $\sigma_{\mathrm{sort}}^4$ keeps $\sigma_4 = 4$: $(1,2,3,4):4,\ (1,3,2,4):3,\ (2,1,3,4):3,\ (2,3,1,4):3,\ (3,1,2,4):3,\ (3,2,1,4):3$ → sum **$19$**.
    - $\sigma^*$ keeps $\sigma_4 = 3$: $(1,2,4,3):4,\ (1,4,2,3):4,\ (2,1,4,3):3,\ (2,4,1,3):3,\ (4,1,2,3):4,\ (4,2,1,3):3$ → sum **$21$**.
  - Summing over $i = 1, 2, 3, 4$: $C_3(\sigma_{\mathrm{sort}}^4) = (22 + 20 + 21 + 19)/6 = \tfrac{82}{6} = \tfrac{41}{3}$ and $C_3(\sigma^*) = (22 + 20 + 21 + 21)/6 = \tfrac{84}{6} = 14$, giving $C_3(\sigma^*) - C_3(\sigma_{\mathrm{sort}}^4) = \tfrac{1}{3}$.
- **$k = 4$:** Both permute all $4$ elements uniformly at random, so $C_4(\sigma^*) = C_4(\sigma_{\mathrm{sort}}^4) = \tfrac{10}{3}$.

Summing over $k = 0, \dots, 4$:
$$\operatorname{height\text{-}perm}_p(\sigma^*) - \operatorname{height\text{-}perm}_p(\sigma_{\mathrm{sort}}^4) = \frac{1}{2} p^2(1-p)^2 + \frac{1}{3} p^3(1-p) = \frac{p^2(1-p)(3-p)}{6} > 0 \quad \forall\, p \in (0, 1).$$

### 2.2 Partial Alterations at $n = 4$ (Exact Rational Computation)
With values $\sigma_i \in \{1, 2, 3, 4\}$ and fresh values drawn i.i.d. from $\mathrm{Uniform}\bigl[\tfrac{1}{2}, \tfrac{9}{2}\bigr)$ (equivalently, shifting by $-\tfrac{1}{2}$, values $\sigma_i - \tfrac{1}{2}$ in $[0, 4)$), exact rational integration over all subsets $\mu \subseteq [4]$, all gap assignments of the marked elements, and all relative orderings within each gap yields (all coefficients independently verified in [`verify.py`](verify.py)):

- $C_0(\sigma_{\mathrm{sort}}^4) = 4$, $C_0(\sigma^*) = 4$ (diff $0$).
- $C_1(\sigma_{\mathrm{sort}}^4) = \tfrac{115}{8}$, $C_1(\sigma^*) = \tfrac{117}{8}$ (diff $\tfrac{1}{4}$; derived by hand in Section 4 below!).
- $C_2(\sigma_{\mathrm{sort}}^4) = \tfrac{329}{16}$, $C_2(\sigma^*) = \tfrac{335}{16}$ (diff $\tfrac{3}{8}$).
- $C_3(\sigma_{\mathrm{sort}}^4) = \tfrac{323}{24}$, $C_3(\sigma^*) = \tfrac{163}{12}$ (diff $\tfrac{1}{8}$).
- $C_4(\sigma_{\mathrm{sort}}^4) = \tfrac{10}{3}$, $C_4(\sigma^*) = \tfrac{10}{3}$ (diff $0$).

Summing over $k = 0, \dots, 4$:
$$\operatorname{height\text{-}alter}_p(\sigma^*) - \operatorname{height\text{-}alter}_p(\sigma_{\mathrm{sort}}^4) = \frac{1}{4}p(1-p)^3 + \frac{3}{8}p^2(1-p)^2 + \frac{1}{8}p^3(1-p) = \frac{p(1-p)(2-p)}{8} > 0 \quad \forall\, p \in (0, 1).$$
*(For the algebraic check: $\frac{1}{4}(1-p)^2 + \frac{3}{8}p(1-p) + \frac{1}{8}p^2 = \frac{2(1-2p+p^2) + 3(p-p^2) + p^2}{8} = \frac{2 - p}{8}$.)*

For the parenthetical variant drawing fresh values from $\mathrm{Uniform}[0, 5)$ with $\sigma_i \in \{1, 2, 3, 4\}$, exact integration gives coefficient differences $(0, 0, \tfrac{4}{25}, \tfrac{2}{25}, 0)$ (verified in [`verify.py`](verify.py)):
$$\operatorname{height\text{-}alter}_p^{[0,5)}(\sigma^*) - \operatorname{height\text{-}alter}_p^{[0,5)}(\sigma_{\mathrm{sort}}^4) = \frac{4}{25}p^2(1-p)^2 + \frac{2}{25}p^3(1-p) = \frac{2p^2(1-p)(2-p)}{25} > 0 \quad \forall\, p \in (0, 1).$$

---

## Section 3. Infinite Family for Partial Permutations: Exact $k = 2$ Swap Sum $= n - 3$ ($\forall\, n \ge 4$)

Recall $zz_1 = (1)$ and $zz_n = (1,\, n+1 - zz_{n-1})$ for $n \ge 2$ (meaning $zz_n[1] = 1$ and $zz_n[i] = n + 1 - zz_{n-1}[i-1]$ for $2 \le i \le n$). By induction, $\operatorname{height}(zz_n) = n$ (root $1$ has empty left subtree and right subtree order-anti-isomorphic to $zz_{n-1}$), and the entries of $zz_n$ are explicitly:
- $zz_n[1 + 2t] = t + 1$ for $0 \le t \le \lfloor (n-1)/2 \rfloor$ (odd positions: $1, 2, 3, \dots$);
- $zz_n[2t] = n + 1 - t$ for $1 \le t \le \lfloor n/2 \rfloor$ (even positions: $n, n-1, n-2, \dots$).

**Lemma 1.** For every $n \ge 4$,
$$\sum_{1 \le i < j \le n} \Bigl(\operatorname{height}\bigl(\operatorname{swap}(zz_n, i, j)\bigr) - \operatorname{height}\bigl(\operatorname{swap}(\sigma_{\mathrm{sort}}^n, i, j)\bigr)\Bigr) \;=\; n - 3.$$

*Proof.* Define $g_{\mathrm{id}}(m, d) := \operatorname{height}(\operatorname{swap}(\sigma_{\mathrm{sort}}^{m+1}, 1, 1+d)) - 1$ and $g_{zz}(m, d) := \operatorname{height}(\operatorname{swap}(zz_{m+1}, 1, 1+d)) - 1$ for $m \ge 1$ and $1 \le d \le m$. Because both $\sigma_{\mathrm{sort}}^n$ and $zz_n$ place $1$ at position $1$ and recursively map positions $\{2,\dots,n\}$ via an order-preserving ($\sigma_{\mathrm{sort}}$: $x \mapsto x - 1$) or order-reversing ($zz$: $x \mapsto n + 1 - x$) bijection onto $\{1,\dots,n-1\}$, swapping $(i, j)$ with $i \ge 2$ preserves root $1$ and yields the exact same height minus $1$ as swapping $(i-1, j-1)$ at length $n - 1$. Hence
$$\sum_{1 \le i < j \le n} \Bigl(\operatorname{height}(\operatorname{swap}(zz_n, i, j)) - \operatorname{height}(\operatorname{swap}(\sigma_{\mathrm{sort}}^n, i, j))\Bigr) = \sum_{m=1}^{n-1} \sum_{d=1}^m \bigl(g_{zz}(m, d) - g_{\mathrm{id}}(m, d)\bigr).$$

We compute $g_{\mathrm{id}}(m, d)$ and $g_{zz}(m, d)$ explicitly (writing $n' = m + 1$):
1. **For $\sigma_{\mathrm{sort}}^{m+1}$:** Swapping $(1, 1+d)$ puts $1+d$ at the root.
   - Right subtree: $(2+d, \dots, m+1)$, an increasing chain of height $m - d$.
   - Left subtree: $(2, 3, \dots, d, 1)$, which has height $1$ if $d = 1$, height $2$ if $d = 2$ (root $2$ with left child $1$), and height $d - 1$ if $d \ge 3$ (root $2$ with left child $1$ and right chain $3 \to \dots \to d$ of length $d - 2$).
   - Thus $g_{\mathrm{id}}(m, 1) = \max(1, m-1)$, $g_{\mathrm{id}}(m, 2) = \max(2, m-2)$, and $g_{\mathrm{id}}(m, d) = \max(d-1, m-d)$ for $3 \le d \le m$.
2. **For $zz_{m+1}$:** Swapping $(1, 1+d)$ places $v := zz_{m+1}[1+d]$ at the root and $1$ at position $1+d$.
   - *Case $d = 1$:* $v = m+1$ is the root, $1$ is at position $2$ (root of left subtree), and the remaining $m - 1$ elements $\{2, \dots, m\}$ form a zigzag of height $m - 1$ inside the right subtree of $1$. Thus $g_{zz}(m, 1) = 1 + (m - 1) = m$.
   - *Case $d = 2t$ even ($t \ge 1$, $2t \le m$):* $v = t + 1$.
     - Elements $< t+1$ appear as $(2, 3, \dots, t, 1)$ (left subtree of size $t$, height $1$ if $t=1$, $2$ if $t=2$, $t-1$ if $t \ge 3$; in every case at most $m - t$, since $2t \le m$ implies $t \le m - t$ and $t=1, m\ge 2 \implies 1 \le m-1$).
     - Elements $> t+1$ appear as the decreasing chain $(m+1, m, \dots, m+2-t)$ of length $t$ (positions $2, 4, \dots, 2t$) followed by the remaining $m - 2t$ elements $\{t+2, \dots, m+1-t\}$ (all $< m+2-t$) in zigzag order of height $m - 2t$ (left subtree of $m+2-t$). Hence right subtree height is $t + (m - 2t) = m - t$.
     - Thus $g_{zz}(m, 2t) = m - t$.
   - *Case $d = 2t - 1$ odd ($t \ge 2$, $2t - 1 \le m$):* $v = m + 2 - t$.
     - Elements $> v$ appear as the decreasing chain $(m+1, m, \dots, m+3-t)$ of length $t - 1$ (positions $2, 4, \dots, 2t-2$), giving right subtree height $t - 1$.
     - Elements $< v$ appear as $(2, 3, \dots, t)$ (positions $3, 5, \dots, 2t-1$), then $1$ (position $2t$), then the remaining $m - 2t + 1$ elements $\{t+1, \dots, m+1-t\}$ (all $> t$) in zigzag order of height $m - 2t + 1$. Root $2$ has left child $1$ (height $1$) and right subtree $(3, \dots, t, \text{zigzag}(m - 2t + 1))$ of height $(t - 2) + (m - 2t + 1) = m - t - 1$. (When $m - 2t + 1 = 0$ and $t = 2$, i.e., $m = 3, d = 3$, this gives left height $2$; otherwise left height is $1 + \max(1, m - t - 1) = \max(2, m - t)$.)
     - Since $2t - 1 \le m$ gives $t - 1 \le m - t$, we get $g_{zz}(m, 2t-1) = \max(2, m - t)$.

Now evaluate $S(m) := \sum_{d=1}^m (g_{zz}(m, d) - g_{\mathrm{id}}(m, d))$:
- $m = 1$: $g_{zz}=(1)$, $g_{\mathrm{id}}=(1)$ $\implies S(1) = 0$.
- $m = 2$: $g_{zz}=(2,1)$, $g_{\mathrm{id}}=(1,2)$ $\implies S(2) = 0$.
- $m = 3$: $g_{zz}=(3,2,2)$, $g_{\mathrm{id}}=(2,2,2)$ $\implies S(3) = 1$.
- $m \ge 4$: For every odd $d = 2t - 1 \le m$ ($t \ge 2$), $m - t \ge (m-1)/2 \ge 3/2$, so $m - t \ge 2$ and $g_{zz}(m, 2t-1) = m - t$. Thus $g_{zz}(m, 1) = m$ and $g_{zz}(m, d) = m - \lceil d/2 \rceil$ for all $2 \le d \le m$:
  - If $m = 2q$ ($q \ge 2$): $\sum_{d=1}^{2q} g_{zz}(2q, d) = 2q + (2q - 1) + 2\sum_{k=q}^{2q-2} k = 4q - 1 + (q-1)(3q-2) = 3q^2 - q + 1$; meanwhile $g_{\mathrm{id}}(2q, d) = \max(d-1, 2q-d)$ for all $1 \le d \le 2q$ (checking $d=1: 2q-1$, $d=2: 2q-2$), giving sum $2\sum_{k=q}^{2q-1} k = q(3q-1) = 3q^2 - q$. Hence $S(2q) = 1$.
  - If $m = 2q+1$ ($q \ge 2$): $\sum_{d=1}^{2q+1} g_{zz}(2q+1, d) = (2q+1) + 2q + 2\sum_{k=q+1}^{2q-1} k + q = 5q + 1 + (q-1)(3q) = 3q^2 + 2q + 1$; meanwhile $g_{\mathrm{id}}(2q+1, d) = \max(d-1, 2q+1-d)$ for all $1 \le d \le 2q+1$, giving sum $2\sum_{k=q+1}^{2q} k + q = q(3q+1) + q = 3q^2 + 2q$. Hence $S(2q+1) = 1$.

Therefore $\sum_{m=1}^{n-1} S(m) = n - 3$ for every $n \ge 4$. $\square$

For any fixed $n \ge 4$, $\operatorname{height\text{-}perm}_p(zz_n) - \operatorname{height\text{-}perm}_p(\sigma_{\mathrm{sort}}^n)$ is a polynomial in $p$ whose $p^0$ and $p^1$ coefficients vanish (since $\operatorname{height}(zz_n) = \operatorname{height}(\sigma_{\mathrm{sort}}^n) = n$ and singleton permutations are trivial) and whose $p^2$ coefficient is $\tfrac{1}{2}(n - 3) > 0$. Hence there exists $\varepsilon_n > 0$ such that $\operatorname{height\text{-}perm}_p(zz_n) > \operatorname{height\text{-}perm}_p(\sigma_{\mathrm{sort}}^n)$ for all $p \in (0, \varepsilon_n)$.

---

## Section 4. Infinite Family for Partial Alterations: Exact $k = 1$ Difference $= \frac{n-2}{2n}$ ($\forall\, n \ge 4$)

Use the standard model of Rev #2 §3.2: $\sigma_i \in \{1, \dots, n\}$ and a single marked element at position $i \in [n]$ is replaced by $X \sim \mathrm{Uniform}\bigl[\tfrac{1}{2}, n + \tfrac{1}{2}\bigr)$. Write $\Delta_n(i) := \mathbb{E}[\operatorname{height} \mid \mu = \{i\}, zz_n] - \mathbb{E}[\operatorname{height} \mid \mu = \{i\}, \sigma_{\mathrm{sort}}^n]$.

**Lemma 2.** For every $n \ge 4$, $\Delta_n(1) = \Delta_n(2) = 0$ and $\Delta_n(i) = \frac{1}{2n}$ for every $3 \le i \le n$. Consequently,
$$\sum_{i=1}^n \Delta_n(i) \;=\; \frac{n - 2}{2n} \;>\; 0.$$

*Proof.*
- **$i = 1$:** Both sequences place $1$ at position $1$ and leave $\{2, \dots, n\}$ forming a height-$(n-1)$ tree (chain for $\sigma_{\mathrm{sort}}^n$; zigzag for $zz_n$). Under $X \in \bigl[\tfrac{1}{2}, n+\tfrac{1}{2}\bigr)$, if $X \in \bigl[\tfrac{1}{2}, 2\bigr) \cup \bigl(n, n+\tfrac{1}{2}\bigr)$ (total length $2$), $X$ becomes the root with height $n$; if $X \in (k, k+1)$ ($2 \le k \le n-1$, length $1$), $X$ splits $\{2,\dots,n\}$ into $\{2,\dots,k\}$ and $\{k+1,\dots,n\}$, giving height $1 + \max(k-1, n-k)$ in both sequences. Hence $\Delta_n(1) = 0$.
- **$i = 2$:** Both sequences have root $1$. If $X < 1$ (length $\tfrac{1}{2}$), $X$ enters the left subtree of $1$ and the right subtree has height $n - 2$, giving total height $n - 1$ in both. If $X > 1$, $X$ becomes the root of the right subtree of $1$ containing the remaining $n - 2$ consecutive integers ($\{3,\dots,n\}$ for $\sigma_{\mathrm{sort}}^n$; $\{2,\dots,n-1\}$ for $zz_n$, forming a chain or zigzag of height $n - 2$). In $\sigma_{\mathrm{sort}}^n$, the two outer intervals $(1, 3) \cup (n, n+\tfrac{1}{2})$ (length $2 + \tfrac{1}{2} = \tfrac{5}{2}$) yield height $n$ and the $n - 3$ unit gaps $(k, k+1)$ yield height $2 + \max(k-2, n-k)$. In $zz_n$, the two outer intervals $(1, 2) \cup (n-1, n+\tfrac{1}{2})$ (length $1 + \tfrac{3}{2} = \tfrac{5}{2}$) yield height $n$ and the $n - 3$ unit gaps $(k, k+1)$ yield height $2 + \max(k-1, n-1-k)$, the exact same multiset of lengths and heights. Hence $\Delta_n(2) = 0$.
- **$3 \le i \le n$:** Let $m := n - i \ge 0$. Note that deleting position $i$ leaves a single root-to-leaf path $P$ of length $n - 1$ formed by the remaining $n - 1$ elements: prefix $P_{\mathrm{pre}}$ (positions $1,\dots,i-1$, length $i - 1$) followed by suffix $P_{\mathrm{suf}}$ (positions $i+1,\dots,n$, a chain or zigzag of length $m$).
  - Let $I_i = (a_i, b_i)$ be the open interval of real values $X$ that descend through all $i - 1$ nodes of $P_{\mathrm{pre}}$ to become the child of node $P_{\mathrm{pre}}[i-1]$ replacing position $i$.
    - In $\sigma_{\mathrm{sort}}^n$: $P_{\mathrm{pre}} = (1, 2, \dots, i-1)$, so $I_i = \bigl(i - 1,\; n + \tfrac{1}{2}\bigr)$ of length $m + \tfrac{3}{2}$ (containing the $m$ integers $\{i+1,\dots,n\}$ with left gap $(i-1, i+1)$ of length $2$, $m - 1$ unit interior gaps, and right wall gap $(n, n+\tfrac{1}{2})$ of length $\tfrac{1}{2}$ when $m \ge 1$; or a single gap of length $\tfrac{3}{2}$ when $m = 0$).
    - In $zz_n$: Because $i \ge 3$, $P_{\mathrm{pre}}$ contains both $1$ and $n$, and $zz_n[i]$ lies strictly between two elements $a_i < b_i$ of $P_{\mathrm{pre}}$ that are the closest elements below and above $zz_n[i]$ in $P_{\mathrm{pre}}$. By the zigzag recursion, $a_i, b_i \in \{1, \dots, n\}$ are integers with $b_i - a_i = m + 2$, so $I_i = (a_i, b_i)$ has length $m + 2$! (Up to reflection, $zz_n[i] = a_i + 1$ and $P_{\mathrm{suf}}$ is a zigzag on $\{a_i + 2, \dots, b_i - 1\}$: left gap $(a_i, a_i + 2)$ has length $2$, the $m - 1$ interior gaps have length $1$, and the far gap $(b_i - 1, b_i)$ has length **$1$** when $m \ge 1$; or a single gap of length **$2$** when $m = 0$.)
  - Now compare $X \notin I_i$ in both sequences:
    - If $m = 0$ ($i = n$): $X$ increases the height from $n - 1$ to $n$ iff $X$ lands as either child of $P_{\mathrm{pre}}[n-1]$. In $\sigma_{\mathrm{sort}}^n$, $P_{\mathrm{pre}}[n-1] = n - 1$ and its subtree region is $(n-2, n+\tfrac{1}{2})$ of length $\tfrac{5}{2}$; in $zz_n$, $P_{\mathrm{pre}}[n-1]$ lies strictly between its two ancestor bounds $a_{n-1}, b_{n-1} \in \{1,\dots,n\}$ with $b_{n-1} - a_{n-1} = 3$, giving length $3$. Thus $\Delta_n(n) = \frac{3 - 5/2}{n} = \frac{1}{2n}$.
    - If $m \ge 1$ ($3 \le i \le n - 1$): Any $X \notin I_i$ becomes a leaf child of some node in $P_{\mathrm{pre}}$ at depth at most $i \le n - 1$, leaving $P$ untouched, so the resulting height is $\max(\operatorname{depth}(X), n - 1) = n - 1$ in both sequences! (Total length outside $I_i$ is $i - \tfrac{3}{2}$ for $\sigma_{\mathrm{sort}}^n$ and $i - 2$ for $zz_n$.) Inside $I_i$, the $m - 1$ unit interior gaps give identical heights $i + \max(k, m - k)$ ($1 \le k \le m - 1$), the near gap of length $2$ gives height $n$ in both, and the far gap gives height $n$ with length $\tfrac{1}{2}$ in $\sigma_{\mathrm{sort}}^n$ versus length $1$ in $zz_n$. Thus $\Delta_n(i) = \frac{(1 - 1/2)}{n} = \frac{1}{2n}$.

Summing $\Delta_n(i)$ over $i = 1, \dots, n$ yields $\sum_{i=1}^n \Delta_n(i) = \frac{n-2}{2n} > 0$ for all $n \ge 4$. $\square$


Since $\operatorname{height\text{-}alter}_p(zz_n) - \operatorname{height\text{-}alter}_p(\sigma_{\mathrm{sort}}^n)$ is a polynomial in $p$ with $p^0$ coefficient $0$ and $p^1$ coefficient $\frac{n-2}{2n} > 0$, there exists $\varepsilon'_n > 0$ such that $\operatorname{height\text{-}alter}_p(zz_n) > \operatorname{height\text{-}alter}_p(\sigma_{\mathrm{sort}}^n)$ for all $p \in (0, \varepsilon'_n)$. This completes the proof of Theorem 1. $\square$

---

## Section 5. Verification

[`verify.py`](verify.py) performs exact zero-float (`int`/`Fraction`) verification of every claim in Theorem 1 and Lemmas 1–2:
- exhaustively verifies that $n \in \{1, 2, 3\}$ has no counterexample for either $\operatorname{perm}_p$ or $\operatorname{alter}_p$;
- verifies the exact polynomials $C_k(\sigma^*)$ and $C_k(\sigma_{\mathrm{sort}}^4)$ for $k = 0..4$ under $\operatorname{perm}_p$, $\operatorname{alter}_p$ ($\bigl[\tfrac{1}{2}, n+\tfrac{1}{2}\bigr)$), and $\operatorname{alter}_p^{[0,n+1)}$;
- verifies the closed-form functions $g_{\mathrm{id}}(m, d)$ and $g_{zz}(m, d)$ against actual BST heights for all $3 \le n \le 18$, and the exact $k=2$ swap sum difference $n - 3$ for all $4 \le n \le 25$;
- verifies the zigzag recursion $zz_n = (1, n+1 - zz_{n-1})$ and closed-form entry formulas;
- verifies $\Delta_n(1) = \Delta_n(2) = 0$, $\Delta_n(i) = \frac{1}{2n}$ for all $3 \le i \le n$, and $\sum_{i=1}^n \Delta_n(i) = \frac{n-2}{2n}$ for all $4 \le n \le 16$.

Command: `.venv/bin/python -B -W error -u targets/manthey-reischuk-tr05-063-sorted-worst-case/verify.py` → `PASS` (exit 0, zero floats).
