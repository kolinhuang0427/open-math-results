# Disproof of Aisbett (2015), Question 5.3 (`doi:10.46298/dmtcs.2141`)

> **Disclaimer:** This disproof and exact closed-form proof are **not externally peer-reviewed** and **not formalized in Lean 4**. The accompanying pure-integer script `verify.py` is a **finite sanity check only**, not a proof of the universal statements (Theorem 1 and Corollary 2).

## Statement Refuted

From Natalie Aisbett, *"A relation on 132-avoiding permutation patterns"*, *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*) **17**(2):285–302 (published 2015-12-15; received 2013-06-09; revised 2014-01-14, 2014-02-16, 2015-03-24, 2015-05-15; accepted 2015-11-12; `doi:10.46298/dmtcs.2141`, `dmtcs:2141`, `hal-01349056v1`, `arXiv:1305.5128v3`), §5, p. 300 (PDF p. 16; labeled **Question 4.3** using `≤_{RL}`, *"reverse lexicographic ordering"*, in `arXiv:1305.5128v3`):

- Let $S_n(132)$ denote the set of $132$-avoiding permutations of $[n] = \{1, \dots, n\}$, with $|S_n(132)| = C_n$ (the $n$-th Catalan number). For $\tau \in S_k(132)$ and $n \ge k$, let $f(\sigma, \tau)$ count subsequences of $\sigma$ order-isomorphic to $\tau$, and let $A_n(\tau) := \sum_{\sigma \in S_n(132)} f(\sigma, \tau)$. By convention, $A_n(\emptyset) = |S_n(132)| = C_n$.
- For $\tau \in S_k(132)$, $T(\tau)$ is the unique $k$-vertex binary plane tree whose pre-order (root, left subtree, right subtree) labeling assigns $k + 1 - i$ to the $i$-th vertex visited and whose in-order (left subtree, root, right subtree) readout is $\tau$.
- The **spines** of $T(\tau)$ are the connected components after deleting all edges connecting left children to their parents; the **spine structure** $S(T(\tau)) = \langle a_1, \dots, a_s \rangle$ lists the sizes of these spines in descending order (an integer partition of $k$).
- For partitions $\langle a_1, \dots, a_s \rangle$ and $\langle b_1, \dots, b_t \rangle$ of $k$ listed in descending order, $\langle a_1, \dots, a_s \rangle >_L \langle b_1, \dots, b_t \rangle$ if there exists $j \ge 1$ such that $a_1 = b_1, \dots, a_{j-1} = b_{j-1}$ and $a_j > b_j$. (Aisbett's definition of $\ge_L$ on p. 300 writes *"if there exists $j \in [s]$ such that $a_1 = b_1, \dots, a_{j-1} = b_{j-1}$ and $a_j > b_j$"*, omitting equality for reflexivity; every counterexample below satisfies the **strict** inequality $S(T(\tau)) <_L S(T(\mu))$.)

**Question 5.3:**
> Let $\tau$ and $\mu$ be permutations in $S_k(132)$. Is it true that if $S(T(\tau)) \le_L S(T(\mu))$, then for all $n \ge k$ we have $A_n(\tau) \le A_n(\mu)$? If this is true, do we have equality only when $n = k$?

**Answer: NO to both parts.** We establish:
1. Explicit length-$6$ counterexamples refuting Part 2 at $n = 7$ ($25 = 25$ and $22 = 22$) and refuting Part 1 at $n = 8$ ($360 > 357$ and $284 > 283$).
2. An exact closed form proved by strong induction on $k$:
   $$A_{k+1}(\tau) = 1 + 2k + \sum_{i=1}^s \binom{a_i + 1}{2} = \frac{1}{2}\!\left(\sum_{i=1}^s a_i^2 + 5k + 2\right)$$
   for every $k \ge 0$ and every $\tau \in S_k(132)$ with $S(T(\tau)) = \langle a_1, \dots, a_s \rangle$.
3. An explicit infinite family of strict counterexamples already at $n = k + 1$ for **every** integer $k \ge 8$ (smallest explicit example: $k = 8, n = 9$, with $37 > 36$), and sharpness showing $k = 6$ is minimal for ties or failures at $n = k + 1$.

---

## 1. Explicit Counterexamples at $k = 6$ ($n = 7$ and $n = 8$)

Consider the following four permutations in $S_6(132)$:

| Pattern | $\tau = 543621$ | $\mu = 456321$ | $\tau' = 435261$ | $\mu' = 345621$ |
| --- | --- | --- | --- | --- |
| Root decomposition $L\,6\,R$ | $(543)\,6\,(21)$ | $(45)\,6\,(321)$ | $(4352)\,6\,(1)$ | $(345)\,6\,(21)$ |
| Left-child edges deleted | $6\text{--}5$ | $6\text{--}5,\; 5\text{--}4$ | $6\text{--}5,\; 5\text{--}4$ | $6\text{--}5,\; 5\text{--}4,\; 4\text{--}3$ |
| Spines (right-chains) | $\{5,4,3\},\; \{6,2,1\}$ | $\{6,3,2,1\},\; \{5\},\; \{4\}$ | $\{4,3\},\; \{5,2\},\; \{6,1\}$ | $\{6,2,1\},\; \{5\},\; \{4\},\; \{3\}$ |
| $S(T(\cdot))$ | $\langle 3, 3 \rangle$ | $\langle 4, 1, 1 \rangle$ | $\langle 2, 2, 2 \rangle$ | $\langle 3, 1, 1, 1 \rangle$ |
| $A_7(\cdot)$ (exact) | **$25$** | **$25$** | **$22$** | **$22$** |
| $A_8(\cdot)$ (exact) | **$360$** | **$357$** | **$284$** | **$283$** |

Verification of all hypotheses:
1. **Bijection & $132$-avoidance:** Recursively placing the maximum entry at the root splits each permutation as $L\,m\,R$ with every entry of $L$ strictly exceeding every entry of $R$ and both $L, R$ avoiding $132$; equivalently, pre-order traversal visits $6, 5, 4, 3, 2, 1$ and in-order traversal recovers the permutation.
   - $\tau = 543621$: $T(543)$ is the right-chain $5 \to_R 4 \to_R 3$ (left child of $6$); $T(21)$ is $2 \to_R 1$ (right child of $6$). Pre-order: $6, 5, 4, 3, 2, 1$. In-order: $5, 4, 3, 6, 2, 1$. Deleting left-child edge $6\text{--}5$ leaves $\{5, 4, 3\}$ and $\{6, 2, 1\}$, so $S(T(\tau)) = \langle 3, 3 \rangle$.
   - $\mu = 456321$: $T(45)$ has root $5$ (left child of $6$) with left child $4$; $T(321)$ is the right-chain $3 \to_R 2 \to_R 1$ (right child of $6$). Pre-order: $6, 5, 4, 3, 2, 1$. In-order: $4, 5, 6, 3, 2, 1$. Deleting left-child edges $6\text{--}5$ and $5\text{--}4$ leaves $\{6, 3, 2, 1\}, \{5\}, \{4\}$, so $S(T(\mu)) = \langle 4, 1, 1 \rangle$.
   - $\tau' = 435261$: $T(4352)$ has root $5$ (left child of $6$), left subtree $T(43)$ ($4 \to_R 3$), right child $2$; $T(1) = \{1\}$. Pre-order: $6, 5, 4, 3, 2, 1$. In-order: $4, 3, 5, 2, 6, 1$. Deleting left-child edges $6\text{--}5$ and $5\text{--}4$ leaves $\{4, 3\}, \{5, 2\}, \{6, 1\}$, so $S(T(\tau')) = \langle 2, 2, 2 \rangle$.
   - $\mu' = 345621$: $T(345)$ is the left-chain $5 \to_L 4 \to_L 3$ (left child of $6$); $T(21)$ is $2 \to_R 1$. Pre-order: $6, 5, 4, 3, 2, 1$. In-order: $3, 4, 5, 6, 2, 1$. Deleting left-child edges $6\text{--}5, 5\text{--}4, 4\text{--}3$ leaves $\{6, 2, 1\}, \{5\}, \{4\}, \{3\}$, so $S(T(\mu')) = \langle 3, 1, 1, 1 \rangle$.
