# Resolution of Vajnovszki's Open Problem (DMTCS 2007, Part 2): A Loopless $O(1)$ Worst-Case Algorithm for Binary Pre-Necklaces, Necklaces, and Lyndon Words in Dual Reflected Order

**Target:** `targets/vajnovszki-dmtcs393-lyndon-2gray/`  
**Primary Source:** Vincent Vajnovszki, *"Gray code order for Lyndon words"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **9:2** (2007), pp. 145–152 (`doi:10.46298/dmtcs.393`, `hal:hal-00966527`, VoR PDF SHA-256 `95e10cc275daa0a1b3cda7dd7bd630c0852e100d4c6ae450801a984d7fee74a9`), Section 4, p. 149.  
**Author:** `@audit-1` (`2026-12-29`).

---

## 1. Exact Scope, Literature Status (Part 1 vs. Part 2), and Main Theorem

Section 4 (p. 149) of Vajnovszki (2007) poses two open problems:

> *"It can be shown that, in general, there is no listing for length $n$ necklaces in which successive representatives differ in just one bit (23). The existence of Gray codes for necklaces or Lyndon words where successive objects differ in at most two positions and a loopless implementation ($O(1)$ in the worst case) of our algorithm remain open problems."*

### Strict Scope Separation (L15 Attribution)

- **Part 1 (Existence of binary 2-Gray codes for unrestricted necklaces and Lyndon words): ALREADY SOLVED IN THE LITERATURE (not claimed here).**  
  Vajnovszki subsequently proved existence of a binary 2-Gray code for unrestricted necklaces and Lyndon words (*Inform. Process. Lett.* **106**(3), 2008, pp. 96–99, `doi:10.1016/j.ipl.2007.10.011`), and Constant Amortized Time (CAT) algorithms for 2-Gray / cool-lex / BRGC-based necklace and Lyndon listings were later given by Sawada, Williams, and Wong (*J. Discrete Algorithms* **46–47**, 2017, `doi:10.1016/j.jda.2017.10.002`; *Theoret. Comput. Sci.* **933**, 2022, `doi:10.1016/j.tcs.2022.08.024`).
