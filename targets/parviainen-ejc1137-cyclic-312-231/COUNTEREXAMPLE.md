# Counterexample to Theorem 8 and Conjecture 7 of Parviainen (2006)

**Source:** Robert Parviainen, *Permutations, cycles and the pattern 2–13*, *The Electronic Journal of Combinatorics* **13** (2006), #R111 (`doi:10.37236/1137`, `arxiv:math/0607793v1`), Section 5, pp. 9–10.

## 1. Definitions (pp. 1–3, 9)

For $\pi \in \mathcal{S}_n$, its **standard cycle form** $C(\pi)$ writes every cycle starting with its smallest element, and orders cycles in decreasing order of their minimal elements (p. 2):
$$C(\pi) = (c_1^1 c_2^1 \cdots c_{i_1}^1)(c_1^2 c_2^2 \cdots c_{i_2}^2) \cdots (c_1^k c_2^k \cdots c_{i_k}^k), \qquad c_1^1 > c_1^2 > \cdots > c_1^k, \quad c_1^a = \min_r c_r^a.$$

For a restricted length-$3$ pattern $\sigma = A\text{–}B$ (where the absent dash enforces adjacency in the word), **Definition 1** (pp. 2–3) defines cyclic occurrences in $\pi$ as follows:

- **Between cycles:** $A\text{–}B$ occurs in the flattened word $\hat{\pi} = c_1^1 \cdots c_{i_1}^1 c_1^2 \cdots c_{i_2}^2 \cdots c_1^k \cdots c_{i_k}^k$ with $A$ occurring inside some cycle $a$ and $B$ occurring inside some cycle $b$ with $a < b$.
  - For $3\text{–}12$: there exist $a < b$, an element $x$ in cycle $a$, and an adjacent pair $(y, z)$ in cycle $b$ with $y < z < x$.
  - For $23\text{–}1$: there exist $a < b$, an adjacent pair $(x, y)$ in cycle $a$, and an element $z$ in cycle $b$ with $z < x < y$.
- **Within cycles:** $A\text{–}B$ occurs in the linear word $\tilde{\pi} = c_1^a \cdots c_{i_a}^a$ for some cycle $a$ (no wrap-around; confirmed by Example 2, p. 3, where $C(\pi) = (275368)(14)$ has exactly $2$ occurrences of $2\text{–}13$ between cycles, $2\text{–}14$ and $3\text{–}14$, and $2$ within cycles, $7\text{–}68$ and $5\text{–}36$).

For a pair $(p_b, p_w)$, the total cyclic count of $\pi$ is the number of occurrences of $p_b$ between cycles plus the number of occurrences of $p_w$ within cycles. Let $\Pi(p_b, p_w)$ denote the resulting univariate distribution on $\mathcal{S}_n$ (for each $n$), and $\Pi(p_b, p_w; C)$ the bivariate distribution of (total cyclic count, number of cycles) on $\mathcal{S}_n$ (for each $n$). Write $(p_b, p_w) \sim (q_b, q_w)$ if $\Pi(p_b, p_w) = \Pi(q_b, q_w)$, and $(p_b, p_w) \stackrel{c}{\sim} (q_b, q_w)$ if $\Pi(p_b, p_w; C) = \Pi(q_b, q_w; C)$.

## 2. Verbatim Claims Refuted

From Section 5, pp. 9–10:

> **Conjecture 7.** *The distributional relations in Table 1 holds, and the table includes all such relations.*

> **Theorem 8.** *The following distributional equivalences holds.*
> $$\begin{aligned}
> (13\text{–}2, 13\text{–}2) &\sim (2\text{–}13, 2\text{–}13), \\
> (1\text{–}23, 1\text{–}23) &\sim (12\text{–}3, 12\text{–}3) \text{ and} \\
> (1\text{–}32, 1\text{–}32) &\sim (3\text{–}12, 3\text{–}12) \stackrel{c}{\sim} (23\text{–}1, 23\text{–}1).
> \end{aligned}$$

Row 27 (the final row) of **Table 1** (p. 10) states:
$$(1\text{–}32, 1\text{–}32) \sim (3\text{–}12, 3\text{–}12) \stackrel{c}{\sim} (23\text{–}1, 23\text{–}1).$$

Both Theorem 8 and Conjecture 7 therefore assert that for every $n \ge 1$, every count $c \ge 0$, and every cycle count $k \in \{1, \dots, n\}$,
$$\#\{\pi \in \mathcal{S}_n : \mathrm{cyc}_{3\text{–}12}(\pi) = c,\; \#\mathrm{cyc}(\pi) = k\} = \#\{\pi \in \mathcal{S}_n : \mathrm{cyc}_{23\text{–}1}(\pi) = c,\; \#\mathrm{cyc}(\pi) = k\}.$$

## 3. Exact Refutation at $n = 6$