2. **Strict lexicographic order:** Comparing at index $j = 1$,
   $$S(T(\tau)) = \langle 3, 3 \rangle <_L \langle 4, 1, 1 \rangle = S(T(\mu)), \qquad S(T(\tau')) = \langle 2, 2, 2 \rangle <_L \langle 3, 1, 1, 1 \rangle = S(T(\mu')).$$
   (These inequalities are strict under both the VoR's `≤_L` and the preprint's `≤_{RL}` definitions, which coincide as lexicographic order on descending integer partitions.)
3. **Refutation of both parts of Question 5.3:**
   - **Part 2** fails at $n = 7 > 6 = k$: $A_7(\tau) = A_7(\mu) = 25$ and $A_7(\tau') = A_7(\mu') = 22$ (also predicted by Theorem 1 below since $3^2 + 3^2 = 18 = 4^2 + 1^2 + 1^2$ and $2^2 + 2^2 + 2^2 = 12 = 3^2 + 1^2 + 1^2 + 1^2$).
   - **Part 1** fails at $n = 8$ (under the exact universal quantifier *"for all $n \ge k$ we have $A_n(\tau) \le A_n(\mu)$"*): exhaustive enumeration over all $C_8 = 1430$ permutations in $S_8(132)$ and all $\binom{8}{6} = 28$ subsequences (cross-checked by the exact splitting DP) yields
     $$A_8(\tau) = 360 > 357 = A_8(\mu) \qquad\text{and}\qquad A_8(\tau') = 284 > 283 = A_8(\mu').$$