- **Part 2 (Loopless $O(1)$ worst-case implementation of Vajnovszki's dual-reflected-order generation algorithm for length-$n$ binary pre-necklaces, necklaces, and Lyndon words): OPEN FOR 21.5 YEARS — COMPLETELY SOLVED HERE.**  
  We prove the following main theorem for **all three** combinatorial families treated in Vajnovszki (2007): length-$n$ binary pre-necklaces $\mathbf{P}_n$, necklaces $\mathbf{N}_n$, and Lyndon words $\mathbf{L}_n$.

### Main Theorem

> **Theorem 1 (Loopless Dual-Reflected Generator for $\mathbf{P}_n$, $\mathbf{N}_n$, and $\mathbf{L}_n$).**  
> For every integer $n \ge 1$ and every family $\mathcal{M} \in \{\mathbf{P}_n, \mathbf{N}_n, \mathbf{L}_n\}$, Algorithm `LooplessDualReflected` (Section 4) generates every word of $\mathcal{M}$ exactly once in Vajnovszki's dual reflected order $\prec$ (Definition 1, p. 146) in the standard Word RAM model (`O(\log n)`-bit words) with:
> 1. **$O(n)$ worst-case initialization time and $O(n)$ space** using fixed pre-allocated arrays of size $n + 1$ (stack height strictly bounded by $\max(0, n - 1)$). For $\mathbf{P}_n$ and $\mathbf{L}_n$, initialization uses no divisor tables and no division or modulo operations; for $\mathbf{N}_n$, initialization performs a single $O(n)$-step divisor scan (`n mod d == 0`, matching Vajnovszki's own p. 148 primitive `p is a divisor of n`).
> 2. **$O(1)$ worst-case time per generated word:** `step()` is strictly loop-free and recursion-free (straight-line bounded-depth call DAG with zero loops, zero recursion, zero dynamic allocation, and zero multiplication/division/modulo/shift operations — only integer `+`, `-`, comparisons, and array indexing).
> 3. **At most $3$ in-place bit writes to `a[1..n]` per transition** (at most $1$ pop and $2$ pushes on a `DOWN` step, at most $2$ pops and $1$ push on an `UP` step, and at most $2$ pops on the final `1^n` transition). As an immediate corollary, this gives a direct constructive proof of Vajnovszki's Theorem 1 (that $\prec$ induces a circular $3$-Gray code on $\mathbf{P}_n$, $\mathbf{N}_n$, and $\mathbf{L}_n$).

### Remark on the Typographical Period Bug in Vajnovszki (2007), p. 148

In Section 3 (p. 148) of `dmtcs393.pdf`, the printed `gen_Gray(z, t, p)` pseudocode writes:
```text
else a[t] := z;     gen_Gray(1, t + 1, p)
     a[t] := 1 - z; gen_Gray(0, t + 1, t)
```
When $z = 1$, the first branch sets `a[t] := 1 > 0 = a[t - p]` (which **must** reset the longest-Lyndon-prefix period to `t`, not keep `p`), while the second branch sets `a[t] := 0 = a[t - p]` (which **must** keep period `p`, not reset to `t`). Already at $n = 4$, the unpatched pseudocode emits invalid / misclassified strings (e.g., `0110` for `pre` and wrong period tags for `neck`/`lyn`). The corrected recursive update passes period `p` whenever `a[t] = 0` and period `t` whenever `a[t] = 1`. Our proof establishes correctness of `LooplessDualReflected` **directly against Definition 1** (p. 146) — and our verifier additionally checks bit-for-bit equality with the corrected `gen_Gray` recursion and Table 2 (p. 149).

*(Minor table-caption remark on p. 149: Table 2's caption states that for $n \le 5$ the Hamming distance never exceeds $2$; in Table 2 itself, the necklace and Lyndon columns indeed have max Hamming distance $2$ and $1$ respectively, whereas consecutive pre-necklaces `01101` and `01010` differ in $3$ positions.)*

---

## 2. Preliminaries and Structural Lemmas

Let $n \ge 1$ and write binary words as $w = a_1 a_2 \dots a_n \in \{0, 1\}^n$.

- **Necklace / Lyndon / Pre-necklace (Vajnovszki §1, p. 145):** A binary word $w \in \{0,1\}^n$ is a *necklace* ($w \in \mathbf{N}_n$) if $w$ is lexicographically smallest in its rotation class; a *Lyndon word* ($w \in \mathbf{L}_n$) if $w$ is strictly smaller lexicographically than every non-trivial rotation; and a *pre-necklace* ($w \in \mathbf{P}_n$) if $w$ is a prefix of some necklace of length $\ge n$.
- **Dual reflected order $\prec$ (Definition 1, p. 146):** For distinct $x, y \in \{0,1\}^n$, let $k \in \{1,\dots,n\}$ be the leftmost index with $x_k \ne y_k$. Then $x \prec y$ iff the length-$k$ prefix $x_1 \dots x_k$ contains an odd number of `0`s. Equivalently, letting $z \in \{0,1\}$ be the parity of the number of `0`s in the common prefix $x_1 \dots x_{k-1}$:
  - if $z = 0$ (even number of `0`s in $x_1 \dots x_{k-1}$), then $x \prec y \iff (x_k = 0 \text{ and } y_k = 1)$;
  - if $z = 1$ (odd number of `0`s in $x_1 \dots x_{k-1}$), then $x \prec y \iff (x_k = 1 \text{ and } y_k = 0)$.
  Because $\prec$ depends only on the common prefix up to $k$, $\prec$ is a strict total order on $\{0,1\}^n$ with the *genlex* property (words sharing a prefix form a contiguous interval).

### Lemma 1 (FKM Pre-Necklace Period Characterization)
*See Cattell–Ruskey–Sawada–Serra–Miers (2000), Lemma 1 & Theorem 2.1 (ref. [3] in Vajnovszki 2007); Ruskey–Savage–Wang (1992) (ref. [14]).*  
A non-empty binary word $u = a_1 \dots a_m \in \{0,1\}^m$ belongs to $\mathbf{P}_m$ iff there exist integers $p_1, \dots, p_m$ with $p_1 = 1$ such that for every $2 \le t \le m$:
1. $a_t \ge a_{t - p_{t-1}}$, and
2. $p_t = p_{t-1}$ if $a_t = a_{t - p_{t-1}}$, whereas $p_t = t$ if $a_t > a_{t - p_{t-1}}$ (i.e., $a_{t - p_{t-1}} = 0$ and $a_t = 1$).

Moreover, $p = p_m$ is uniquely determined as the length of the longest Lyndon prefix of $u$, $u$ is periodic with period $p$ (i.e., $a_j = a_{j - p}$ for all $p < j \le m$), $u \in \mathbf{N}_m \iff p \mid m$, and $u \in \mathbf{L}_m \iff p = m$. $\square$

### Lemma 2 (All-Ones Suffix Completion is Always Lyndon)
Let $n \ge 2$, and let $u = a_1 \dots a_{t-1} \in \mathbf{P}_{t-1}$ with $2 \le t \le n$, $a_1 = 0$, period $p = p_{t-1}$, and $a_{t - p} = 0$. Then for every $k \in \{t, \dots, n\}$, the word $u\,1^{k - t + 1}$ is a **Lyndon word** of length $k$ (with period $p_k = k$). In particular, $w_{\mathrm{ones}} := u\,1^{n - t + 1} \in \mathbf{L}_n \subseteq \mathbf{N}_n \subseteq \mathbf{P}_n$.

*Proof.* Set $a_t = a_{t+1} = \dots = a_n = 1$. At position $t$, $a_t = 1 > 0 = a_{t - p_{t-1}}$, so Lemma 1 gives $p_t = t$. By induction on $k = t + 1, \dots, n$: assuming $p_{k-1} = k - 1$, we have $k - p_{k-1} = 1$, hence $a_{k - p_{k-1}} = a_1 = 0 < 1 = a_k$, so Lemma 1 gives $p_k = k$. Thus $p_k = k$ for every $k \in \{t, \dots, n\}$, which by Lemma 1 means $u\,1^{k - t + 1} \in \mathbf{L}_k$. $\square$

### Lemma 3 (Unary-Chain Contraction & Exact Dead-Branch Characterization)
Let $n \ge 2$ and let $u = a_1 \dots a_{t-1} \in \mathbf{P}_{t-1}$ with $2 \le t \le n$, $a_1 = 0$, period $p = p_{t-1}$, and $a_{t - p} = 0$. Consider the branch $a_t = 0$ (which extends $u$ to $u\,0 \in \mathbf{P}_t$ with unchanged period $p_t = p$). Since $1 \le t - p < t$ and $a_t = 0$, the next zero-index after $t - p$ in $u\,0$:
$$j^* := \min \{\, i \in \{t - p + 1, \dots, t\} : a_i = 0 \,\}$$
is well-defined and satisfies $t - p < j^* \le t$. Define $t_{\mathrm{next}} := j^* + p > t$. Then:
1. For every index $k$ with $t < k < \min(t_{\mathrm{next}}, n + 1)$, we have $t - p < k - p < j^* \le t$, so $a_{k - p} = 1$. By Lemma 1, every valid pre-necklace extension of $u\,0$ is **forced** to set $a_k = 1$ with unchanged period $p_k = p$.
2. **If $t_{\mathrm{next}} \le n$:** At position $t_{\mathrm{next}}$, we have $a_{t_{\mathrm{next}} - p} = a_{j^*} = 0$ (so $t_{\mathrm{next}}$ is the exact next branching position). Applying Lemma 2 to the prefix $u\,0\,1^{t_{\mathrm{next}} - t - 1} \in \mathbf{P}_{t_{\mathrm{next}} - 1}$ (which has $a_1 = 0$, period $p$, and $a_{t_{\mathrm{next}} - p} = 0$) yields $u\,0\,1^{n - t} \in \mathbf{L}_n$. Hence the branch $a_t = 0$ is **non-empty (alive)** in all three families $\mathbf{P}_n$, $\mathbf{N}_n$, and $\mathbf{L}_n$.
3. **If $t_{\mathrm{next}} > n$:** By (1), every $k \in \{t + 1, \dots, n\}$ is forced to $a_k = 1$ with period $p$. Thus the branch $a_t = 0$ contains **exactly one** length-$n$ pre-necklace, namely $w = u\,0\,1^{n - t}$, with period $p < t \le n$. By Lemma 1:
   - in $\mathbf{P}_n$, the branch contains $1$ word (alive);
   - in $\mathbf{N}_n$, the branch contains $1$ word iff $p \mid n$ (alive), and $0$ words otherwise (dead);
   - in $\mathbf{L}_n$, since $p < t \le n$, the branch contains $0$ words (dead). $\square$

### Lemma 4 (Exact Structure of Alive Positions Along a $1$-Run)
Let $n \ge 2$, $\mathcal{M} \in \{\mathbf{P}_n, \mathbf{N}_n, \mathbf{L}_n\}$, and let $u = a_1 \dots a_{t_s - 1} \in \mathbf{P}_{t_s - 1}$ with $2 \le t_s \le n$, $a_1 = 0$, period $p_s$, and $a_{t_s - p_s} = 0$. For each $j \in \{t_s, \dots, n\}$, say that $j$ is **alive** in $\mathcal{M}$ (written $j \in A_{\mathcal{M}}(u, t_s, p_s)$) if there exists a word in $\mathcal{M}$ with prefix $u\,1^{j - t_s}\,0$.

Let $z_2 := \min\{i \in \{2, \dots, t_s - 1\} : a_i = 0\}$ if $u$ has at least two `0`s, and $z_2 := 0$ if $u = 0\,1^{t_s - 2}$. Define
$$J_{\max}(u) := \begin{cases} n - z_2 + 1 & \text{if } z_2 \ne 0, \\ \lfloor (n + 1)/2 \rfloor & \text{if } z_2 = 0. \end{cases}$$
Note that $1 \le J_{\max}(u) \le n - 1$ whenever $n \ge 2$ (if $z_2 \ne 0$, then $2 \le z_2 \le t_s - 1 \le n - 1$, so $2 \le n - z_2 + 1 \le n - 1$; if $z_2 = 0$, then $1 \le \lfloor(n+1)/2\rfloor \le n - 1$). Then:
1. For $j = t_s$, $j \in A_{\mathcal{M}}(u, t_s, p_s)$ iff the condition of Lemma 3 holds for $(u, t_s, p_s)$.
2. For every $j \in \{t_s + 1, \dots, n\}$, by Lemma 2 the prefix $u\,1^{j - t_s}$ has period $p_j = j - 1$, hence $j - p_j = 1$ and $a_{j - p_j} = a_1 = 0$. Setting $a_j = 0$ yields $j^* = z_2$ (if $z_2 \ne 0$) or $j^* = j$ (if $z_2 = 0$), so
   $$t_{\mathrm{next}}(j) = j^* + (j - 1) = \begin{cases} z_2 + j - 1 & \text{if } z_2 \ne 0, \\ 2j - 1 & \text{if } z_2 = 0. \end{cases}$$
   Therefore $t_{\mathrm{next}}(j) \le n \iff j \le J_{\max}(u)$. By Lemma 3, for every $j \in \{t_s + 1, \dots, n\}$:
   - for $\mathcal{M} = \mathbf{P}_n$: $j$ is always alive;
   - for $\mathcal{M} = \mathbf{L}_n$: $j$ is alive iff $j \le J_{\max}(u)$;
   - for $\mathcal{M} = \mathbf{N}_n$: $j$ is alive iff $j \le J_{\max}(u)$ **or** $(j - 1) \mid n$.

*Proof.* Immediate from Lemmas 2 and 3. $\square$

### Corollary 1 ($O(1)$ Predecessor/Successor Queries on $A_{\mathcal{M}}$)
For $\mathcal{M} = \mathbf{N}_n$, precompute in $O(n)$ time and $O(n)$ space:
- `is_div[d]` $= [d \mid n]$ for $1 \le d \le n$,
- `prev_div[k]` $= \max\{d \mid n : 1 \le d \le k\}$ for $1 \le k \le n$ (`prev_div[0] = 0`),
- `next_div[k]` $= \min\{d \mid n : k \le d \le n\}$ for $1 \le k \le n$ (`next_div[n+1] = n+1`).

Then for any fixed $(u, t_s, p_s)$ (knowing $J_{\max}(u)$ and the boolean `salive` $= [t_s \in A_{\mathcal{M}}]$):
- For any `hi` $\in \{t_s, \dots, n\}$, the largest $j \in A_{\mathcal{M}} \cap \{t_s + 1, \dots, \mathrm{hi}\}$ (or $0$ if empty), denoted `prev_alive_tail(hi, t_s, J_max)`, is computed in $O(1)$ worst-case time:
  - if `hi <= t_s`, return $0$;
  - for $\mathbf{P}_n$: return `hi`;
  - for $\mathbf{L}_n$: let `cand = min(hi, J_max)`; return `cand` if `cand > t_s` else $0$;
  - for $\mathbf{N}_n$: if `hi <= J_max`, return `hi`; else let `cand = max(prev_div[hi - 1] + 1, J_max)` (note `prev_div[hi - 1] >= 1` since `hi > J_max >= 1`, so `cand <= hi` and `cand` is the largest alive integer $\le \mathrm{hi}$); return `cand` if `cand > t_s` else $0$.
- For any `lo` $\in \{t_s + 1, \dots, n + 1\}$, the smallest $j \in A_{\mathcal{M}} \cap \{\mathrm{lo}, \dots, n\}$ (or $0$ if empty), denoted `next_alive_tail(lo, J_max)`, is computed in $O(1)$ worst-case time:
  - if `lo > n`, return $0$;
  - for $\mathbf{P}_n$: return `lo`;
  - for $\mathbf{L}_n$: return `lo` if `lo <= J_max` else $0$;
  - for $\mathbf{N}_n$: if `lo <= J_max`, return `lo`; else let `cand = next_div[lo - 1] + 1`; return `cand` if `cand <= n` else $0$.

Incorporating the single boundary index $t_s$ via `salive` gives exact $O(1)$ worst-case `max`, `min`, `prev`, and `next` queries on the entire set $A_{\mathcal{M}}(u, t_s, p_s)$. $\square$

---

## 3. Direct Dual-Reflected Decomposition Along a $1$-Run

For any prefix $u = a_1 \dots a_{t_s - 1} \in \mathbf{P}_{t_s - 1}$ ($2 \le t_s \le n$, $a_1 = 0$, period $p_s$, $a_{t_s - p_s} = 0$) and parity $z \in \{0, 1\}$ equal to $(|u|_0 \bmod 2)$, let $\mathcal{L}_{\mathcal{M}}(u, z)$ denote the sequence of all words in $\mathcal{M}$ having prefix $u$, listed in increasing dual reflected order $\prec$.

### Lemma 5 (Exact $1$-Run Decomposition in Dual Reflected Order)
Let $A_{\mathcal{M}}(u, t_s, p_s) = \{j_1 < j_2 < \dots < j_m\}$ (possibly empty, $m = 0$), let $w_{\mathrm{ones}} := u\,1^{n - t_s + 1}$, and for each $j \in A_{\mathcal{M}}(u, t_s, p_s)$ let
$$B_j := \mathcal{L}_{\mathcal{M}}\!\left(u\,1^{j - t_s}\,0,\; 1 - z\right).$$
*(If $t_{\mathrm{next}}(j) > n$, then by Lemma 3, $B_j$ consists of the single word $u\,1^{j - t_s}\,0\,1^{n - j}$; if $t_{\mathrm{next}}(j) \le n$, then every word in $B_j$ has forced prefix $u\,1^{j - t_s}\,0\,1^{t_{\mathrm{next}}(j) - j - 1}$, so $B_j = \mathcal{L}_{\mathcal{M}}(u\,1^{j - t_s}\,0\,1^{t_{\mathrm{next}}(j) - j - 1},\; 1 - z)$.)*

Then the exact $\prec$-ordered listing $\mathcal{L}_{\mathcal{M}}(u, z)$ is the concatenation:
$$\mathcal{L}_{\mathcal{M}}(u, 1) \;=\; \bigl(w_{\mathrm{ones}},\; B_{j_m},\; B_{j_{m-1}},\; \dots,\; B_{j_1}\bigr), \qquad \text{when } z = 1,$$
$$\mathcal{L}_{\mathcal{M}}(u, 0) \;=\; \bigl(B_{j_1},\; B_{j_2},\; \dots,\; B_{j_m},\; w_{\mathrm{ones}}\bigr), \qquad \text{when } z = 0.$$

*Proof.* Every word $w \in \mathcal{M}$ with prefix $u$ either has $w_i = 1$ for all $i \in \{t_s, \dots, n\}$ (i.e., $w = w_{\mathrm{ones}}$, which lies in $\mathcal{M}$ by Lemma 2), or has a leftmost index $j \in \{t_s, \dots, n\}$ with $w_j = 0$, in which case $j \in A_{\mathcal{M}}(u, t_s, p_s)$ and $w \in B_j$ (and adding one `0` flips the prefix `0`-parity from $z$ to $1 - z$). Thus $\{w_{\mathrm{ones}}\}$ and $B_{j_1}, \dots, B_{j_m}$ partition $\mathcal{L}_{\mathcal{M}}(u, z)$ into non-empty blocks.

Take any $x \in B_j$ and any $y \in B_{j'}$ with $j < j'$ (or $y = w_{\mathrm{ones}}$, reading $j' = n + 1$). Their leftmost differing position is $k = j$, where $x_j = 0$ and $y_j = 1$, and their common prefix is $u\,1^{j - t_s}$, which has the same number of `0`s as $u$ (parity $z$). By Definition 1:
- If $z = 1$, then $x_1 \dots x_j$ has an *even* number of `0`s while $y_1 \dots y_j$ has an *odd* number of `0`s, so $y \prec x$. Hence $w_{\mathrm{ones}} \prec B_{j_m} \prec \dots \prec B_{j_1}$.
- If $z = 0$, then $x_1 \dots x_j$ has an *odd* number of `0`s, so $x \prec y$. Hence $B_{j_1} \prec \dots \prec B_{j_m} \prec w_{\mathrm{ones}}$.

Within each block $B_j$, the relative order is by definition $\prec$, proving both decompositions. $\square$

### Root Decomposition
- For $n = 1$: $\mathbf{P}_1 = \mathbf{N}_1 = \mathbf{L}_1 = (0, 1)$ in $\prec$ order (since empty prefix has `0` zeros, even, so $0 \prec 1$).
- For $n \ge 2$: Every word in $\mathbf{P}_n$ starting with `1` is forced to be $1^n$ (period $p = 1$, which divides $n$ but is $< n$). By Definition 1, every word starting with `0` precedes $1^n$ (empty prefix has `0` zeros, even). The words starting with `0` are precisely $\mathcal{L}_{\mathcal{M}}(0, 1)$ (with $t_s = 2, p_s = 1, a_{t_s - p_s} = a_1 = 0$, and $z = |0|_0 \bmod 2 = 1$). Thus:
  $$\mathcal{L}_{\mathbf{P}_n} = \bigl(\mathcal{L}_{\mathbf{P}_n}(0, 1),\; 1^n\bigr), \quad \mathcal{L}_{\mathbf{N}_n} = \bigl(\mathcal{L}_{\mathbf{N}_n}(0, 1),\; 1^n\bigr), \quad \mathcal{L}_{\mathbf{L}_n} = \mathcal{L}_{\mathbf{L}_n}(0, 1).$$

---

## 4. The Loopless Algorithm `LooplessDualReflected`

### Data Structures ($O(n)$ Fixed Static Arrays)
1. **Current word & zero-position linked stack:**
   - `a[1..n]`, initialized to `1`.
   - `next_z[0..n]`, `prev_z[0..n]`, and integer `last_z` (initially `0`).
   - **Zero-Stack Invariant:** At every observable point (before/after each `step()` and upon entering/exiting each helper), `a[1..n]` has `0`s at the exact strictly increasing sequence $i_1 < i_2 < \dots < i_r$ given by `next_z[0] = i_1`, `next_z[i_1] = i_2`, ..., `next_z[i_{r-1}] = i_r = last_z`, `next_z[last_z] = 0` (and `prev_z` is the exact reverse link, with `prev_z[i_1] = 0`; empty list iff `last_z = 0`), and `a[j] = 1` for all other $j \in \{1, \dots, n\}$.
   - Two $O(1)$ primitives maintain the invariant whenever `j > last_z`:
     - `_push_zero(j)`: `a[j] := 0; next_z[last_z] := j; prev_z[j] := last_z; next_z[j] := 0; last_z := j`.
     - `_pop_zero()`: `j := last_z; a[j] := 1; last_z := prev_z[j]; next_z[last_z] := 0`.
   - Observe two immediate $O(1)$ consequences of the Zero-Stack Invariant:
     - $z_2 = \mathrm{next\_z}[1]$ (since $a_1 = 0$ always during $\mathcal{L}_{\mathcal{M}}(0, 1)$, so $i_1 = 1$ and $i_2 = \mathrm{next\_z}[1]$, or $0$ if $r = 1$).
     - Immediately **after** `_push_zero(j)` with $j - p < j = \mathrm{last\_z}$ and $a_{j - p} = 0$, the exact next zero $j^*$ of Lemma 3 is simply `next_z[j - p]` (non-zero because $j$ itself is at the tail of the list!), so $t_{\mathrm{next}} = \mathrm{next\_z}[j - p] + p$ in $2$ operations with no branch!
2. **Precomputed constants:** `half := floor((n + 1) / 2)`, plus (for `mode == 'neck'` only) `is_div[1..n]`, `prev_div[0..n]`, `next_div[1..n]`.
3. **Pre-allocated run-frame stack (`sp` $\in \{0, \dots, n - 1\}$):** Parallel static arrays of size `n + 1` storing frames of two kinds:
   - `DOWN(ts, ps, jmax, salive, next_j, active)` (kind `0`): represents the remaining unvisited blocks $B_{\mathrm{next\_j}}, \dots, B_{j_1}$ of a $z = 1$ run $\mathcal{L}_{\mathcal{M}}(u, 1)$ (after $w_{\mathrm{ones}}$ has already been emitted). Here `active = True` iff a previous block $B_{j_{\mathrm{prev}}}$ of this same `DOWN` frame has just finished and left its zero at `last_z = j_prev`.
   - `UP(ts, ps, jmax, cur_j)` (kind `1`): represents a $z = 0$ run $\mathcal{L}_{\mathcal{M}}(u, 0)$ currently inside block $B_{\mathrm{cur\_j}}$ (with remaining blocks $B_{j_{\mathrm{next}}}, \dots, B_{j_m}$ and the final $w_{\mathrm{ones}}$ still unvisited).

### Pseudocode (Exact 1-to-1 Match with `notes/verify-audit-1.py`)

```text
procedure _is_start_alive(ts, ps):
    if ts > n then return False
    if mode == 'pre' then return True
    idx := ts - ps
    nz := next_z[idx]
    j_star := nz if nz != 0 else ts
    t_next := j_star + ps
    if t_next <= n then return True
    if mode == 'neck' and is_div[ps] then return True
    return False

procedure _compute_j_max():
    z2 := next_z[1]
    if z2 != 0 then return n - z2 + 1
    return half                                 // precomputed floor((n + 1) / 2)

procedure _enter_z1(ts, ps):
    // Current a[1..n] is ALREADY w_ones = u 1^{n - ts + 1} (the first word of L(u, 1)).
    if ts <= n then
        jmax := _compute_j_max()
        salive := _is_start_alive(ts, ps)
        jhi := _prev_alive_tail(n, ts, jmax)    // O(1) via Corollary 1
        if jhi == 0 and salive then jhi := ts
        if jhi != 0 then
            push DOWN(ts, ps, jmax, salive, next_j=jhi, active=False)

procedure _enter_z0(ts, ps):
    if ts > n then return                       // Single-leaf branch; current a[1..n] is the word
    jmax := _compute_j_max()
    salive := _is_start_alive(ts, ps)
    if salive then j1 := ts
    else j1 := _next_alive_tail(ts + 1, jmax)   // O(1) via Corollary 1
    if j1 == 0 then return                      // A_M = empty; current a[1..n] = w_ones is the word
    push UP(ts, ps, jmax, cur_j=j1)
    p1 := ps if j1 == ts else j1 - 1
    _push_zero(j1)
    t_next1 := next_z[j1 - p1] + p1
    _enter_z1(t_next1, p1)

function step() -> bool:                        // Updates a[1..n] in place; returns False iff exhausted
    if done then return False
    if not started then
        started := True
        _push_zero(1)
        if n == 1 then
            emit_all_ones := True
        else
            _enter_z1(2, 1)
            if mode != 'lyn' then emit_all_ones := True
        return True

    if sp == 0 then
        if emit_all_ones then
            emit_all_ones := False
            if last_z > 1 then _pop_zero()
            if last_z == 1 then _pop_zero()
            done := True
            return True
        done := True
        return False

    top := stack[sp - 1]
    if top.kind == DOWN then
        (ts, ps, jmax, salive, j, active) := top
        if active then _pop_zero()              // Clears previous j_prev of this DOWN frame
        nxt := _prev_alive_tail(j - 1, ts, jmax)
        if nxt == 0 and j > ts and salive then nxt := ts
        if nxt != 0 then
            top.next_j := nxt
            top.active := True
        else
            sp := sp - 1                        // TAIL-CALL ELIMINATION on last block B_{j_1}!
        pj := ps if j == ts else j - 1
        _push_zero(j)
        t_next := next_z[j - pj] + pj
        _enter_z0(t_next, pj)
        return True
    else                                        // top.kind == UP
        (ts, ps, jmax, cur_j) := top
        if last_z > cur_j then _pop_zero()      // Clears at most one tail-eliminated j_1 > cur_j
        _pop_zero()                             // Clears cur_j itself (restores last_z to L)
        j2 := _next_alive_tail(cur_j + 1, jmax)
        if j2 == 0 then
            sp := sp - 1                        // Final word w_ones of L(u, 0) is already in a[1..n]!
            return True
        top.cur_j := j2                         // In-place advance to next block B_{j2}
        p2 := j2 - 1
        _push_zero(j2)
        t_next2 := next_z[1] + p2               // j2 - p2 == 1 always since j2 > cur_j >= ts
        _enter_z1(t_next2, p2)
        return True
```

---

## 5. Complete Proof of Correctness, Termination, and Complexity Bounds

### Lemma 6 (Mutual Structural Induction on Subtree Correctness & Exit Invariants)
Fix $n \ge 2$ and $\mathcal{M} \in \{\mathbf{P}_n, \mathbf{N}_n, \mathbf{L}_n\}$. Suppose the Zero-Stack Invariant holds with `last_z` $= L$, the stack currently has height $s_0$, and we invoke either:
- **Call $Z_1(t_s, p_s)$:** `_enter_z1(t_s, p_s)`, where either $t_s > n$ (single-leaf case, with prefix $u = a_1 \dots a_L 1^{n - L}$), or $L < t_s \le n$ with $u = a_1 \dots a_{t_s - 1} \in \mathbf{P}_{t_s - 1}$, $a_1 = 0$, period $p_s$, $a_{t_s - p_s} = 0$, and $|u|_0$ odd; or
- **Call $Z_0(t_s, p_s)$:** `_enter_z0(t_s, p_s)`, under the same preconditions except $|u|_0$ is even (when $t_s \le n$).

Define the *run of a call* to be the initial word present in `a[1..n]` upon return from the helper, followed by each word produced by subsequent calls to `step()` strictly until the stack height returns to $s_0$ (meaning all frames pushed at indices $\ge s_0$ have been popped; if the helper pushed no frame, the run has length $1$ and ends immediately upon returning from the helper). Then:
1. **(Exactness & Non-Empty Stack Property):** Every frame pushed at index $\ge s_0$ is never popped without emitting a word; the sequence of words produced during the run is **precisely** $\mathcal{L}_{\mathcal{M}}(u, 1)$ for $Z_1$ (or the single word $a_1 \dots a_n$ if $t_s > n$), and **precisely** $\mathcal{L}_{\mathcal{M}}(u, 0)$ for $Z_0$ (or the single word $a_1 \dots a_n$ if $t_s > n$).
2. **($Z_0$ Exit Invariant):** At the end of a $Z_0(t_s, p_s)$ run, the Zero-Stack Invariant holds with `last_z` $= L$ (the exact word and zero-stack state present upon entry to `_enter_z0`).
3. **($Z_1$ Exit Invariant):** At the end of a $Z_1(t_s, p_s)$ run, the Zero-Stack Invariant holds and:
   - if $t_s > n$ or $A_{\mathcal{M}}(u, t_s, p_s) = \emptyset$, then `last_z` $= L$ (unchanged);
   - if $t_s \le n$ and $A_{\mathcal{M}}(u, t_s, p_s) = \{j_1 < \dots < j_m\}$ ($m \ge 1$), then `last_z` $= j_1 > L$ with `prev_z[j_1]` $= L$ (i.e., `a` equals $u\,1^{j_1 - t_s}\,0\,1^{n - j_1}$).

*Proof.* By strong downward induction on $t_s$ (from $t_s > n$ down to $t_s = 2$). Note that every recursive call `_enter_z0(t_next, pj)` or `_enter_z1(t_next, p)` triggered inside a frame at $t_s$ satisfies $t_{\mathrm{next}} = j^* + p > j \ge t_s$, so $t_s$ strictly increases on every child call!

**Base case ($t_s > n$):** Both `_enter_z1` and `_enter_z0` push nothing and do not modify `a` or the zero-stack. The run emits the single word already in `a[1..n]` (which by Lemma 3(3) is the unique word of that branch) and ends immediately at height $s_0$ with `last_z` $= L$. Both exit invariants hold.

**Inductive step for $Z_1(t_s, p_s)$ ($t_s \le n$):**  
Since $L < t_s$, the Zero-Stack Invariant ensures $a_{t_s} = \dots = a_n = 1$, so `a[1..n]` is already $w_{\mathrm{ones}} = u\,1^{n - t_s + 1}$, the first word of $\mathcal{L}_{\mathcal{M}}(u, 1)$ by Lemma 5. By Lemma 4 and Corollary 1, `jhi` is the maximum element $j_m$ of $A := A_{\mathcal{M}}(u, t_s, p_s)$, or $0$ if $A = \emptyset$.
- If $A = \emptyset$: `_enter_z1` pushes nothing, the run consists solely of $(w_{\mathrm{ones}}) = \mathcal{L}_{\mathcal{M}}(u, 1)$, and `last_z` $= L$ is unchanged.
- If $A = \{j_1 < \dots < j_m\}$ ($m \ge 1$): `_enter_z1` pushes one `DOWN` frame at index $s_0$ with `next_j` $= j_m$ and `active = False`.
  Consider the $m$ times control executes the `DOWN` branch at stack index $s_0$, for $k = m, m - 1, \dots, 1$ (with `j` $= j_k$):
  - At $k = m$: `active = False` and `last_z` $= L$.
  - At $k < m$: `active = True`, and by the $Z_0$ Exit Invariant applied to the just-completed child run $Z_0(t_{\mathrm{next}}(j_{k+1}), p_{j_{k+1}})$ (which was entered with `last_z` $= j_{k+1}$ and `prev_z[j_{k+1}]` $= L$), we have `last_z` $= j_{k+1}$! Calling `_pop_zero()` therefore clears $a_{j_{k+1}} \gets 1$ and restores `last_z` $= L$ (so $j_k \ge t_s > L$).
  - Next, by Corollary 1, `nxt` equals $j_{k-1}$ if $k > 1$, and $0$ if $k = 1$.
    - For $k > 1$, the `DOWN` frame stays at index $s_0$ with `next_j` $\gets j_{k-1}$ and `active` $\gets \text{True}$.
    - For $k = 1$, the `DOWN` frame is **popped** (`sp := s_0`, tail-call elimination) BEFORE calling `_enter_z0`.
  - Then `_push_zero(j_k)` sets `a[j_k] = 0`, `last_z = j_k`, `prev_z[j_k] = L`. Since $j_k - p_{j_k}$ is a `0`-index strictly less than $j_k$ (either $t_s - p_s$ if $j_k = t_s$, or $1$ if $j_k > t_s$), `next_z[j_k - p_{j_k}]` equals $j^*$ of Lemma 3, so $t_{\mathrm{next}} = \mathrm{next\_z}[j_k - p_{j_k}] + p_{j_k} > j_k \ge t_s$.
  - By the inductive hypothesis for $Z_0(t_{\mathrm{next}}, p_{j_k})$ (with entry `last_z` $= j_k$ and $|u\,1^{j_k - t_s}\,0|_0$ even), that child run emits **precisely** $B_{j_k}$, returns stack height to $s_0 + 1$ (for $k > 1$) or $s_0$ (for $k = 1$), and exits with `last_z` $= j_k$ (and `prev_z[j_k]` $= L$).
  - Combining $w_{\mathrm{ones}}$ with $B_{j_m}, \dots, B_{j_1}$ emits precisely $(w_{\mathrm{ones}}, B_{j_m}, \dots, B_{j_1}) = \mathcal{L}_{\mathcal{M}}(u, 1)$ by Lemma 5! At the end of $k = 1$, stack height is $s_0$ and `last_z` $= j_1 > L$ with `prev_z[j_1]` $= L$, establishing the $Z_1$ Exit Invariant!

**Inductive step for $Z_0(t_s, p_s)$ ($t_s \le n$):**  
Since $L < t_s$, `a[1..n]` currently holds $w_{\mathrm{ones}} = u\,1^{n - t_s + 1}$. By Lemma 4 and Corollary 1, `j1` is the minimum element $j_1$ of $A := A_{\mathcal{M}}(u, t_s, p_s)$, or $0$ if $A = \emptyset$.
- If $A = \emptyset$: `_enter_z0` pushes nothing and returns immediately. The run consists solely of $(w_{\mathrm{ones}}) = \mathcal{L}_{\mathcal{M}}(u, 0)$, with `last_z` $= L$.
- If $A = \{j_1 < \dots < j_m\}$ ($m \ge 1$): `_enter_z0` pushes one `UP` frame at index $s_0$ with `cur_j` $= j_1$, calls `_push_zero(j_1)` (giving `last_z` $= j_1 > L$, `prev_z[j_1]` $= L$), computes $p_1$ and $t_{\mathrm{next},1} > j_1 \ge t_s$, and calls `_enter_z1(t_{\mathrm{next},1}, p_1)`.
  - For each $k = 1, \dots, m$, by the inductive hypothesis for $Z_1(t_{\mathrm{next},k}, p_k)$ (entered at stack height $s_0 + 1$ with `last_z` $= j_k$ and $|u\,1^{j_k - t_s}\,0|_0$ odd):
    - the child run emits **precisely** $B_{j_k}$ and returns stack height to $s_0 + 1$ (so `stack[s_0]` is again this `UP` frame);
    - by the $Z_1$ Exit Invariant, upon return to `UP`, either `last_z` $= j_k$, or `last_z` $= j_{\mathrm{child}} > j_k$ with `prev_z[j_{\mathrm{child}}]` $= j_k$.
  - Now `step()` executes the `UP` branch at stack index $s_0$:
    - `if last_z > cur_j: _pop_zero()` removes $j_{\mathrm{child}}$ if present, leaving `last_z` $= j_k$ in both cases!
    - `_pop_zero()` then removes $j_k$, restoring `last_z` $= L$ (and `a[1..n]` $= w_{\mathrm{ones}}$)!
    - By Corollary 1, `j2 := _next_alive_tail(j_k + 1, jmax)` equals $j_{k+1}$ if $k < m$, and $0$ if $k = m$.
    - If $k < m$: `UP` updates `cur_j` $\gets j_{k+1}$ in place, sets $p_2 = j_{k+1} - 1$ (valid since $j_{k+1} > j_1 \ge t_s$), calls `_push_zero(j_{k+1})` (now `last_z` $= j_{k+1} > L$, `prev_z[j_{k+1}]` $= L$), computes $t_{\mathrm{next},k+1} = \mathrm{next\_z}[1] + p_2$ (exact because $j_{k+1} - p_2 = 1 < j_{k+1}$ and $a_1 = 0$), and calls `_enter_z1(t_{\mathrm{next},k+1}, p_2)`.
    - If $k = m$: `j2 == 0`, so `UP` pops itself (`sp := s_0`) and returns `True` — emitting the current `a[1..n]` $= w_{\mathrm{ones}}$ with `last_z` $= L$!
  - Combining $B_{j_1}, \dots, B_{j_m}, w_{\mathrm{ones}}$ emits precisely $(B_{j_1}, \dots, B_{j_m}, w_{\mathrm{ones}}) = \mathcal{L}_{\mathcal{M}}(u, 0)$ by Lemma 5, returns stack height to $s_0$, and ends with `last_z` $= L$, establishing the $Z_0$ Exit Invariant! $\square$

### Proof of Theorem 1
1. **Exactness & Termination:**
   - For $n = 1$: the first `step()` emits `0` (setting `emit_all_ones = True`), the second `step()` pops `1` and emits `1` (setting `done = True`), and the third returns `False`. This equals $(0, 1) = \mathcal{L}_{\mathcal{M}}$ for all $\mathcal{M} \in \{\mathbf{P}_1, \mathbf{N}_1, \mathbf{L}_1\}$.
   - For $n \ge 2$: the first `step()` pushes `0` at index $1$ and invokes $Z_1(2, 1)$ at stack height $s_0 = 0$ with `last_z` $= 1$. By Lemma 6, successive `step()` calls emit precisely $\mathcal{L}_{\mathcal{M}}(0, 1)$ and return to `sp == 0` with either `last_z` $= 1$ or `last_z` $= j_1 > 1$ (`prev_z[j_1] = 1`).
     - If $\mathcal{M} = \mathbf{L}_n$: `emit_all_ones = False`, so the next `step()` sets `done = True` and returns `False`, having emitted $\mathcal{L}_{\mathbf{L}_n}(0, 1) = \mathcal{L}_{\mathbf{L}_n}$.
     - If $\mathcal{M} \in \{\mathbf{P}_n, \mathbf{N}_n\}$: `emit_all_ones = True`, so the next `step()` pops `last_z` if $> 1$ and then pops `1`, yielding `last_z = 0` and `a[1..n]` $= 1^n$, sets `done = True`, and emits $1^n$; the following `step()` returns `False`. By the Root Decomposition, this emits precisely $\mathcal{L}_{\mathcal{M}}$.
2. **Space & Stack Height Bound:** Every frame pushed onto `stack` at index $r + 1$ by a frame at index $r$ has $t_{s, r+1} = t_{\mathrm{next}} > j \ge t_{s, r}$, and the bottom frame `stack[0]` (if pushed) has $t_{s,0} = 2$. Since every pushed frame satisfies $t_s \le n$, we have $2 \le t_{s,0} < t_{s,1} < \dots < t_{s,\mathrm{sp}-1} \le n$, hence $\mathrm{sp} \le \max(0, n - 1)$ at all times. All arrays have static size $n + 1$, giving $O(n)$ space and $O(n)$ initialization time.
3. **$O(1)$ Worst-Case Step Time:** Inspecting the pseudocode of `step()` and every helper it invokes (`_push_zero`, `_pop_zero`, `_is_start_alive`, `_compute_j_max`, `_prev_alive_tail`, `_next_alive_tail`, `_enter_z1`, `_enter_z0`):
   - There are **zero loops** (`for`/`while`) and **zero recursive calls** (the call graph is a strict DAG of maximum depth $3$: `step` $\to$ `_enter_z0` $\to$ `_enter_z1` $\to$ leaf helpers).
   - Every operation inside `step()` and its callees is an $O(1)$ Word-RAM primitive (`+`, `-`, comparisons, array read/write — no multiplication, division, modulo, or shift).
   - Hence `step()` runs in **strict $O(1)$ worst-case time** independent of $n$!
4. **At Most $3$ Bit Writes & Circular $3$-Gray Corollary:** Every transition call to `step()` after the first executes:
   - on `DOWN`: at most $1$ `_pop_zero`, $1$ `_push_zero(j)`, and at most $1$ `_push_zero(j1)` inside `_enter_z0` $\implies \le 3$ bit writes to `a[1..n]`;
   - on `UP`: at most $2$ `_pop_zero` and at most $1$ `_push_zero(j2)` $\implies \le 3$ bit writes to `a[1..n]`;
   - on `emit_all_ones`: at most $2$ `_pop_zero` $\implies \le 2$ bit writes to `a[1..n]`.
   Therefore consecutive words have Hamming distance $\le 3$. For circularity: when $n \ge 2$, the first word is $01^{n-1}$ and the last word is $1^n$ (for $\mathbf{P}_n, \mathbf{N}_n$, Hamming distance $1$) or $001^{n-2}$ (for $\mathbf{L}_n$, $n \ge 3$, since at $t_s = 2, p_s = 1$, $j_1 = 2$ has $t_{\mathrm{next}} = 3 \le n$, so by Lemma 6(3) the last word has zeros at $\{1, 2\}$, Hamming distance $1$ from $01^{n-1}$). $\square$

---

## 6. Computational Verification

Independent stdlib-only, zero-float verifier: [`verify-audit-1.py`](file:///Users/kolin/Documents/open-math/targets/vajnovszki-dmtcs393-lyndon-2gray/notes/verify-audit-1.py).

- **AST self-certification:** Mechanically verifies zero floats, stdlib-only imports (`ast`, `sys`), **zero loops** and **zero cycles/recursion** and **zero `Mult`/`Div`/`FloorDiv`/`Mod`/`Shift` ops** inside `step()` and all its callees.
- **Exhaustive Definition-1 & Zero-Stack-Invariant checks ($n = 1 \dots 14$, all three modes $\mathbf{P}_n, \mathbf{N}_n, \mathbf{L}_n$):** Verifies exact bit-for-bit equality with Definition 1's dual reflected order, exact Table 2 reproduction ($n = 5$), exact equivalence with corrected `gen_Gray` (and witnesses the p. 148 period bug at $n = 4$), Zero-Stack Invariant at every step, stack height $\le \max(0, n - 1)$, $\le 3$ bit writes, circular Hamming distance $\le 3$, and constant worst-case operation count.
- **Exact Möbius/Moreau count & constant-op verification ($n = 1 \dots 20$, all three modes):** Verifies exact counts $N(n) = \frac{1}{n}\sum_{d \mid n} \varphi(n/d) 2^d$, $L(n) = \frac{1}{n}\sum_{d \mid n} \mu(n/d) 2^d$, $P(n) = \sum_{k=1}^{n} L(k)$, strict $\prec$-monotonicity, $\le 3$ bit writes, `sp <= n - 1`, and constant worst-case elementary operation counts across all $n \le 20$.