**Theorem (Refutation).** *For $n = 1, 2, 3, 4, 5$, the bivariate distributions $\Pi(3\text{–}12, 3\text{–}12; C)$ and $\Pi(23\text{–}1, 23\text{–}1; C)$ coincide on $\mathcal{S}_n$. At $n = 6$ (the smallest counterexample), they differ on exactly $8$ entries $(c, k)$, all with $k \in \{2, 3\}$. Consequently, $(3\text{–}12, 3\text{–}12) \stackrel{c}{\not\sim} (23\text{–}1, 23\text{–}1)$, refuting both **Theorem 8** and **Conjecture 7**.*

*Proof.* Exhaustive enumeration of all $6! = 720$ permutations in $\mathcal{S}_6$ (verified by `verify.py`) yields the exact cycle-count totals (matching the unsigned Stirling numbers of the first kind $c(6, k)$):
$$k=1: 120, \quad k=2: 274, \quad k=3: 225, \quad k=4: 85, \quad k=5: 15, \quad k=6: 1.$$

The full distributions for $k = 2$ and $k = 3$ are:

| $c$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | Row sum |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $(3\text{–}12, 3\text{–}12)$, $k=2$ | $75$ | $68$ | $60$ | $38$ | $23$ | $7$ | $3$ | $0$ | $274$ |
| $(23\text{–}1, 23\text{–}1)$, $k=2$ | $75$ | $67$ | $63$ | $35$ | $24$ | $7$ | $3$ | $0$ | $274$ |
| $(3\text{–}12, 3\text{–}12)$, $k=3$ | $50$ | $49$ | $48$ | $35$ | $25$ | $11$ | $6$ | $1$ | $225$ |
| $(23\text{–}1, 23\text{–}1)$, $k=3$ | $50$ | $50$ | $45$ | $38$ | $24$ | $11$ | $6$ | $1$ | $225$ |

All $8$ differing $(c, k)$ entries on $\mathcal{S}_6$ are:

| $(c, k)$ | $(3\text{–}12, 3\text{–}12)$ | $(23\text{–}1, 23\text{–}1)$ | Difference |
|---|---:|---:|---:|
| $(1, 2)$ | $68$ | $67$ | $+1$ |
| $(1, 3)$ | $49$ | $50$ | $-1$ |
| $(2, 2)$ | $60$ | $63$ | $-3$ |
| $(2, 3)$ | $48$ | $45$ | $+3$ |
| $(3, 2)$ | $38$ | $35$ | $+3$ |
| $(3, 3)$ | $35$ | $38$ | $-3$ |
| $(4, 2)$ | $23$ | $24$ | $-1$ |
| $(4, 3)$ | $25$ | $24$ | $+1$ |

For every $c$, the differences cancel across $k = 2$ and $k = 3$, leaving the univariate distribution unchanged on $\mathcal{S}_6$:
$$\Pi(3\text{–}12, 3\text{–}12) = \Pi(23\text{–}1, 23\text{–}1) = \Pi(1\text{–}32, 1\text{–}32) = (203, 171, 152, 98, 62, 22, 11, 1)$$
for $c = 0, 1, \dots, 7$ (sum $720$). Since $\Pi(3\text{–}12, 3\text{–}12; C) \ne \Pi(23\text{–}1, 23\text{–}1; C)$ at $n = 6$, the claim $(3\text{–}12, 3\text{–}12) \stackrel{c}{\sim} (23\text{–}1, 23\text{–}1)$ is false (and a fortiori the stronger full-cycle-type and separate `(between, within, k)` distributions also differ). $\square$

### Robustness Across Cycle-Form Conventions

The failure at $n = 6$ is not an artifact of choosing decreasing order or minimum-first cycles. Under all four conventions for starting each cycle (minimum vs. maximum) and ordering cycles (decreasing vs. increasing), $\Pi(3\text{–}12, 3\text{–}12; C)$ and $\Pi(23\text{–}1, 23\text{–}1; C)$ disagree on $\mathcal{S}_6$:

| Convention | Differing $(c, k)$ entries at $n = 6$ | First difference $(c, k)$: $(3\text{–}12)$ vs. $(23\text{–}1)$ |
|---|---:|---|
| min first, decreasing (standard, p. 2) | $8$ | $(1, 2)$: $68$ vs. $67$ |
| min first, increasing | $14$ | $(0, 2)$: $142$ vs. $151$ |
| max first, decreasing | $26$ | $(0, 1)$: $1$ vs. $52$ |
| max first, increasing | $27$ | $(0, 1)$: $1$ vs. $52$ |

(Note also that in the standard convention, $(1\text{–}32, 1\text{–}32)$ differs from both $(3\text{–}12, 3\text{–}12)$ and $(23\text{–}1, 23\text{–}1)$ in $35$ bivariate entries at $n = 6$; this is consistent with Theorem 8 only claiming $\sim$, not $\stackrel{c}{\sim}$, for $(1\text{–}32, 1\text{–}32)$.)

## 4. Exact Bug in Theorem 8's Proof (p. 9)