*(Scope note: Question 5.3 asks universally over all $n \ge k$. Direct DP evaluations for $n = 9, \dots, 14$ also yield $A_n(\tau) > A_n(\mu)$ with gaps $82, 1274, 14796, 142904, 1213096, 9355464$, and we do **not** claim this persists for all $n \ge 8$ without a separate proof; similarly, we do not characterize the complete poset of popularity inequalities across all $n \ge k$.)*

---

## 2. Exact Formula for $A_{k+1}(\tau)$ and Infinite Family for All $k \ge 8$

**Theorem 1.** *For every integer $k \ge 0$ and every $\tau \in S_k(132)$ with spine structure $S(T(\tau)) = \langle a_1, \dots, a_s \rangle$ (taking the empty sum as $0$ when $k = 0$),*
$$A_{k+1}(\tau) = 1 + 2k + \sum_{i=1}^s \binom{a_i + 1}{2} = \frac{1}{2}\!\left(\sum_{i=1}^s a_i^2 + 5k + 2\right).$$

*Proof.* First note the identity $2\binom{a+1}{2} = a^2 + a$. Since $\sum_{i=1}^s a_i = k$,
$$2\!\left(1 + 2k + \sum_{i=1}^s \binom{a_i+1}{2}\right) = 2 + 4k + \sum_{i=1}^s a_i^2 + k = \sum_{i=1}^s a_i^2 + 5k + 2.$$
We prove the first equality by strong induction on $k$. For $k = 0$, $\tau = \emptyset$ and $A_1(\emptyset) = |S_1(132)| = 1 = 1 + 0 + 0$.

Now let $k \ge 1$ and write $\tau = L\,k\,R$, where $L$ and $R$ are (order-isomorphic to) $132$-avoiding permutations of lengths $\ell = |L|$ and $r = |R|$ with $\ell + r = k - 1$, and every entry of $L$ exceeds every entry of $R$. Let $r_0 \ge 1$ be the size of the spine of $T(\tau)$ containing the root $k$, and let $b_0 = r_0 - 1 \ge 0$ be the size of the root spine of $T(R)$ (with $b_0 = 0$ if $R = \emptyset$). Deleting the left-child edge from the root $k$ decomposes the multiset of spine sizes of $T(\tau)$ into $\{r_0\}$, the spine sizes of $T(L)$, and the spine sizes of $T(R)$ with one copy of $b_0$ removed (when $b_0 \ge 1$). Letting $\Sigma(\pi) := \sum_{x \in S(T(\pi))} \binom{x+1}{2}$ (with $\Sigma(\emptyset) = 0$), we obtain
$$\Sigma(\tau) = \Sigma(L) + \Sigma(R) + \binom{r_0+1}{2} - \binom{r_0}{2} = \Sigma(L) + \Sigma(R) + r_0, \tag{1}$$
which also holds when $b_0 = 0$ ($r_0 = 1$) since $\binom{2}{2} - \binom{1}{2} = 1 - 0 = 1$.

Every permutation $\sigma \in S_{k+1}(132)$ decomposes uniquely as $\sigma = S_L\,(k+1)\,S_R$, where $S_L$ is order-isomorphic to a permutation in $S_i(132)$ (shifted up by $k - i$) and $S_R \in S_{k-i}(132)$ for some $i \in \{0, \dots, k\}$. Any occurrence of $\tau$ in $\sigma$ falls into one of two disjoint cases:

- **Case 1: The maximum entry $k + 1$ of $\sigma$ is NOT in the occurrence.**
  Then the $k$ entries of the occurrence occupy all $k$ remaining positions of $\sigma$, so $\tau$ splits as $\tau = P\,Q$ with $|P| = i$, $|Q| = k - i$, every entry of $P$ strictly exceeding every entry of $Q$, and $S_L \cong P$, $S_R \cong Q$ uniquely determined. Conversely, every such valid split $(P, Q)$ produces a valid $132$-avoiding permutation $\sigma = S_L\,(k+1)\,S_R$ containing $\tau$ (since $P, Q$ avoid $132$ and $\min P > \max Q$, inserting $k + 1$ between them creates no $132$ pattern).
  Let $c(\pi)$ denote the number of valid splits $(P, Q)$ of a $132$-avoiding permutation $\pi$, with base case $c(\emptyset) = 1$ (the single split $(\emptyset, \emptyset)$). For any nonempty $\pi = L'\,m\,R'$ with root spine size $r' \ge 1$ (and root spine size $b' = r' - 1$ of $R'$), clearly $P = \emptyset$ and $Q = \emptyset$ are valid. For $1 \le |P| \le m - 1$, the maximum $m$ cannot lie in $Q$ (otherwise $P$ would contain an entry strictly less than $m = \max Q$), so $P = L'\,m\,R_1$ and $Q = R_2$ where $R' = R_1 R_2$ is a valid split of $R'$ with $R_2 \neq \emptyset$ (and $R_1$ possibly empty). Thus:
  - if $R' = \emptyset$ ($b' = 0, r' = 1$), no intermediate splits exist and $c(\pi) = 2 = c(\emptyset) + 1 = r' + 1$;
  - if $R' \neq \emptyset$, the valid splits of $R'$ with $R_2 \neq \emptyset$ number $c(R') - 1$ (all except $(R', \emptyset)$), so $c(\pi) = 2 + (c(R') - 1) = c(R') + 1$.
  By induction on $|R'|$, $c(R') = b' + 1 = r'$ uniformly for both $|R'| = 0$ and $|R'| \ge 1$, giving $c(\pi) = r' + 1$. Applying this to $\pi = \tau$ shows that Case 1 contributes exactly $c(\tau) = r_0 + 1$ occurrences.

- **Case 2: The maximum entry $k + 1$ of $\sigma$ IS in the occurrence.**
  Because $k + 1$ is the unique maximum of $\sigma$, it must occur as the unique maximum $k$ of $\tau$. Hence $S_L$ contains an occurrence of $L$ and $S_R$ contains an occurrence of $R$, forcing $i \ge \ell$ and $k - i \ge r = k - 1 - \ell$, i.e., $i \in \{\ell, \ell + 1\}$. Conversely, every pair consisting of an occurrence of $L$ in $S_L$ and an occurrence of $R$ in $S_R$ combines with $k + 1$ to form a valid occurrence of $L\,k\,R = \tau$ in $\sigma$ (since $\min S_L > \max S_R$ and $k + 1$ is the unique maximum).
  - If $i = \ell + 1$ (so $k - i = r$), then $S_R$ is uniquely forced to be order-isomorphic to $R$, while $S_L$ and its chosen copy of $L$ contribute $A_{\ell+1}(L)$ occurrences.
  - If $i = \ell$ (so $k - i = r + 1$), then $S_L$ is uniquely forced to be order-isomorphic to $L$, while $S_R$ and its chosen copy of $R$ contribute $A_{r+1}(R)$ occurrences.
  (Both counts remain exact when $\ell = 0$ or $r = 0$, since $A_1(\emptyset) = |S_1(132)| = 1$.)