Parviainen's proof of $(3\text{–}12, 3\text{–}12) \stackrel{c}{\sim} (23\text{–}1, 23\text{–}1)$ takes
$$C(\pi) = (c_1^1 c_2^1 \cdots c_{i_1}^1)(c_1^2 c_2^2 \cdots c_{i_2}^2) \cdots (c_1^k c_2^k \cdots c_{i_k}^k),$$
defines
$$\hat{C}(\pi) = (d_{i_k}^k \cdots d_1^k) \cdots (d_{i_1}^1 \cdots d_1^1), \qquad d_i^j = n + 1 - c_i^j,$$
and then writes: *"Write $\hat{C}(\pi)$ in standard cycle form. The result is a permutation, say $D(\pi)$, such that each occurrence, between or within cycles, of $3\text{–}12$ in $C(\pi)$ corresponds exactly to an occurrence of $23\text{–}1$ in $D(\pi)$."*

Reversing and complementing the **raw flattened word** preserves $3\text{–}12 \leftrightarrow 23\text{–}1$ (checked in `verify.py` on all $5! = 120$ permutations of $\mathcal{S}_5$), because $x > z > y$ in positions $p < q, q+1$ maps to $n+1-y > n+1-z > n+1-x$ in positions $n-q, n+1-q < n+1-p$. However, **re-standardizing $\hat{C}(\pi)$** both rotates each cycle (changing which pairs remain adjacent inside a cycle) and re-sorts cycles by decreasing minimum (potentially reversing the relative order of two cycles), destroying that correspondence already at **$n = 4$** ($4$ failures among the $24$ permutations of $\mathcal{S}_4$):

| $\pi \in \mathcal{S}_4$ | $C(\pi)$ | $\hat{C}(\pi)$ | $D(\pi)$ | $3\text{–}12$ in $C(\pi)$ | $23\text{–}1$ in $D(\pi)$ |
|---|---|---|---|---|---|
| $2413$ | $(1243)$ | $(2134)$ | $(1342)$ | $(0, 0)$ (total $0$) | $(0, 1)$ (total $1$: $34\text{–}2$) |
| $2431$ | $(3)(124)$ | $(134)(2)$ | $(2)(134)$ | $(1, 0)$ (total $1$: $3\text{–}12$) | $(0, 0)$ (total $0$) |
| $4312$ | $(1423)$ | $(2314)$ | $(1423)$ | $(0, 1)$ (total $1$: $4\text{–}23$) | $(0, 0)$ (total $0$) |
| $4321$ | $(23)(14)$ | $(14)(23)$ | $(23)(14)$ | $(0, 0)$ (total $0$) | $(1, 0)$ (total $1$: $23\text{–}1$) |

(Counts are listed as $(\text{between}, \text{within})$.) One can verify the first and last rows instantly by hand:
- For $\pi = 2413$: $C(\pi) = (1243)$ has adjacent pairs $12, 24, 43$, producing triples $124$ ($123$), $143$ ($132$), $243$ ($132$) — zero occurrences of $3\text{–}12$. Rotating $\hat{C}(\pi) = (2134)$ yields $D(\pi) = (1342)$, which contains the within-cycle occurrence $34\text{–}2$ of $23\text{–}1$.
- For $\pi = 4321$: $C(\pi) = (23)(14)$ has only between-cycle triples $2\text{–}14$ and $3\text{–}14$ (both $2\text{–}13$) — zero occurrences of $3\text{–}12$. Re-sorting $\hat{C}(\pi) = (14)(23)$ yields $D(\pi) = (23)(14)$, which contains the between-cycle occurrence $23\text{–}1$.

## 5. Sanity Checks

`verify.py` (exact pure-integer Python, imports only `sys`, zero floats/division/modulo/power/bitwise, exit `0`) independently confirms:
1. **Example 1 & Example 2 (pp. 2–3):** $\pi = 47613852$ produces $C(\pi) = (275368)(14)$, with exactly $2$ between-cycle and $2$ within-cycle occurrences of $2\text{–}13$.
2. **Theorem 9 (p. 11) at $n = 6$:** all $7$ patterns satisfy $\Pi(p, p) = \Pi(p)$ on $\mathcal{S}_6$.
3. **Univariate diagonal equivalence at $n = 6$:** $\Pi(1\text{–}32, 1\text{–}32) = \Pi(3\text{–}12, 3\text{–}12) = \Pi(23\text{–}1, 23\text{–}1)$ on $\mathcal{S}_6$.
4. **Raw flattening sanity check at $n = 5$:** reversing and complementing the flattened cycle word without re-standardizing preserves $3\text{–}12 \leftrightarrow 23\text{–}1$ on all $120$ permutations of $\mathcal{S}_5$.

## Scope and Non-Claims

- This note refutes only the bivariate equivalence $(3\text{–}12, 3\text{–}12) \stackrel{c}{\sim} (23\text{–}1, 23\text{–}1)$ claimed in Theorem 8 (p. 9) and row 27 of Table 1 (p. 10), and consequently refutes Conjecture 7 as stated.
- No claim is made regarding the truth or falsity of the remaining 26 rows of Table 1, the completeness of Table 1, the univariate $\sim$ claims in Theorem 8, Theorem 1, or Theorem 9.
- This refutation has not been externally peer-reviewed and has not been formalized in Lean 4.