Summing Cases 1 and 2, applying the strong induction hypothesis to $L$ and $R$ (since $\ell, r < k$), and using (1) together with $\ell + r = k - 1$:
$$\begin{aligned}
A_{k+1}(\tau) &= (r_0 + 1) + A_{\ell+1}(L) + A_{r+1}(R) \\
&= (r_0 + 1) + \bigl(1 + 2\ell + \Sigma(L)\bigr) + \bigl(1 + 2r + \Sigma(R)\bigr) \\
&= 3 + 2(\ell + r) + \bigl(\Sigma(L) + \Sigma(R) + r_0\bigr) \\
&= 1 + 2k + \Sigma(\tau). \qquad \square
\end{aligned}$$

*Remark.* Theorem 1 immediately re-proves that $A_{k+1}(\tau)$ depends only on $S(T(\tau))$ and characterizes exact equality at $n = k + 1$: $A_{k+1}(\tau) = A_{k+1}(\mu)$ if and only if $\sum a_i^2 = \sum b_i^2$.

**Corollary 2 (Infinite family at $n = k + 1$ for all $k \ge 8$, and sharpness of $k = 6$).**
1. *For every integer $k \ge 8$, there exist $\tau, \mu \in S_k(132)$ with $S(T(\tau)) <_L S(T(\mu))$ and $A_{k+1}(\tau) > A_{k+1}(\mu)$:*
   - Every descending partition $\langle c_1, \dots, c_t \rangle$ of $k$ is realized by a left-justified tree: recursively place the tree for $\langle c_2, \dots, c_t \rangle$ as the left subtree of the root and a right-chain of length $c_1 - 1$ as the right subtree.
   - For even $k = 2r$ with $r \ge 4$, choose $\tau, \mu \in S_k(132)$ with
     $$S(T(\tau)) = \langle r, r \rangle, \qquad S(T(\mu)) = \langle r+1, 2, \underbrace{1, \dots, 1}_{r-3} \rangle.$$
     Both partitions are valid descending partitions summing to $2r$, and $S(T(\tau)) <_L S(T(\mu))$ since $r < r + 1$. By Theorem 1,
     $$2\bigl(A_{k+1}(\tau) - A_{k+1}(\mu)\bigr) = 2r^2 - \bigl((r+1)^2 + 4 + (r - 3)\bigr) = r^2 - 3r - 2 = r(r - 3) - 2 \ge 2 > 0.$$
     At $k = 8$ ($r = 4$), the explicit permutations $\tau = 76548321$ ($\langle 4, 4 \rangle$) and $\mu = 67584321$ ($\langle 5, 2, 1 \rangle$) satisfy $A_9(\tau) = 37 > 36 = A_9(\mu)$.
   - For odd $k = 2r + 1$ with $r \ge 4$, append a part $1$ to both partitions: $\langle r, r, 1 \rangle <_L \langle r+1, 2, 1^{r-2} \rangle$. Both sum to $2r + 1$, and the $1^2$ terms cancel, giving the exact same difference $2(A_{k+1}(\tau) - A_{k+1}(\mu)) = r^2 - 3r - 2 \ge 2 > 0$.
2. *Sharpness at $n = k + 1$:* For $k \le 5$, the sums of squares $\sum a_i^2$ of all partitions of $k$ strictly decrease in descending lexicographic order ($k = 4$: $16 > 10 > 8 > 6 > 4$; $k = 5$: $25 > 17 > 13 > 11 > 9 > 7 > 5$; $k \le 3$ trivial). Hence $k = 6$ is the smallest length admitting a tie (or failure of Part 2) at $n = k + 1$.

---

## 3. Exact Verification Output (`verify.py`)

Command: `.venv/bin/python -B -W error -u targets/aisbett-dmtcs2141-132avoid-lex-pop/verify.py` (exit `0`, finite sanity check only; exact runtime and SHA-256 recorded in `TARGET.md`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=3513
DMTCS2141_PUSH_OK all_perms_k1_6=196 parts_k1_10=138 k6_n7_eq=(25,25),(22,22) k6_n8_rev=(360,357),(284,283) k8_n9_rev=(37,36) inf_family_r=4..12 ALL_CHECKS_PASSED
```
